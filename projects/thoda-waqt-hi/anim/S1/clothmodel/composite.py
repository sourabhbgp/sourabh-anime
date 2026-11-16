"""Cloth-model pilot: the video model's hair and skirt put on the plate inside the soft mask, under v4's rain, drips
and camera push, then a side by side with v4 as it is.

  python composite.py S1-01 --layer raw/r2b-S1-01.mp4:S1-01:skirt:drop4:12 --layer <hair clip>:S1-01-hair:hair:drop4:12
      [--tag final]     (run with .venv-parler; one --layer per part: clip:crop:parts:pick:drawings per second)
    -> work/<tag>-<plate>-right.mp4   the shot window with the model's motion (no audio)
       <plate>-compare.mp4            left v4 as is, right the model's motion, full size (2160x1920), 3 passes
       <plate>-compare-phone.mp4      the same at phone size (2 x 405x720)
       work/<tag>-<plate>-checks.json, -calm-peak.png, -strip.png, -changed.png

The model clip is 720x1280 of a 648x1152 plate crop (prep.py), so it is scaled DOWN onto the plate. Its colour is
matched to the plate per channel from frame 0 inside the mask, its sharpness with an unsharp mask (strength found so
the Laplacian energy inside the mask equals the plate's). Outside the mask every pixel is the plate's own.
pick: which model frames become drawings (PICKS); the model moves in groups of four frames with a near hold on
every fourth, so drop4 at 12 drawings a second = even steps on twos at the model's own speed.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "motion"))
import prep, masks                                    # noqa: E402

# scene time the window starts / ends (a little of the shots either side), and the shot's first visible moment
SHOT = {"S1-01": dict(win=(1.5, 4.2), t0=1.85, clean=(2.15, 3.65), close=(100, 640, 500, 1140)),
        "S1-03ha": dict(win=(9.25, 11.5), t0=9.55, clean=(9.85, 10.95), close=(120, 420, 520, 920))}


def opt(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def read_clip(path, size):
    w, h = prep.MW, prep.MH
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    vid = np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)
    return [np.asarray(Image.fromarray(f).resize(size, Image.LANCZOS)).astype(np.float32) for f in vid]


def lap_energy(a, m):
    g = a.mean(2)
    return float((np.abs(nd.laplace(g)) * m).sum() / m.sum())


def unsharp(a, k, sigma=1.0):
    return a + k * (a - nd.gaussian_filter(a, (sigma, sigma, 0)))


PICKS = {
    "all": lambda n: list(range(n)),
    # the model's motion comes in groups of four frames with the fourth step almost a hold (the video VAE's time
    # grouping): dropping every fourth frame leaves evenly spaced drawings
    "drop4": lambda n: [i for i in range(n) if i == 0 or i % 4],
    "every2": lambda n: list(range(0, n, 2)),
}


class Layer:
    """One model clip matched to the plate inside one part of the mask (hair or skirt)."""

    def __init__(self, name, plate, clip, cropkey, parts, pick, rate):
        self.clip, self.rate, self.pick = clip, float(rate), pick
        self.mask, _ = masks.build(name, set(parts.split("+")))
        x0, y0, x1, y1 = self.box = prep.CROPS[cropkey]
        m = self.mask[y0:y1, x0:x1].copy()
        # the mask may not touch this crop's border (the hair crop is tighter than the plate crop)
        e = 6
        m[:e] = 0; m[-e:] = 0; m[:, :e] = 0; m[:, -e:] = 0
        frames = read_clip(clip, (x1 - x0, y1 - y0))
        pc = plate[y0:y1, x0:x1]
        f0 = frames[0]
        inside = m > 0.5
        # colour: per channel gain and offset so frame 0 has the plate's mean and spread inside the mask
        self.gain, self.off = [], []
        for c in range(3):
            a, b = f0[..., c][inside], pc[..., c][inside]
            g = float(b.std() / max(a.std(), 1e-3))
            self.gain.append(g); self.off.append(float(b.mean() - g * a.mean()))
        cm = lambda f: f * np.array(self.gain, np.float32) + np.array(self.off, np.float32)   # noqa: E731
        # sharpness: unsharp strength that brings frame 0's fine detail up to the plate's
        target = lap_energy(pc, m)
        base = cm(f0)
        self.lap_plate, self.lap_raw = target, lap_energy(base, m)
        lo, hi = 0.0, 4.0
        for _ in range(18):
            k = (lo + hi) / 2
            if lap_energy(np.clip(unsharp(base, k), 0, 255), m) < target:
                lo = k
            else:
                hi = k
        self.k = k if self.lap_raw < target else 0.0
        frames = [np.clip(unsharp(cm(f), self.k), 0, 255) for f in frames]
        self.lap_after = lap_energy(frames[0], m)
        self.err0 = float((np.abs(frames[0] - pc).mean(2) * m).sum() / m.sum())   # frame 0 vs the plate
        self.frames = [frames[i] for i in PICKS[pick](len(frames))]             # the drawings shown, in order
        self.m, self.m3, self.pc = m, m[..., None], pc

    def idx(self, trel):
        return max(0, min(len(self.frames) - 1, int(np.floor(trel * self.rate + 1e-6))))


class Model:
    """plate_at(trel) = the full plate with every layer's drawing for that moment inside its mask."""

    def __init__(self, name, layers):
        self.name = name
        self.mask, plate = masks.build(name)
        self.plate = plate.astype(np.float32)
        self.layers = [Layer(name, self.plate, HERE / c, ck, parts, pick, rate) for c, ck, parts, pick, rate in layers]

    def plate_at(self, trel):
        out = self.plate.copy()
        for L in self.layers:
            x0, y0, x1, y1 = L.box
            out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - L.m3) + L.frames[L.idx(trel)] * L.m3
        return out


def main():
    name = sys.argv[1]
    # --layer clip:cropkey:parts:pick:rate   (rate = drawings per second of scene time), one per part
    layers = [sys.argv[i + 1].split(":") for i, a_ in enumerate(sys.argv) if a_ == "--layer"]
    tag = opt("--tag", "run")
    sh = SHOT[name]
    M = Model(name, layers)
    import build_motion_v4 as V4                      # the scene exactly as v4 builds it
    B = V4.B
    prev = B.animated_plate

    def animated_plate(nm, t, weather=True):
        if nm != name:
            return prev(nm, t, weather)
        c = B.cfg(nm)
        base = c["plate"]
        c["plate"] = M.plate_at(t - sh["t0"])        # her hair and skirt go on before rain rings, drips, the camera
        try:
            B._anim.pop((nm, round(t * B.RFPS), weather), None)
            return prev(nm, t, weather)
        finally:
            c["plate"] = base
            B._anim.pop((nm, round(t * B.RFPS), weather), None)

    B.animated_plate = animated_plate
    fps = B.RFPS
    n0, n1 = round(sh["win"][0] * fps), round(sh["win"][1] * fps)
    right = HERE / "work" / f"{tag}-{name}-right.mp4"
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                            f"{B.W}x{B.H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf",
                            "14", "-pix_fmt", "yuv420p", str(right)], stdin=subprocess.PIPE)
    keep = {}
    for n in range(n0, n1):
        fr = B.frame(n / fps)
        keep[n] = fr
        enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait()

    # ---- side by side: left v4 as is (cut from the v4 file), right the model's motion; 3 passes, v4's audio
    v4 = HERE.parent / "S1-motion-v4.mp4"
    a, d = sh["win"][0], sh["win"][1] - sh["win"][0]
    for out, ph in ((HERE / f"{name}-compare.mp4", 1920), (HERE / f"{name}-compare-phone.mp4", 720)):
        pw = ph * 9 // 16 // 2 * 2
        lab = Image.new("RGBA", (pw * 2, ph), (0, 0, 0, 0))
        dr = ImageDraw.Draw(lab)
        try:
            from PIL import ImageFont
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", ph // 42)
        except Exception:
            font = None
        for x, txt in ((16, "v4 as is"), (pw + 16, "video model: hair + skirt")):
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

    # ---- checks per layer (plate space, the matched drawings actually shown in the window)
    hp = lambda f: f.mean(2) - nd.gaussian_filter(f.mean(2), 2.0)                       # noqa: E731
    res = dict(plate=name, layers=[])
    for L in M.layers:
        m, fr = L.m, L.frames
        used = sorted({L.idx(n / fps - sh["t0"]) for n in range(n0, n1)})
        f0 = fr[used[0]]
        changed = [int((((np.abs(fr[i] - f0).max(2) > 24) * (m > 0.5))).sum()) for i in used]
        step = [float((np.abs(fr[b] - fr[a_]).mean(2) * m).sum() / m.sum()) for a_, b in zip(used, used[1:])]
        boil = [float((np.abs(hp(fr[b]) - hp(fr[a_])) * m).sum() / m.sum()) for a_, b in zip(used, used[1:])]
        ring = (m > 0.05) & (m < 0.6)                       # the seam: model minus plate on the mask's soft edge
        seam = [float(np.abs(fr[i] - L.pc).mean(2)[ring].mean()) for i in used]
        outside = nd.binary_dilation(m > 0.5, iterations=40) & (m < 0.05)   # motion the mask cut off
        cut = [int((np.abs(fr[i] - f0).max(2) > 40)[outside].sum()) for i in used]
        core = nd.binary_erosion(m > 0.95, iterations=20).astype(np.float32)
        lap = [lap_energy(fr[i], core) for i in used] if core.sum() > 500 else []
        res["layers"].append(dict(
            clip=str(L.clip.name), pick=L.pick, drawings_per_s=L.rate, drawings_shown=len(used),
            colour_gain=[round(g, 3) for g in L.gain], colour_offset=[round(o, 1) for o in L.off],
            unsharp_k=round(L.k, 2), frame0_vs_plate_mean_abs=round(L.err0, 2),
            print_sharpness_plate=round(lap_energy(L.pc, core), 1) if lap else None,
            print_sharpness_model_min_max=[round(min(lap), 1), round(max(lap), 1)] if lap else None,
            changed_px_peak=max(changed), seam_mean_abs_max=round(max(seam), 1), motion_cut_by_mask_px=max(cut),
            step_mean_abs=[round(s, 1) for s in step], boil_highpass=[round(s, 1) for s in boil]))
    (HERE / "work" / f"{tag}-{name}-checks.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))

    # ---- pictures: calm vs peak (screen), the strip of drawings, consecutive drawings at full size, changed map
    c0, c1 = round(sh["clean"][0] * fps), round(sh["clean"][1] * fps)
    ref = M.plate_at(c0 / fps - sh["t0"])
    npk = max(range(c0, c1 + 1), key=lambda n: int((np.abs(M.plate_at(n / fps - sh["t0"]) - ref).max(2) > 24).sum()))
    cp = Image.new("RGB", (B.W * 2 + 20, B.H), (255, 255, 255))
    cp.paste(Image.fromarray(keep[c0]), (0, 0)); cp.paste(Image.fromarray(keep[npk]), (B.W + 20, 0))
    cp.save(HERE / "work" / f"{tag}-{name}-calm-peak.png")
    x0, y0, x1, y1 = prep.CROPS[name]
    ts = [sh["t0"] + k * (sh["win"][1] - 0.25 - sh["t0"]) / 7 for k in range(8)]
    th = [Image.fromarray(M.plate_at(t - sh["t0"])[y0:y1, x0:x1].astype(np.uint8)).resize((324, 576), Image.LANCZOS)
          for t in ts]
    strip = Image.new("RGB", (324 * len(th), 576))
    for j, t_ in enumerate(th):
        ImageDraw.Draw(t_).text((6, 4), f"{ts[j]:.2f}s", fill=(255, 80, 80)); strip.paste(t_, (j * 324, 0))
    strip.save(HERE / "work" / f"{tag}-{name}-strip.png")
    cx0, cy0, cx1, cy1 = sh["close"]
    tm = (sh["clean"][0] + sh["clean"][1]) / 2
    row = [Image.fromarray(M.plate_at(tm - sh["t0"] + k / 12)[y0:y1, x0:x1][cy0:cy1, cx0:cx1].astype(np.uint8))
           for k in range(6)]
    cl = Image.new("RGB", ((cx1 - cx0) * 6, cy1 - cy0))
    for j, t_ in enumerate(row):
        cl.paste(t_, (j * (cx1 - cx0), 0))
    cl.save(HERE / "work" / f"{tag}-{name}-close6.png")
    ch = (np.abs(M.plate_at(npk / fps - sh["t0"]) - M.plate) .max(2) > 24)
    v = M.plate * 0.35
    v[ch] = (255, 60, 60)
    Image.fromarray(v.astype(np.uint8)).save(HERE / "work" / f"{tag}-{name}-changed.png")
    # the full-size frames around the peak, for the eye: screen frames npk-1..npk+1
    Image.fromarray(keep[npk]).save(HERE / "work" / f"{tag}-{name}-peak-screen.png")


if __name__ == "__main__":
    main()
