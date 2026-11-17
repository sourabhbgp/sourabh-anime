"""Walk pilot: only his walking figure from the video model, over the clean plate, under v4's own layers and camera.

  python composite.py raw/<clip>.mp4 --t0 19.25 --t1 22.6 [--pick all|drop4|every2] [--rate 16] [--tag w1a]
     (.venv-parler)   t0/t1 = scene time of the clip's first / last frame (its frames are spread evenly between)
  -> work/<tag>-strip.png       the figure every few drawings (plate px, 2x)
     work/<tag>-feet.png        foot track: one row per drawing of the ground band (planted feet = vertical lines)
     work/<tag>-checks.json     matte, colour, sharpness, seam, feet, motion steps
     work/<tag>-right.mp4       v4's S3-06 window with the walk (24 fps, no audio)
     S3-06-walk-<tag>-compare.mp4 / -compare-phone.mp4   left v4 as is, right the walk, 3 passes, v4's sound

How: the clip is a 640x640 plate crop (prep.CROP) at 960x960; it comes back down to plate px. Its colour is matched to
the clean plate per channel from frame 0 (frame 0 IS the clean plate). His matte per drawing = where the drawing
differs from the model's own frame 0 (blurred, thresholded, cleaned, holes filled), only inside his corridor (never the
friends: x < 398). The scooter is the clean plate's own pixels on top (he passes behind it). A soft contact shadow is
drawn under the matte's feet. Outside the matte every pixel is the clean plate, which is the plate outside his old area.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
S3 = HERE.parent
sys.path.insert(0, str(HERE))
import prep  # noqa: E402

CX0, CY0, CX1, CY1 = prep.CROP
CORR = (0, 740, 398, 1250)            # plate px: where his figure may be (left of the friends)
GROUND = 1226                         # plate y of his soles (plate: back sole 1224, front 1213)
SCOOT = [(0, 1000), (150, 990), (262, 1150), (262, 1300), (250, 1395), (0, 1395)]


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def load(p, size=(941, 1672)):
    im = Image.open(p).convert("RGB")
    if im.size != size:
        im = im.resize(size, Image.LANCZOS)
    return np.asarray(im, np.float32)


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


def scooter_matte(clean):
    """The scooter (and its mirror) from the clean plate: grey/dark pixels inside a loose polygon, filled."""
    H, W = clean.shape[:2]
    poly = Image.new("L", (W, H), 0)
    ImageDraw.Draw(poly).polygon(SCOOT, fill=255)
    poly = np.asarray(poly) > 0
    mx, mn = clean.max(2), clean.min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    m = ((sat < 0.33) | (clean.mean(2) < 55)) & poly
    m = nd.binary_opening(m, iterations=1)
    lab, n = nd.label(m)
    s = nd.sum(m, lab, range(1, n + 1))
    m = np.isin(lab, 1 + np.flatnonzero(s > 2000))
    m = nd.binary_fill_holes(nd.binary_closing(m, iterations=3))
    return nd.gaussian_filter(m.astype(np.float32), 0.7)


class Walk:
    def __init__(self, clip, t0, t1, pick="all", rate=None, thr=14.0):
        self.plate = load(prep.PLATE)
        self.clean = load(HERE / "in" / "S3-06-clean.png")
        self.him_plate = np.asarray(Image.open(HERE / "work" / "him-mask-a2.png"), np.float32) / 255
        self.scoot = scooter_matte(self.clean)
        fr = read_clip(clip)
        cc = self.clean[CY0:CY1, CX0:CX1]
        # colour: frame 0 is the clean plate: per channel gain/offset over the whole crop
        f0 = fr[0]
        self.gain, self.off = [], []
        for c in range(3):
            a, b = f0[..., c].ravel(), cc[..., c].ravel()
            g = float(b.std() / max(a.std(), 1e-3))
            self.gain.append(g); self.off.append(float(b.mean() - g * a.mean()))
        G, O = np.array(self.gain, np.float32), np.array(self.off, np.float32)
        fr = [f * G + O for f in fr]
        self.err0 = float(np.abs(fr[0] - cc).mean())
        # mattes (crop px): difference to the model's own frame 0, in the corridor
        x0, y0, x1, y1 = CORR
        corr = np.zeros(cc.shape[:2], bool)
        corr[y0 - CY0:y1 - CY0, x0 - CX0:x1 - CX0] = True
        b0 = nd.gaussian_filter(fr[0], (1.2, 1.2, 0))
        self.noise = []
        mats = []
        for f in fr:
            d = np.abs(nd.gaussian_filter(f, (1.2, 1.2, 0)) - b0).max(2)
            self.noise.append(float(np.percentile(d[corr], 50)))
            m = (d > thr) & corr
            m = nd.binary_opening(m, iterations=1)
            lab, n = nd.label(m)
            if n:
                s = nd.sum(m, lab, range(1, n + 1))
                m = np.isin(lab, 1 + np.flatnonzero(s > 120))
            m = nd.binary_fill_holes(nd.binary_closing(m, iterations=4))
            mats.append(m)
        # sharpness: unsharp so the last drawing's figure has the plate figure's fine detail
        core = nd.binary_erosion(mats[-1], iterations=3).astype(np.float32)
        pc = self.plate[CY0:CY1, CX0:CX1]
        target, raw = lap_energy(pc, core), lap_energy(fr[-1], core)
        lo, hi = 0.0, 4.0
        for _ in range(18):
            k = (lo + hi) / 2
            lo, hi = (k, hi) if lap_energy(np.clip(unsharp(fr[-1], k), 0, 255), core) < target else (lo, k)
        self.k = k if raw < target else 0.0
        self.lap_plate, self.lap_raw = target, raw
        # per drawing: the moving figure comes out softer than the still last drawing; bring each figure's fine
        # detail up to the plate figure's (k capped at 1.2 so no halos)
        ks = []
        for f, m_ in zip(fr, mats):
            core_i = nd.binary_erosion(m_, iterations=3).astype(np.float32)
            if core_i.sum() < 300:
                ks.append(self.k); continue
            lo, hi = 0.0, 1.2
            if lap_energy(np.clip(unsharp(f, hi), 0, 255), core_i) < target:
                ks.append(hi); continue
            for _ in range(14):
                k_ = (lo + hi) / 2
                lo, hi = (k_, hi) if lap_energy(np.clip(unsharp(f, k_), 0, 255), core_i) < target else (lo, k_)
            ks.append(k_)
        self.ks = ks
        fr = [np.clip(unsharp(f, k_), 0, 255) for f, k_ in zip(fr, ks)]
        # last drawing vs the plate's own figure (it should land on the plate)
        hp = self.him_plate[CY0:CY1, CX0:CX1] > 0.5
        self.iou_last = float((mats[-1] & hp).sum() / max((mats[-1] | hp).sum(), 1))
        self.last_vs_plate = float(np.abs(fr[-1] - pc).mean(2)[hp].mean())
        idx = {"all": lambda n: list(range(n)), "drop4": lambda n: [i for i in range(n) if i == 0 or i % 4],
               "every2": lambda n: list(range(0, n, 2))}[pick](len(fr))
        if idx[-1] != len(fr) - 1:
            idx.append(len(fr) - 1)
        self.idx = idx
        self.frames = [fr[i] for i in idx]
        self.mats = [mats[i] for i in idx]
        self.t0, self.t1 = t0, t1
        n = len(fr) - 1
        self.times = [t0 + (t1 - t0) * i / n for i in idx]   # scene time each drawing appears
        self.alphas = [self._alpha(m) for m in self.mats]
        self.shadows = [self._shadow(m) for m in self.mats]
        self._cache = {}

    @staticmethod
    def _alpha(m):
        a = nd.gaussian_filter(nd.binary_dilation(m, iterations=1).astype(np.float32), 1.0)
        return np.clip(a * 1.15, 0, 1)

    @staticmethod
    def _shadow(m):
        """Soft contact shadow: the matte's lowest 14 px (the feet), squashed onto the ground and blurred."""
        H, W = m.shape
        g = GROUND - CY0
        band = np.zeros_like(m)
        band[g - 16:g + 2] = m[g - 16:g + 2]
        s = nd.binary_dilation(band, iterations=3, structure=np.ones((1, 5), bool))
        s = np.roll(s, 4, axis=0)
        s = nd.gaussian_filter(s.astype(np.float32), (2.5, 5.0))
        return np.clip(s * 1.4, 0, 1) * 0.30

    def at(self, t):
        """Index of the drawing on screen at scene time t."""
        i = 0
        for j, tj in enumerate(self.times):
            if t + 1e-6 >= tj:
                i = j
        return i

    def plate_at(self, t):
        i = self.at(t)
        if i in self._cache:
            return self._cache[i]
        out = self.clean.copy()
        sub = out[CY0:CY1, CX0:CX1]
        a, sh = self.alphas[i][..., None], self.shadows[i][..., None]
        sub = sub * (1 - sh) + sub * 0.55 * sh                       # contact shadow (warm-dark multiply)
        sub = sub * (1 - a) + self.frames[i] * a
        out[CY0:CY1, CX0:CX1] = sub
        sc = self.scoot[..., None]
        out = out * (1 - sc) + self.clean * sc                       # the scooter stays in front of him
        if len(self._cache) > 64:
            self._cache.clear()
        self._cache[i] = out
        return out


def checks(W, tag):
    res = dict(clip=str(opt_clip), drawings=len(W.frames), times=[round(t, 3) for t in W.times],
               colour_gain=[round(g, 3) for g in W.gain], colour_offset=[round(o, 1) for o in W.off],
               frame0_vs_clean_mean_abs=round(W.err0, 2), unsharp_k=round(W.k, 2), unsharp_k_per_drawing=[round(k, 2) for k in W.ks[::4]],
               print_sharpness_plate=round(W.lap_plate, 1), print_sharpness_raw=round(W.lap_raw, 1),
               last_matte_iou_with_plate_figure=round(W.iou_last, 3),
               last_vs_plate_in_figure_mean_abs=round(W.last_vs_plate, 1),
               bg_noise_median=[round(x, 1) for x in W.noise[::4]])
    cx = []
    for m in W.mats:
        ys, xs = np.nonzero(m)
        cx.append(float(xs.mean()) if len(xs) else None)
    res["centroid_x"] = [None if c is None else round(c, 1) for c in cx]
    res["step_px"] = [None if (a is None or b is None) else round(b - a, 1) for a, b in zip(cx, cx[1:])]
    res["matte_px"] = [int(m.sum()) for m in W.mats]
    # feet: x ranges touching the ground band per drawing
    g = GROUND - CY0
    feet = []
    for m in W.mats:
        band = m[g - 12:g + 4].any(0)
        lab, n = nd.label(band)
        feet.append([[int(np.flatnonzero(lab == k)[0]), int(np.flatnonzero(lab == k)[-1])] for k in range(1, n + 1)])
    res["feet_x_ranges"] = feet
    # seam: composite vs clean on the alpha's soft ring, sharpness of the figure per drawing
    seam, lap = [], []
    for i, (f, a) in enumerate(zip(W.frames, W.alphas)):
        ring = (a > 0.05) & (a < 0.6)
        if ring.sum():
            full = W.plate_at(W.times[i])[CY0:CY1, CX0:CX1]
            seam.append(round(float(np.abs(full - W.clean[CY0:CY1, CX0:CX1]).mean(2)[ring].mean()), 1))
        core = nd.binary_erosion(W.mats[i], iterations=3).astype(np.float32)
        lap.append(round(lap_energy(f, core), 1) if core.sum() > 300 else None)
    res["seam_ring_mean_abs"] = seam
    res["print_sharpness_figure"] = lap
    # outside the corridor + scooter: the plate, exactly? (clean == plate outside his old area)
    full = W.plate_at(W.times[len(W.times) // 2])
    far = np.ones(full.shape[:2], bool)
    far[CORR[1] - 20:CORR[3] + 30, :CORR[2] + 20] = False
    res["outside_his_area_max_abs_vs_plate"] = float(np.abs(full - W.plate).max(2)[far].max())
    (HERE / "work" / f"{tag}-checks.json").write_text(json.dumps(res, indent=1))
    return res


def pictures(W, tag):
    # strip of the figure: every ~4th drawing, plate px region x 0..420, y 760..1250, at 1x
    sel = list(range(0, len(W.frames), max(1, len(W.frames) // 10)))
    if sel[-1] != len(W.frames) - 1:
        sel.append(len(W.frames) - 1)
    tiles = []
    for i in sel:
        im = W.plate_at(W.times[i])[760:1250, 0:420]
        t = Image.fromarray(im.astype(np.uint8))
        ImageDraw.Draw(t).text((6, 4), f"{W.times[i]:.2f}s #{W.idx[i]}", fill=(255, 40, 40))
        tiles.append(t)
    strip = Image.new("RGB", (420 * len(tiles), 490))
    for j, t in enumerate(tiles):
        strip.paste(t, (j * 420, 0))
    strip.save(HERE / "work" / f"{tag}-strip.png")
    # foot track: ground band of each drawing stacked (one row block per drawing)
    g = GROUND
    rows = [W.plate_at(t)[g - 30:g + 8, 0:420] for t in W.times]
    ft = Image.fromarray(np.concatenate(rows, 0).astype(np.uint8))
    ft.save(HERE / "work" / f"{tag}-feet.png")


def render(W, tag, win=(19.0, 23.0)):
    sys.argv = [sys.argv[0]]
    sys.path.insert(0, str(S3))
    import build_slideshow_v4 as V4                       # the scene exactly as v4 builds it (faces patch on)
    base_plate, base_shot = V4.plate, V4.render_shot
    now = [None]

    def render_shot(s, t):
        now[0] = t
        try:
            return base_shot(s, t)
        finally:
            now[0] = None

    def plate(name):
        if name == "S3-06" and now[0] is not None:
            im = Image.fromarray(np.clip(W.plate_at(now[0]) + 0.5, 0, 255).astype(np.uint8))
            return (im, *V4._inner(im))
        return base_plate(name)

    V4.plate, V4.render_shot = plate, render_shot
    fps = V4.RFPS
    n0, n1 = round(win[0] * fps), round(win[1] * fps)
    right = HERE / "work" / f"{tag}-right.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{V4.W}x{V4.H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf",
                            "14", "-pix_fmt", "yuv420p", str(right)], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        fr = V4.frame(n / fps)
        enc.stdin.write(fr.tobytes())
        if n == round(21.5 * fps):
            Image.fromarray(fr).save(HERE / "work" / f"{tag}-screen-21.5.png")
    enc.stdin.close(); enc.wait()
    v4 = S3 / "S3-slideshow-v4.mp4"
    a, d = win[0], win[1] - win[0]
    for out, ph in ((HERE / f"S3-06-walk-{tag}-compare.mp4", 1920), (HERE / f"S3-06-walk-{tag}-compare-phone.mp4", 720)):
        pw = ph * 9 // 16 // 2 * 2
        lab = Image.new("RGBA", (pw * 2, ph), (0, 0, 0, 0))
        dr = ImageDraw.Draw(lab)
        from PIL import ImageFont
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", ph // 42)
        for x, txt in ((16, "v4 as is"), (pw + 16, "video model: his walk")):
            bb = dr.textbbox((x, 14), txt, font=font)
            dr.rectangle((bb[0] - 8, bb[1] - 6, bb[2] + 8, bb[3] + 6), fill=(0, 0, 0, 150))
            dr.text((x, 14), txt, fill=(255, 255, 255, 255), font=font)
        lp = HERE / "work" / f"label-{ph}.png"
        lab.save(lp)
        fc = (f"[0:v]trim={a}:{a + d},setpts=PTS-STARTPTS,scale={pw}:{ph}:flags=lanczos[l];"
              f"[1:v]scale={pw}:{ph}:flags=lanczos[r];[l][r]hstack=inputs=2[s];[s][2:v]overlay=0:0,"
              f"loop=loop=2:size={n1 - n0}:start=0[v];"
              f"[0:a]atrim={a}:{a + d},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(d * 48000)}[au]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(v4), "-i", str(right), "-i", str(lp),
                        "-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "slow",
                        "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-r", str(fps),
                        "-movflags", "+faststart", str(out)], check=True)


if __name__ == "__main__":
    opt_clip = HERE / sys.argv[1]
    tag = opt("--tag", Path(sys.argv[1]).stem)
    W = Walk(opt_clip, float(opt("--t0", 19.25)), float(opt("--t1", 22.6)), opt("--pick", "all"),
             thr=float(opt("--thr", 14)))
    r = checks(W, tag)
    print(json.dumps({k: v for k, v in r.items() if k not in ("feet_x_ranges", "times")}))
    pictures(W, tag)
    if "--render" in sys.argv:
        render(W, tag)
