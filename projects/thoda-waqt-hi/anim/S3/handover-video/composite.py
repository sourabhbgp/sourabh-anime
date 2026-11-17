"""S3-07 handover from the video model: only arms, hands and the glass from the clip, through ONE fixed soft mask.

  python composite.py raw/<clip>.mp4 [--tag v1] [--pick every2|every3|0,3,6,..] [--touch-frame N]
         [--touch-f24 662] [--step 2] [--export] [--compare]                                                       (.venv-parler)
  -> work/<tag>-checks.json   colour, mask, sharpness, outside-mask check, glass track and jitter, flicker
     work/<tag>-strip.png     the crop per drawing (1x) / work/<tag>-hands-<i>.png  hands at 4x per drawing
     frames/<tag>/S3-07v<NN>.png + frames/<tag>/chart.json   full 940x1672 plates and their scene times (the hook)
     with --compare: S3-07-handover-<tag>-compare.mp4 (+ -phone): GIF version left, video right, real timing, sound

Plates: before the move = S3-07b; from the blink swap (f651, 27.125, inside the closed lids) = S3-07c outside the mask
(07c = 07b outside the hands/arms except his eyes, which are down). Inside the mask: the clip's drawings, colour matched
per channel, a low-frequency residual so the first drawing lands on 07b and the last on 07c (no pop), sharpened to the
plate's print detail. After the last drawing: 07c itself, held.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
S3 = HERE.parent
PROJ = HERE.parents[2]
FR = PROJ / "board" / "frames"
sys.path.insert(0, str(HERE))
import prep  # noqa: E402

CX0, CY0, CX1, CY1 = prep.CROP
FPS = 24
SWAP_F = 651                       # HANDOVER-07: 07b > move plates at f651 inside the closed lids (f650 half .. f653 half)


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def load(p):
    return np.asarray(Image.open(p).convert("RGB"), np.float32)


def read_clip(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    vid = np.frombuffer(raw, np.uint8).reshape(-1, prep.MH, prep.MW, 3)
    return [np.asarray(Image.fromarray(f).resize((CX1 - CX0, CY1 - CY0), Image.LANCZOS), np.float32) for f in vid]


def lap_energy(a, m):
    g = a.mean(2)
    return float((np.abs(nd.laplace(g)) * m).sum() / max(m.sum(), 1))


def unsharp(a, k, sigma=1.0):
    return a + k * (a - nd.gaussian_filter(a, (sigma, sigma, 0)))


class Hand:
    def __init__(self, clip, pick="every2", thr=50.0):
        self.B, self.C = load(FR / "S3-07b.png"), load(FR / "S3-07c.png")
        H, W = self.B.shape[:2]
        bc, cc = self.B[CY0:CY1, CX0:CX1], self.C[CY0:CY1, CX0:CX1]
        fr = read_clip(clip)
        # colour: per channel gain/offset fitted on both ends (frame 0 = 07b, last = 07c)
        a = np.concatenate([fr[0].reshape(-1, 3), fr[-1].reshape(-1, 3)])
        b = np.concatenate([bc.reshape(-1, 3), cc.reshape(-1, 3)])
        G = b.std(0) / np.maximum(a.std(0), 1e-3)
        O = b.mean(0) - G * a.mean(0)
        self.gain, self.off = G.tolist(), O.tolist()
        fr = [f * G + O for f in fr]
        self.err0 = float(np.abs(fr[0] - bc).mean()); self.err1 = float(np.abs(fr[-1] - cc).mean())
        # ONE fixed mask (crop px): the union over the move of where the clip differs from its first or last
        # drawing, plus where 07b and 07c differ (the hands at both ends). Faces are above the crop.
        bl = [nd.gaussian_filter(f, (3, 3, 0)) for f in fr]
        mv = np.zeros(bc.shape[:2], np.float32)
        for f in bl[1:-1]:
            mv = np.maximum(mv, np.minimum(np.abs(f - bl[0]).max(2), np.abs(f - bl[-1]).max(2)))
        self.motion = mv
        # + every pixel where 07c is redrawn against 07b (seq07 redrew the jacket/arms region, not only the hands):
        # inside the mask the clip carries 07b to 07c, so outside it 07b == 07c (except his eyes, above the crop)
        u = (mv > thr) | (np.abs(bc - cc).max(2) > 2)
        u = nd.binary_opening(u, iterations=3)
        lab, n = nd.label(u)
        if n:
            s_ = nd.sum(u, lab, range(1, n + 1))
            u = np.isin(lab, 1 + np.flatnonzero(s_ > 1500))
        u = nd.binary_fill_holes(nd.binary_closing(u, iterations=10))
        u |= np.abs(bc - cc).max(2) > 0                   # every redrawn pixel, specks included (after opening)
        u = nd.binary_dilation(u, iterations=12)
        self.mask_hard = u
        al = np.clip(nd.gaussian_filter(u.astype(np.float32), 5.0) * 1.25, 0, 1)
        al[al < 0.004] = 0
        self.alpha = al                                   # crop px, fixed for every drawing
        self.alpha_full = np.zeros(self.B.shape[:2], np.float32)
        self.alpha_full[CY0:CY1, CX0:CX1] = al
        # low-frequency residual: drawing 0 lands on 07b, the last on 07c (colour/tone only; no fine-detail ghost)
        e0 = nd.gaussian_filter(bc - fr[0], (6, 6, 0)); e1 = nd.gaussian_filter(cc - fr[-1], (6, 6, 0))
        n_ = len(fr) - 1
        fr = [f + (1 - i / n_) * e0 + (i / n_) * e1 for i, f in enumerate(fr)]
        # sharpness: bring each drawing's masked area up to the plate's print detail (k capped)
        core = nd.binary_erosion(u, iterations=6).astype(np.float32)
        target = (lap_energy(bc, core) + lap_energy(cc, core)) / 2
        ks = []
        for f in fr:
            lo, hi = 0.0, 1.5
            if lap_energy(np.clip(unsharp(f, hi), 0, 255), core) < target:
                ks.append(hi); continue
            for _ in range(14):
                k = (lo + hi) / 2
                lo, hi = (k, hi) if lap_energy(np.clip(unsharp(f, k), 0, 255), core) < target else (lo, k)
            ks.append(k)
        self.ks, self.lap_plate = ks, target
        self.lap_raw = [lap_energy(f, core) for f in fr]
        fr = [np.clip(unsharp(f, k), 0, 255) for f, k in zip(fr, ks)]
        self.lap_out = [lap_energy(f, core) for f in fr]
        self.raw = fr
        idx = ([int(x) for x in pick.split(",")] if "," in pick else
               {"all": lambda m: list(range(m)), "every2": lambda m: list(range(0, m, 2)),
                "every3": lambda m: list(range(0, m, 3)),
                "drop4": lambda m: [i for i in range(m) if i == 0 or i % 4]}[pick](len(fr)))
        if idx[-1] != len(fr) - 1:
            idx.append(len(fr) - 1)
        self.idx = idx
        a3 = self.alpha[..., None]
        self.plates = []
        for i in idx:
            out = self.C.copy()
            out[CY0:CY1, CX0:CX1] = self.C[CY0:CY1, CX0:CX1] * (1 - a3) + fr[i] * a3
            self.plates.append(out)
        # the very first drawing IS 07b's hands (pixel exact) on the 07c underlay; the last IS 07c
        self.plates[0] = self.C.copy(); self.plates[0][CY0:CY1, CX0:CX1] = self.C[CY0:CY1, CX0:CX1] * (1 - a3) + bc * a3
        self.plates[-1] = self.C.copy()
        self.times = None

    def set_times(self, touch_frame, touch_f24=662, step=2):
        """Even timing: one drawing every `step` 24 fps frames (on twos), placed so the drawing nearest the clip's
        first-touch frame lands on touch_f24 (f662 = 27.583, the finger sound 27.6). 07c (the last) then holds."""
        jt = min(range(len(self.idx)), key=lambda j: abs(self.idx[j] - touch_frame))
        self.frames24 = [touch_f24 + step * (j - jt) for j in range(len(self.idx))]
        self.times = [f / FPS for f in self.frames24]

    def plate_at(self, t):
        """Full 940x1672 float plate at scene time t: 07b until the first drawing, then the drawings, then 07c held.
        Before the blink swap (f651) the eyes (outside the mask) are 07b's."""
        f = int(round(t * FPS))
        if f < self.frames24[0]:
            return self.B
        i = 0
        for j, fj in enumerate(self.frames24):
            if f >= fj:
                i = j
        if f < SWAP_F:
            a = self.alpha_full[..., None]
            return self.plates[i] * a + self.B * (1 - a)
        return self.plates[i]


# ---------------------------------------------------------------------------------------------------------------
def ncc_map(img, tpl):
    """Normalized cross-correlation of tpl over img (valid positions; top-left index)."""
    from scipy.signal import fftconvolve
    img = np.asarray(img, np.float64); tpl = np.asarray(tpl, np.float64)
    img = img - img.mean()
    th, tw = tpl.shape
    t = tpl - tpl.mean(); tn = np.sqrt((t * t).sum())
    num = fftconvolve(img, t[::-1, ::-1], mode="valid")
    s1 = fftconvolve(img, np.ones_like(t), mode="valid")
    s2 = fftconvolve(img * img, np.ones_like(t), mode="valid")
    var = np.maximum(s2 - s1 * s1 / t.size, 1e-6)
    return num / (np.sqrt(var) * tn)


GT_BOX = (382, 970, 66, 40)          # 07b: the glass top (rim + chai surface), x, y, w, h (plate px)
GT_BOX_C = (205, 985, 95, 65)       # 07c: a loose box round its glass top; the template is refined inside it


def _templates():
    x, y, w, h = GT_BOX
    B, C = load(FR / "S3-07b.png").mean(2), load(FR / "S3-07c.png").mean(2)
    tb = B[y:y + h, x:x + w]
    tpls = []
    for sc in (1.0, 1.06, 1.12, 1.18, 1.24, 1.30, 1.36):
        t = np.asarray(Image.fromarray(tb.astype(np.float32), "F").resize((round(w * sc), round(h * sc)), Image.BICUBIC))
        tpls.append(("b%.2f" % sc, t))
    # 07c's own glass top: best match of the scaled 07b templates inside the loose 07c box
    cx, cy, cw, ch = GT_BOX_C
    best = None
    for nm, t in tpls:
        mm = ncc_map(C[cy - 10:cy + ch + 10, cx - 10:cx + cw + 10], t)
        yy, xx = np.unravel_index(np.argmax(mm), mm.shape)
        if best is None or mm[yy, xx] > best[0]:
            best = (mm[yy, xx], cy - 10 + yy, cx - 10 + xx, t.shape)
    _, ty, tx, (th, tw) = best
    tpls.append(("c", C[ty:ty + th, tx:tx + tw]))
    return tpls, (tx + tw / 2, ty + th / 2)


def glass_track(plates, prev=None):
    """Glass top centre per drawing (plate px). Templates: the glass top of 07b at 4 scales (the glass is drawn a bit
    larger once he holds it) and 07c's own glass top. Per drawing the NCC local peaks of all templates inside a search
    window; the one that scores best on ncc - distance/150 to the previous drawing's position is kept."""
    tpls, c_centre = _templates()
    x, y, w, h = GT_BOX
    WY, WX = (860, 1180), (150, 600)
    prev = prev or (x + w / 2, y + h / 2)
    out = []
    for P in plates:
        g = P.mean(2)[WY[0]:WY[1], WX[0]:WX[1]]
        cands = []
        for nm, tpl in tpls:
            mm = ncc_map(g, tpl)
            mx = nd.maximum_filter(mm, size=9)
            for (py, px) in np.argwhere((mm == mx) & (mm > 0.3)):
                cands.append((float(mm[py, px]), int(py), int(px), nm, mm, tpl.shape))
        def centre(c):
            return WX[0] + c[2] + c[5][1] / 2, WY[0] + c[1] + c[5][0] / 2
        def score(c):
            cx, cy = centre(c)
            return c[0] - np.hypot(cx - prev[0], cy - prev[1]) / 3000
        c = max(cands, key=score)
        r, py, px, nm, mm, sh = c
        def sub(a, b, c_):
            d = a - 2 * b + c_
            return 0.0 if d == 0 else 0.5 * (a - c_) / d
        dy = sub(mm[py - 1, px], mm[py, px], mm[py + 1, px]) if 0 < py < mm.shape[0] - 1 else 0
        dx = sub(mm[py, px - 1], mm[py, px], mm[py, px + 1]) if 0 < px < mm.shape[1] - 1 else 0
        cx, cy = centre(c)
        cx, cy = cx + dx, cy + dy
        prev = (cx, cy)
        out.append({"x": round(float(cx), 2), "y": round(float(cy), 2), "ncc": round(r, 3), "tpl": nm})
    return out, c_centre


def checks(Hd, tag, clip):
    res = dict(clip=str(clip), drawings=len(Hd.plates), clip_idx=Hd.idx, frames24=Hd.frames24,
               times=[round(t, 3) for t in Hd.times],
               colour_gain=[round(g, 3) for g in Hd.gain], colour_offset=[round(o, 1) for o in Hd.off],
               first_vs_07b_crop_mean_abs=round(Hd.err0, 2), last_vs_07c_crop_mean_abs=round(Hd.err1, 2),
               mask_px=int(Hd.mask_hard.sum()), unsharp_k=[round(k, 2) for k in Hd.ks],
               print_sharpness_plate=round(Hd.lap_plate, 1), print_sharpness_raw=[round(x, 1) for x in Hd.lap_raw],
               print_sharpness_out=[round(x, 1) for x in Hd.lap_out])
    # outside the mask every pixel = the underlay (07c; and 07c == 07b there except his eyes)
    a = np.zeros(Hd.C.shape[:2], np.float32); a[CY0:CY1, CX0:CX1] = Hd.alpha
    worst = 0.0
    for P in Hd.plates:
        worst = max(worst, float(np.abs(P - Hd.C).max(2)[a == 0].max()))
    res["outside_mask_max_abs_vs_07c"] = worst
    B, C = Hd.B, Hd.C
    eyes = np.abs(B - C).max(2) > 0
    eyes[CY0:CY1, CX0:CX1] &= Hd.alpha == 0
    ys, xs = np.nonzero(eyes & (a == 0))
    res["07b_vs_07c_outside_mask_bbox"] = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else None
    # pop at the ends: the second drawing vs the first, the last clip drawing vs 07c (inside the mask)
    m = a > 0.5
    steps = [float(np.abs(P1 - P0).mean(2)[m].mean()) for P0, P1 in zip(Hd.plates, Hd.plates[1:])]
    res["step_change_in_mask_mean_abs"] = [round(s, 2) for s in steps]
    # flicker in the still part of the mask: pixels that never move much from first to last of the raw clip
    stillm = np.zeros_like(m)
    raw = np.stack([Hd.raw[i] for i in Hd.idx])
    rng = (raw.max(0) - raw.min(0)).max(2)
    sm = (Hd.alpha > 0.5) & (rng < 30)
    stillm[CY0:CY1, CX0:CX1] = sm
    res["still_part_of_mask_px"] = int(sm.sum())
    res["still_part_frame_to_frame_mean_abs"] = [round(float(np.abs(P1 - P0).mean(2)[stillm].mean()), 2)
                                                for P0, P1 in zip(Hd.plates, Hd.plates[1:])] if sm.sum() else None
    gt, _ = glass_track(Hd.plates)
    res["glass"] = gt
    xs_ = np.array([g["x"] for g in gt]); ys_ = np.array([g["y"] for g in gt])
    v = np.hypot(np.diff(xs_), np.diff(ys_))
    acc = np.hypot(np.diff(xs_, 2), np.diff(ys_, 2))
    res["glass_step_px"] = [round(x, 1) for x in v]
    res["glass_accel_px"] = [round(x, 1) for x in acc]
    (HERE / "work" / f"{tag}-checks.json").write_text(json.dumps(res, indent=1))
    return res


def pictures(Hd, tag):
    tiles = []
    for j, P in enumerate(Hd.plates):
        t = Image.fromarray(P[880:1560, 0:680].astype(np.uint8)).resize((340, 340), Image.LANCZOS)
        ImageDraw.Draw(t).text((4, 4), f"{j} c{Hd.idx[j]} f{Hd.frames24[j]}", fill=(255, 40, 40))
        tiles.append(t)
    cols = 7
    rows = (len(tiles) + cols - 1) // cols
    s = Image.new("RGB", (340 * cols, 340 * rows))
    for j, t in enumerate(tiles):
        s.paste(t, ((j % cols) * 340, (j // cols) * 340))
    s.save(HERE / "work" / f"{tag}-strip.png")
    # hands at 4x (region of both men's hands and the glass over the move), one file per drawing
    (HERE / "work" / f"{tag}-hands").mkdir(exist_ok=True)
    for j, P in enumerate(Hd.plates):
        Image.fromarray(P[940:1460, 60:640].astype(np.uint8)).resize((580 * 2, 520 * 2), Image.LANCZOS).save(
            HERE / "work" / f"{tag}-hands" / f"{j:02d}.png")
    # mask view
    v = Hd.C[CY0:CY1, CX0:CX1].copy()
    v = v * (1 - 0.5 * Hd.alpha[..., None]) + np.array([255, 0, 0]) * 0.5 * Hd.alpha[..., None]
    Image.fromarray(v.astype(np.uint8)).save(HERE / "work" / f"{tag}-mask.png")


def export(Hd, tag):
    d = HERE / "frames" / tag
    d.mkdir(parents=True, exist_ok=True)
    for p in d.glob("*.png"):
        p.unlink()
    chart = []
    for j, (P, f) in enumerate(zip(Hd.plates, Hd.frames24)):
        name = "S3-07c" if j == len(Hd.plates) - 1 else f"S3-07v{j:02d}"
        fn = d / f"{name}.png"
        if f < SWAP_F:                                   # before the blink swap: 07b's eyes (outside the mask)
            a = Hd.alpha_full[..., None]
            P = P * a + Hd.B * (1 - a)
        Image.fromarray(np.clip(P + 0.5, 0, 255).astype(np.uint8)).save(fn)
        chart.append({"frame24": f, "time": round(f / FPS, 4), "plate": fn.name})
    (d / "chart.json").write_text(json.dumps({"before": "S3-07b (until f651)", "swap_f24": SWAP_F, "drawings": chart,
                                              "after": "S3-07c held to the cut"}, indent=1))


# ---- compare: GIF version (h01..h10, 07c on HANDOVER-07's chart) vs this, full plate, real timing, the S3 mix ----
GIF_CHART = [(651, "S3-07h01"), (654, "S3-07h02"), (656, "S3-07h03"), (658, "S3-07h04"), (660, "S3-07h05"),
             (662, "S3-07h06"), (666, "S3-07h07"), (669, "S3-07h08"), (672, "S3-07h09"), (674, "S3-07h10"),
             (677, "S3-07c")]
LIDS = {650: ("S3-07b", "half"), 651: ("S3-07b", "closed"), 652: ("S3-07b", "closed"), 653: ("S3-07a", "half")}


def lid(P, f):
    if f not in LIDS:
        return P
    src, st = LIDS[f]
    x, y, s = 180, 680, 200
    im = Image.open(S3 / "faces" / "lids" / f"{src}-him-{st}.png").convert("RGBA")
    rgba = np.asarray(im, np.float32)
    al = rgba[..., 3:] / 255
    out = P.copy()
    reg = out[y:y + s, x:x + s]
    h, w = reg.shape[:2]
    out[y:y + h, x:x + w] = reg * (1 - al[:h, :w]) + rgba[:h, :w, :3] * al[:h, :w]
    return out


def compare(Hd, tag, win=(26.6, 28.75)):
    gif = {n: load(FR / f"{n}.png") for _, n in GIF_CHART}
    def gif_at(f):
        if f < SWAP_F:
            return Hd.B
        cur = None
        for fj, n in GIF_CHART:
            if f >= fj:
                cur = n
        return gif[cur]
    n0, n1 = round(win[0] * FPS), round(win[1] * FPS)
    PW, PH = 540, 960
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
    raw = HERE / "work" / f"{tag}-sbs.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{PW * 2}x{PH}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12",
                            "-pix_fmt", "yuv420p", str(raw)], stdin=subprocess.PIPE)
    for f in range(n0, n1):
        L = lid(gif_at(f), f); R = lid(Hd.plate_at(f / FPS), f)
        im = Image.new("RGB", (PW * 2, PH))
        for k, (P, txt) in enumerate(((L, "GIF drawings (h01..h10)"), (R, "video model hands"))):
            t = Image.fromarray(np.clip(P + 0.5, 0, 255).astype(np.uint8)).resize((PW, int(PW * 1672 / 940)), Image.LANCZOS)
            im.paste(t.crop((0, 0, PW, PH)) if t.height >= PH else t, (k * PW, 0))
            d = ImageDraw.Draw(im)
            bb = d.textbbox((k * PW + 12, 10), txt, font=font)
            d.rectangle((bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4), fill=(0, 0, 0))
            d.text((k * PW + 12, 10), txt, fill=(255, 255, 255), font=font)
            d.text((k * PW + 12, PH - 34), f"{f / FPS:5.2f}s f{f}", fill=(255, 255, 255), font=font)
        enc.stdin.write(np.asarray(im).tobytes())
    enc.stdin.close(); enc.wait()
    wav = PROJ / "audio" / "S3" / "S3-FINAL-music.wav"
    a, d_ = win[0], win[1] - win[0]
    for out, scale in ((HERE / f"S3-07-handover-{tag}-compare.mp4", None),
                       (HERE / f"S3-07-handover-{tag}-compare-phone.mp4", "scale=808:720:flags=lanczos,")):
        fc = (f"[0:v]{scale or ''}loop=loop=2:size={n1 - n0}:start=0[v];"
              f"[1:a]atrim={a}:{a + d_},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(d_ * 48000)}[au]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-i", str(wav), "-filter_complex", fc,
                        "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "slow", "-crf", "15",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", str(FPS),
                        "-movflags", "+faststart", str(out)], check=True)


if __name__ == "__main__":
    clip = HERE / sys.argv[1]
    tag = opt("--tag", Path(sys.argv[1]).stem)
    Hd = Hand(clip, opt("--pick", "every2"), thr=float(opt("--thr", 50)))
    Hd.set_times(int(opt("--touch-frame", 12)), int(opt("--touch-f24", 662)), int(opt("--step", 2)))
    r = checks(Hd, tag, clip)
    print(json.dumps({k: v for k, v in r.items() if k not in ("glass",)}, indent=0))
    pictures(Hd, tag)
    if "--export" in sys.argv:
        export(Hd, tag)
    if "--compare" in sys.argv:
        compare(Hd, tag)
