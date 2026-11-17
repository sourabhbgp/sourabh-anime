"""S6-S7 moves (worker moves67): the video model's drawings composited onto the approved plates, one class for all
five moves. Methods are the two that worked on Scene 3:
  walk  = anim/S3/walk: his figure only, a matte per drawing against the clean lane (S6-01-plate-s1, Scene 1's lane),
          every other pixel the clean plate's own;
  feet, turn, reach, lean = anim/S3/handover-video: ONE fixed soft mask round the moving parts, colour matched, a
          low-frequency residual so the ends land on the plates, sharpened to the plate's print detail.
Faces are never the model's: faces.py pastes the plates' own eyes/mouths, following the model's head.

  python composite.py <move> raw/<clip>.mp4 [--tag T] [--export]      (.venv-parler)
  -> work/<tag>-checks.json, work/<tag>-strip.png, work/<tag>-mask.png; with --export frames/<move>/<tag>/*.png + chart.json
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[2]
FR = PROJ / "board" / "frames"
CLEAN601 = PROJ / "board" / "work" / "s67" / "S6-01-plate-s1.png"
PW, PH = 941, 1672
FPS = 24
CROPS = json.loads((HERE / "in" / "crops.json").read_text())

# per move: when the drawings play (scene time of the first and last drawing, the approved audio clock), which clip
# frames (pick), where the a > b plate swap is (outside the mask; inside a blink / on the action), mask threshold
TIMING = {
    "walk": dict(t0=0.10, t1=1.98, pick="every2"),          # taps 0.55 / 1.05, puddle 1.5, gate latch 1.95
    "feet": dict(t0=2.62, t1=3.95, pick="every2"),          # left flip-flop off 3.15, bare step in 3.55
    "turn": dict(t0=8.40, t1=9.08, pick="every2"),          # turn starts 8.4, bare steps out 8.62 / 8.98
    "reach": dict(t0=10.30, t1=10.92, pick="every2"),       # reach 10.4, ladle on hand 10.9
    "lean": dict(t0=14.40, t1=14.92, pick="every2"),        # head to shoulder 14.75 (S7-03 cut 14.4)
}


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def plate(name):
    p = CLEAN601 if name == "clean601" else FR / f"{name}.png"
    a = np.asarray(Image.open(p).convert("RGB"), np.float32)[:PH, :PW]
    return np.pad(a, ((0, PH - a.shape[0]), (0, PW - a.shape[1]), (0, 0)), mode="edge")


def read_clip(path, size, crop):
    w, h = size
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    vid = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    x0, y0, x1, y1 = crop
    return [np.asarray(Image.fromarray(f).resize((x1 - x0, y1 - y0), Image.LANCZOS), np.float32) for f in vid]


def lap_energy(a, m):
    return float((np.abs(nd.laplace(a.mean(2))) * m).sum() / max(m.sum(), 1))


def unsharp(a, k, sigma=1.0):
    return a + k * (a - nd.gaussian_filter(a, (sigma, sigma, 0)))


def sharpen_to(fr, core, target, cap=1.5):
    ks = []
    for f in fr:
        lo, hi = 0.0, cap
        if lap_energy(np.clip(unsharp(f, hi), 0, 255), core) < target:
            ks.append(hi); continue
        for _ in range(14):
            k = (lo + hi) / 2
            lo, hi = (k, hi) if lap_energy(np.clip(unsharp(f, k), 0, 255), core) < target else (lo, k)
        ks.append(k)
    return [np.clip(unsharp(f, k), 0, 255) for f, k in zip(fr, ks)], ks


def pick_idx(pick, n):
    if "," in pick:
        idx = [int(x) for x in pick.split(",")]
    elif pick.startswith("range"):           # range:a:b:step
        _, a, b, s = pick.split(":")
        idx = list(range(int(a), int(b) + 1, int(s)))
    else:
        idx = {"all": list(range(n)), "every2": list(range(0, n, 2)), "every3": list(range(0, n, 3))}[pick]
    return idx


class Move:
    def __init__(self, move, clip, pick=None, t0=None, t1=None, thr=40.0):
        self.move = move
        cfg = CROPS[move]
        tm = dict(TIMING[move])
        if pick: tm["pick"] = pick
        if t0 is not None: tm["t0"] = t0
        if t1 is not None: tm["t1"] = t1
        self.tm = tm
        self.crop = X0, Y0, X1, Y1 = cfg["crop"]
        self.A = plate(cfg["first"])
        rev = cfg["last"] == "reverse"
        self.Bname = cfg["first"] if rev else cfg["last"]
        self.Aname = None if rev else cfg["first"]
        self.B = plate(self.Bname) if self.Bname else None
        fr = read_clip(clip, cfg["size"], self.crop)
        if rev:
            fr = fr[::-1]
            self.A = None
        ac = self.A[Y0:Y1, X0:X1] if self.A is not None else None
        bc = self.B[Y0:Y1, X0:X1] if self.B is not None else None
        # colour: per channel gain/offset fitted on the ends that have a plate
        pa, pb = [], []
        if ac is not None: pa.append(fr[0].reshape(-1, 3)); pb.append(ac.reshape(-1, 3))
        if bc is not None: pa.append(fr[-1].reshape(-1, 3)); pb.append(bc.reshape(-1, 3))
        a, b = np.concatenate(pa), np.concatenate(pb)
        G = b.std(0) / np.maximum(a.std(0), 1e-3)
        O = b.mean(0) - G * a.mean(0)
        self.gain, self.off = G.tolist(), O.tolist()
        fr = [f * G + O for f in fr]
        self.err0 = float(np.abs(fr[0] - ac).mean()) if ac is not None else None
        self.err1 = float(np.abs(fr[-1] - bc).mean()) if bc is not None else None
        # low-frequency residual: the first drawing lands on the first plate, the last on the last (tone only)
        n_ = len(fr) - 1
        e0 = nd.gaussian_filter(ac - fr[0], (6, 6, 0)) if ac is not None else 0
        e1 = nd.gaussian_filter(bc - fr[-1], (6, 6, 0)) if bc is not None else 0
        if ac is None: e0 = e1
        if bc is None: e1 = e0
        fr = [f + (1 - i / n_) * e0 + (i / n_) * e1 for i, f in enumerate(fr)]
        self.raw = fr
        self.idx = pick_idx(tm["pick"], len(fr))
        if self.idx[-1] != len(fr) - 1:
            self.idx.append(len(fr) - 1)
        if move == "walk":
            self._walk(fr)
        else:
            self._fixed(fr, ac, bc, thr)

    # ------------------------------------------------------------------ the handover method: ONE fixed soft mask
    def _fixed(self, fr, ac, bc, thr):
        X0, Y0, X1, Y1 = self.crop
        bl = [nd.gaussian_filter(f, (3, 3, 0)) for f in fr]
        mv = np.zeros(fr[0].shape[:2], np.float32)
        for f in bl[1:-1]:
            mv = np.maximum(mv, np.minimum(np.abs(f - bl[0]).max(2), np.abs(f - bl[-1]).max(2)))
        u = mv > thr
        if ac is not None and bc is not None:
            u |= nd.gaussian_filter(np.abs(ac - bc).max(2), 2) > 25          # where the two plates differ (the figures)
        u = nd.binary_opening(u, iterations=3)
        lab, n = nd.label(u)
        if n:
            s_ = nd.sum(u, lab, range(1, n + 1))
            u = np.isin(lab, 1 + np.flatnonzero(s_ > 1500))
        u = nd.binary_fill_holes(nd.binary_closing(u, iterations=10))
        u = nd.binary_dilation(u, iterations=12)
        # never past the crop edge: fade to 0 over the last 24 px
        edge = np.ones_like(u, np.float32)
        r = 24
        ramp = np.clip(np.arange(edge.shape[1]) / r, 0, 1) * np.clip((edge.shape[1] - 1 - np.arange(edge.shape[1])) / r, 0, 1)
        rampy = np.clip(np.arange(edge.shape[0]) / r, 0, 1) * np.clip((edge.shape[0] - 1 - np.arange(edge.shape[0])) / r, 0, 1)
        # keep the mask open at a crop edge that is also the picture edge
        if X0 == 0: ramp[:r] = 1
        if X1 >= PW - 1: ramp[-r:] = 1
        if Y0 == 0: rampy[:r] = 1
        if Y1 >= PH - 1: rampy[-r:] = 1
        edge = rampy[:, None] * ramp[None, :]
        self.mask_hard = u
        al = np.clip(nd.gaussian_filter(u.astype(np.float32), 5.0) * 1.25, 0, 1) * edge
        al[al < 0.004] = 0
        self.alpha = al
        core = nd.binary_erosion(u, iterations=6).astype(np.float32)
        ref = [x for x in (ac, bc) if x is not None]
        self.lap_plate = float(np.mean([lap_energy(x, core) for x in ref]))
        self.lap_raw = [lap_energy(fr[i], core) for i in self.idx]
        fr, self.ks = sharpen_to([fr[i] for i in self.idx], core, self.lap_plate)
        self.lap_out = [lap_energy(f, core) for f in fr]
        self.draw = fr                                        # crop px, one per picked index
        self.mats = None

    # ------------------------------------------------------------------ the walk method: matte per drawing vs clean
    def _walk(self, fr):
        X0, Y0, X1, Y1 = self.crop
        self.clean = plate("clean601")
        cc = self.clean[Y0:Y1, X0:X1]
        ac, bc = self.A[Y0:Y1, X0:X1], self.B[Y0:Y1, X0:X1]
        # per drawing: where the drawing differs from the clean lane (him, his reflection, the gate as it swings)
        mats = []
        for f in fr:
            d = np.abs(nd.gaussian_filter(f, (1.2, 1.2, 0)) - nd.gaussian_filter(cc, (1.2, 1.2, 0))).max(2)
            m = nd.binary_opening(d > 22, iterations=1)
            lab, n = nd.label(m)
            if n:
                s = nd.sum(m, lab, range(1, n + 1))
                m = np.isin(lab, 1 + np.flatnonzero(s > 150))
            m = nd.binary_fill_holes(nd.binary_closing(m, iterations=4))
            mats.append(m)
        # the ends: the plates' own figure areas
        mA = nd.binary_dilation(nd.gaussian_filter(np.abs(ac - cc).max(2), 1.5) > 14, iterations=2)
        mB = nd.binary_dilation(nd.gaussian_filter(np.abs(bc - cc).max(2), 1.5) > 14, iterations=2)
        self.mA, self.mB = mA, mB
        core = nd.binary_erosion(mB | mA, iterations=3).astype(np.float32)
        self.lap_plate = (lap_energy(ac, nd.binary_erosion(mA, iterations=3).astype(np.float32)) +
                          lap_energy(bc, nd.binary_erosion(mB, iterations=3).astype(np.float32))) / 2
        sel = [fr[i] for i in self.idx]
        self.lap_raw = [lap_energy(f, nd.binary_erosion(mats[i], iterations=3).astype(np.float32)) for f, i in zip(sel, self.idx)]
        out, ks = [], []
        for f, i in zip(sel, self.idx):
            c = nd.binary_erosion(mats[i], iterations=3).astype(np.float32)
            g, k = sharpen_to([f], c if c.sum() > 300 else core, self.lap_plate, cap=1.2)
            out.append(g[0]); ks.append(k[0])
        self.ks = ks
        self.lap_out = [lap_energy(f, nd.binary_erosion(mats[i], iterations=3).astype(np.float32)) for f, i in zip(out, self.idx)]
        self.draw = out
        self.mats = [mats[i] for i in self.idx]
        u = np.zeros_like(mats[0])
        for m in mats:
            u |= m
        self.mask_hard = u | mA | mB
        self.alpha = None

    # ------------------------------------------------------------------ full plates per drawing + timing
    def build(self, faces=None):
        """faces: callable(move, j, plate) -> plate, pasting the plates' own features (faces.py)."""
        X0, Y0, X1, Y1 = self.crop
        n = len(self.draw)
        tm = self.tm
        f0, f1 = round(tm["t0"] * FPS), round(tm["t1"] * FPS)
        self.frames24 = [round(f0 + (f1 - f0) * j / (n - 1)) for j in range(n)]
        self.plates, self.alphas_full = [], []
        for j, D in enumerate(self.draw):
            if self.move == "walk":
                out = self.clean.copy()
                a = nd.gaussian_filter(nd.binary_dilation(self.mats[j], iterations=1).astype(np.float32), 1.0)
                a = np.clip(a * 1.15, 0, 1)
                if j == 0:
                    out = self.A.copy(); a = np.zeros_like(a)
                elif j == n - 1:
                    out = self.B.copy(); a = np.zeros_like(a)
                sub = out[Y0:Y1, X0:X1]
                out[Y0:Y1, X0:X1] = sub * (1 - a[..., None]) + D * a[..., None]
                if j in (0, n - 1):                    # the plates' own figure areas (for the builder's person mask)
                    a = (self.mA if j == 0 else self.mB).astype(np.float32)
                af = np.zeros((PH, PW), np.float32); af[Y0:Y1, X0:X1] = a
            else:
                under = self.B if self.B is not None else self.A
                if self.A is not None and self.B is not None and j < n // 2:
                    under = self.A
                out = under.copy()
                a3 = self.alpha[..., None]
                out[Y0:Y1, X0:X1] = under[Y0:Y1, X0:X1] * (1 - a3) + D * a3
                if j == 0 and self.A is not None:
                    out = self.A.copy()
                if j == n - 1 and self.B is not None:
                    out = self.B.copy()
                af = np.zeros((PH, PW), np.float32); af[Y0:Y1, X0:X1] = self.alpha
            if faces is not None:
                out = faces(self, j, out)
            self.plates.append(out)
            self.alphas_full.append(af)
        return self

    def index_at(self, t):
        f = int(np.floor(t * FPS + 1e-6))
        if f < self.frames24[0]:
            return None
        i = 0
        for j, fj in enumerate(self.frames24):
            if f >= fj:
                i = j
        return i

    def plate_at(self, t):
        i = self.index_at(t)
        if i is None:
            return self.A if self.A is not None else self.plates[0]
        return self.plates[i]


# ------------------------------------------------------------------------------------------------ checks + pictures
def checks(M, tag, clip):
    X0, Y0, X1, Y1 = M.crop
    res = dict(move=M.move, clip=str(clip), drawings=len(M.plates), clip_idx=M.idx, frames24=M.frames24,
               times=[round(f / FPS, 3) for f in M.frames24], colour_gain=[round(g, 3) for g in M.gain],
               colour_offset=[round(o, 1) for o in M.off],
               first_vs_plate_crop_mean_abs=None if M.err0 is None else round(M.err0, 2),
               last_vs_plate_crop_mean_abs=None if M.err1 is None else round(M.err1, 2),
               mask_px=int(M.mask_hard.sum()), unsharp_k=[round(k, 2) for k in M.ks],
               print_sharpness_plate=round(M.lap_plate, 1), print_sharpness_raw=[round(x, 1) for x in M.lap_raw],
               print_sharpness_out=[round(x, 1) for x in M.lap_out])
    # outside the crop every pixel = a plate (no model pixel leaks)
    worst = 0.0
    for j, P in enumerate(M.plates):
        ref = M.clean if M.move == "walk" and 0 < j < len(M.plates) - 1 else (
            M.A if (M.A is not None and (j < len(M.plates) // 2 or M.B is None)) else M.B)
        o = np.ones((PH, PW), bool); o[Y0:Y1, X0:X1] = False
        worst = max(worst, float(np.abs(P - ref).max(2)[o].max()))
    res["outside_crop_max_abs_vs_plate"] = worst
    steps = [float(np.abs(P1 - P0).mean(2)[Y0:Y1, X0:X1][M.mask_hard].mean()) for P0, P1 in zip(M.plates, M.plates[1:])]
    res["step_change_in_mask_mean_abs"] = [round(s, 2) for s in steps]
    # flicker where the clip barely moves inside the mask
    raw = np.stack([M.raw[i] for i in M.idx])
    rng = (raw.max(0) - raw.min(0)).max(2)
    sm = M.mask_hard & (rng < 30)
    res["still_part_px"] = int(sm.sum())
    res["still_part_frame_to_frame_mean_abs"] = [round(float(np.abs(P1 - P0).mean(2)[Y0:Y1, X0:X1][sm].mean()), 2)
                                                for P0, P1 in zip(M.plates, M.plates[1:])] if sm.sum() else None
    (HERE / "work" / f"{tag}-checks.json").write_text(json.dumps(res, indent=1))
    return res


def pictures(M, tag, scale=0.5):
    X0, Y0, X1, Y1 = M.crop
    w, h = int((X1 - X0) * scale), int((Y1 - Y0) * scale)
    cols = min(len(M.plates), 6)
    rows = (len(M.plates) + cols - 1) // cols
    s = Image.new("RGB", (w * cols, h * rows))
    for j, P in enumerate(M.plates):
        t = Image.fromarray(np.clip(P[Y0:Y1, X0:X1] + 0.5, 0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
        ImageDraw.Draw(t).text((4, 4), f"{j} c{M.idx[j]} {M.frames24[j] / FPS:.2f}s", fill=(255, 40, 40))
        s.paste(t, ((j % cols) * w, (j // cols) * h))
    s.save(HERE / "work" / f"{tag}-strip.png")
    if M.alpha is not None:
        v = M.plates[0][Y0:Y1, X0:X1].copy()
        v = v * (1 - 0.5 * M.alpha[..., None]) + np.array([255, 0, 0]) * 0.5 * M.alpha[..., None]
        Image.fromarray(np.clip(v, 0, 255).astype(np.uint8)).save(HERE / "work" / f"{tag}-mask.png")


def export(M, tag):
    d = HERE / M.move / "frames"
    d.mkdir(parents=True, exist_ok=True)
    for p in d.glob("*.png"):
        p.unlink()
    chart = []
    for j, (P, f) in enumerate(zip(M.plates, M.frames24)):
        fn = d / f"{M.move}-{j:02d}.png"
        Image.fromarray(np.clip(P + 0.5, 0, 255).astype(np.uint8)).save(fn)
        if M.move == "walk":                      # his figure per drawing (the builder keeps shimmer/rings off him)
            Image.fromarray((np.clip(M.alphas_full[j], 0, 1) * 255).astype(np.uint8)).save(fn.with_name(fn.stem + "-matte.png"))
        chart.append({"frame24": f, "time": round(f / FPS, 4), "plate": fn.name})
    (d / "chart.json").write_text(json.dumps({"move": M.move, "clip": tag, "before": M.Aname or "(drawing 00)",
                                              "drawings": chart, "after": M.Bname or "(last drawing held)"}, indent=1))


def load_move(move, clip, tag=None, **kw):
    import faces as FX
    M = Move(move, clip, **kw)
    M.build(FX.for_move(move))
    return M


if __name__ == "__main__":
    move, clip = sys.argv[1], HERE / sys.argv[2]
    tag = opt("--tag", Path(sys.argv[2]).stem)
    kw = dict(pick=opt("--pick", None), thr=float(opt("--thr", 40)))
    if "--t0" in sys.argv: kw["t0"] = float(opt("--t0", 0))
    if "--t1" in sys.argv: kw["t1"] = float(opt("--t1", 0))
    M = load_move(move, clip, **kw)
    r = checks(M, tag, clip)
    print(json.dumps(r))
    pictures(M, tag)
    if "--export" in sys.argv:
        export(M, tag)
