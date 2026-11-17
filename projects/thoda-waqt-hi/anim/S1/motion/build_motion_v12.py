"""Thoda Waqt S1 motion v12 = v11 with every remaining Scene 1 QA item fixed (worker qa1, 2026-11-17;
anim/JOIN/QA-S1-S5.md, QA-FIX-BRIEF-ALL.md). v11's B1-B3 hard steps are kept. Film time = Scene 1 time.

Timing (hard steps at a frame boundary; first new frame at 24 fps given, 30 fps takes the covering time):
  S1  shot 2 > 3 (soft 0.3 s at 3.80): a hard cut, shot 3 from f93 (3.875, 'Bhool jao' 3.872).
  S2  shot 7 brow change 04ea > 04en (8 fr from 14.50): a hard swap at f352 (14.667, the fade's centre).
  S5  shot 10 hand closing 05pb > 05pc (8 fr from 20.97): a hard swap at f512 (21.333, on 'her gone' 21.32).
  S7  shot 11 > 12 (registered 6 fr at 23.56): a hard cut, shot 12 from f566 (23.583).
Picture:
  S3  shot 8 (S1-05ta): the plate has 174 px of road outpainted on its right (qafix12/plates/S1-05ta.png, Codex),
      and the camera sits 20% of the plate width further right (the same push), so the umbrella ends at x ~940.
  S4  shot 9: his bare legs and flip-flops stay in S1-05jb and the two settle drawings (Codex edit of jb with ja as
      the reference, only the legs pasted back): her boot steps in beside his feet; nothing blends into her skirt.
  S6  shot 11: S1-06a now holds the fist from shot 10 (S1-06af), the fist loosens as his eyes drop (S1-06ah, 3
      frames from f544, 22.667), then S1-06b as in v11 (f547). The open hand never pops: the release is seen.
  B7  shot 13: S1-07t's hands are flat on the thighs as in S1-08ga (Codex edit of the hands only).
  S8  shot 14: the tear on his hand is clear water (a lens of the skin under it, a dark rim, a white highlight, a
      light caustic), on S1-08ga/gb/gh and the falling drop; was an opaque amber bead.
  N1  shot 14: one half-curled grip drawing S1-08gh between the flat hands and the fists: 30.667 to 30.75 (2 fr at
      24 fps), then S1-08gb at 30.75 as before.
Not here: N2 (Scene 2's pull-out on the match cut: Scene 2's side, worker qa23; this side already pushes in to the
cut); A2 and A5 are the audio (audio/S1/mix_s1_v12.py -> S1-FINAL-space-cut3642-v12.wav, muxed here).

Output: spliced (anim/JOIN/qafix_tools.splice): only the frames whose picture can change are rendered (in parallel,
to PNGs), their GOPs re-encoded; every other GOP is v11's bytes; then the v12 audio is muxed.
  python build_motion_v12.py [--fps 30] [--jobs 4]   -> ../S1-motion-v12.mp4 (or ../S1-motion-v12-30fps.mp4)
  python build_motion_v12.py --still T                -> work/v12/still_T.png
"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_motion_v11 as V11           # noqa: E402

B, vA = V11.B, V11.vA
CF = sys.modules["build_cryface"]
S = sys.modules["shots"]
S2 = sys.modules["shots_v2"]
RFPS = B.RFPS
FR24 = 1 / 24
at = V11.at
PL = HERE.parent / "qafix12" / "plates"
AUDIO12 = HERE.parents[2] / "audio/S1/S1-FINAL-space-cut3642-v12.wav"

# ---------------------------------------------------------------- hard cuts and swaps (S1, S2, S5, S7)
V11.HARD_JOINS[3.8] = at(93)
V11.HARD_JOINS[23.56] = at(566)
V11.HARD_SWAPS[7] = {0: at(352)}
V11.HARD_SWAPS[10] = {0: at(512)}

# ---------------------------------------------------------------- the new and changed plates
for name in ("S1-07t", "S1-05jb", "S1-05jc2", "S1-05jd2", "S1-05ta", "S1-06af", "S1-06ah", "S1-08gh"):
    vA.PLATE_PATHS[name] = PL / f"{name}.png"
vA._cache.clear()
B._cfg.clear()
B._anim.clear()

# S6: shot 11 = fist, loosening (3 fr), then S1-06b (v11's hard swap at f547)
for n in ("S1-06af", "S1-06ah"):
    S.V1[n] = dict(S.V1["S1-06a"])
    if "S1-06a" in S2.HIS_HAIR:              # v3 cleared the hair layers; kept in step if one comes back
        S2.HIS_HAIR[n] = S2.HIS_HAIR["S1-06a"]
    S2.FEATURES[n] = S2.FEATURES["S1-06a"]
SH11 = vA.SHOTS[10]
SH11.update(ids=["S1-06af", "S1-06ah", "S1-06b"], plates=["S1-06af", "S1-06ah", "S1-06b"],
            fades=[(0, 1, at(544), 0.01), (1, 2, at(547), 0.01)])
V11.HARD_SWAPS[11] = {0: at(544), 1: at(547)}

# S4: his legs kept in jb and the settle drawings: no ground rings drawn over them
LEGS_OUT = [S.rect(250, 0, 345, 335), S.rect(380, 0, 545, 330)]
for n in ("S1-05jb", "S1-05jc2", "S1-05jd2"):
    S.V1[n] = dict(S.V1[n], ground_out=LEGS_OUT)

# N1: the half-curled grip between ga and gb
S.V1["S1-08gh"] = S.V1["S1-08ga"]
SH14 = vA.SHOTS[13]
GH_IN = 30.66                                     # first gh frame 30.667 (24) / 30.667 (30); gb from 30.75 as v11
SH14.update(ids=["S1-08ga", "S1-08gb", "S1-08gh"], plates=["S1-08ga", "S1-08gb", "S1-08gh"],
            fades=[(0, 2, GH_IN, 0.01), (2, 1, CF.GRIP[0], 0.01)])

# S3: shot 8 on the outpainted plate (1115 px wide; its pixel x stays the original's: offset 0), camera 20% right
SHIFT8 = 20.0
SH8 = vA.SHOTS[7]
SH8["cam"] = tuple([b[0] + SHIFT8, b[1], b[2], b[3]] for b in SH8["cam"])
_plate = vA.plate


def plate(name):
    r = _plate(name)
    if name == "S1-05ta" and r[1] != 0:
        r = (r[0], 0.0, r[2], r[3], r[4])
        vA._cache[name] = r
    return r


vA.plate = plate

# ---------------------------------------------------------------- S8: the tear on his hand as clear water
CF.HAND_BEAD["S1-08gh"] = (195.0, 995.0)
BEAD_R = 12.0


def clear_bead(img, cx, cy, r=BEAD_R):
    """A clear water drop painted on img (float RGB) at (cx, cy): the skin under it seen through a lens (magnified,
    darker at the top, lighter at the bottom), a thin dark rim, a light caustic crescent, a white highlight and a
    soft contact shadow."""
    out = img.copy()
    R = int(r + 8)
    x0, y0 = int(cx) - R, int(cy) - R
    reg = img[y0:y0 + 2 * R, x0:x0 + 2 * R]
    yy, xx = np.mgrid[y0:y0 + 2 * R, x0:x0 + 2 * R].astype(np.float32)
    d = np.hypot(xx - cx, yy - cy)
    inside = np.clip(r - d + 0.5, 0, 1)
    sx, sy = cx + (xx - cx) * 0.62 - x0, cy + (yy - cy) * 0.62 - y0 + 1.5
    lens = np.stack([nd.map_coordinates(reg[..., c], [sy, sx], order=1, mode="nearest") for c in range(3)], -1)
    v = np.clip(((xx - cx) * 0.45 + (yy - cy) * 0.9) / r, -1, 1)
    body = lens * (0.86 + 0.20 * v)[..., None]
    ring = np.clip(1 - np.abs(d - (r - 0.9)) / 1.3, 0, 1) * (0.55 + 0.45 * np.clip(-v, 0, 1))
    body = body * (1 - 0.55 * ring)[..., None]
    caus = np.clip(1 - np.abs(d - r * 0.62) / 2.2, 0, 1) * np.clip(v - 0.25, 0, 1) * 1.6
    body = body + (np.array([255.0, 246.0, 225.0]) - body) * (0.40 * np.clip(caus, 0, 1))[..., None]
    spec = np.clip((2.8 - np.hypot(xx - (cx - 0.38 * r), yy - (cy - 0.45 * r))) / 1.1, 0, 1)
    spec2 = np.clip((1.4 - np.hypot(xx - (cx + 0.30 * r), yy - (cy + 0.40 * r))) / 0.9, 0, 1) * 0.55
    body = body + (255.0 - body) * np.maximum(spec, spec2)[..., None]
    sh = np.clip((r + 1.5 - np.hypot(xx - (cx + 1.5), yy - (cy + 2.5))) / 2.5, 0, 1) * (1 - inside)
    base = reg * (1 - 0.18 * sh)[..., None]
    out[y0:y0 + 2 * R, x0:x0 + 2 * R] = base * (1 - inside[..., None]) + body * inside[..., None]
    return out


def bead_plate(name, arr):
    """The plate with its drawn amber bead wiped (cryface's own wipe) and a clear drop painted there."""
    a = np.asarray(arr, np.float32)
    if name != "S1-08gh":
        a = CF.clean_hand(name, a)
        CF._clean.pop(name, None)            # cryface wipes again from the clear-bead plate when it needs to
    cx, cy = CF.HAND_BEAD[name]
    return clear_bead(a, cx, cy)


_plate2 = vA.plate


def plate_beads(name):
    r = _plate2(name)
    if name in ("S1-08ga", "S1-08gb", "S1-08gh") and not getattr(r[0], "_clear", False):
        im = Image.fromarray(np.clip(bead_plate(name, r[0]) + 0.5, 0, 255).astype(np.uint8))
        im._clear = True
        r = (im,) + tuple(r[1:])
        vA._cache[name] = r
    return r


vA.plate = plate_beads


def paint_hand(plate, name, t):
    """cryface.paint_hand with the falling drop as clear water (the splash frames squash the plate's own drop,
    which is now clear)."""
    LAND, FR = CF.LAND, CF.FR
    if t >= LAND + 2 * FR:
        return plate
    out = CF.clean_hand(name, plate).copy()
    cx, cy = CF.HAND_BEAD[name]
    if t >= LAND:
        sx, sy = (1.55, 0.55) if t < LAND + FR else (1.2, 0.8)
        x0, y0, rgb, al = CF._bead_patch(plate, name, sx, sy)
        reg = out[y0:y0 + rgb.shape[0], x0:x0 + rgb.shape[1]]
        out[y0:y0 + rgb.shape[0], x0:x0 + rgb.shape[1]] = reg * (1 - al) + rgb * al
        return out
    if t >= CF.FALL_FROM:
        u = (t - CF.FALL_FROM) / (LAND - CF.FALL_FROM)
        y_top = -60.0
        y = y_top + (cy - y_top) * u ** 1.25
        v = (cy - y_top) * 1.25 * u ** 0.25 / ((LAND - CF.FALL_FROM) * 24)
        L = max(10.0, 0.16 * v)
        hr = 6.5
        H, W = out.shape[:2]
        x0, x1 = int(cx - 12), int(cx + 13)
        y0, y1 = int(max(0, y - L - hr - 4)), int(min(H, y + hr + 4))
        if y1 > y0:
            yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
            head = np.clip((hr - np.hypot(xx - cx, (yy - y) * 0.85)) / 1.2, 0, 1)
            k = np.clip((y - yy) / L, 0, 1)
            tail = np.clip((hr * (1 - 0.7 * k) - np.abs(xx - cx)) / 1.2, 0, 1) * (yy <= y) * (yy >= y - L) * (1 - k)
            body = np.maximum(head, 0.75 * tail)
            spec = np.clip((2.2 - np.hypot(xx - (cx - 2.2), yy - (y - 2.2))) / 1.4, 0, 1)
            rim = np.clip(1.0 - np.abs(np.hypot(xx - cx, (yy - y) * 0.85) - hr + 0.6) / 1.0, 0, 1)
            reg = out[y0:y1, x0:x1]
            reg = reg + (np.array([235.0, 240.0, 248.0]) - reg) * (0.22 * body)[..., None]   # clear, a little light
            reg = reg * (1 - 0.40 * rim[..., None])
            reg = reg + (np.array([255.0, 252.0, 245.0]) - reg) * spec[..., None]
            out[y0:y1, x0:x1] = reg
    return out


CF.paint_hand = paint_hand

VER = "v12"
B.VER = VER
B.CHECK_DIR = CHECK_DIR = HERE / "work" / VER
frame = B.frame
OLD = HERE.parent / ("S1-motion-v11.mp4" if RFPS == 24 else f"S1-motion-v11-{RFPS}fps.mp4")
OUT = HERE.parent / ("S1-motion-v12.mp4" if RFPS == 24 else f"S1-motion-v12-{RFPS}fps.mp4")
X = vA.xd
# every span whose picture can change (scene times), one frame of margin each side
WINDOWS = [
    (3.80 - 0.15, 3.80 + 0.15),                     # S1
    (14.50, 14.50 + 8 * FR24),                      # S2
    (17.10 - 0.225, 18.51 + 0.15),                  # S3: all of shot 8 with both joins
    (19.16, 20.15 + 0.15),                          # S4: jb, jc2, jd2 to the end of shot 9's join out
    (20.96, 21.30 + FR24),                          # S5
    (21.95 - 0.15, 22.80),                          # S6: shot 11 from its join in to the 06b swap
    (23.56 - 0.125, 23.56 + 0.125),                 # S7
    (24.40, 29.5),                                  # B7: shot 13, its cut in and its 1 s dissolve out
    (28.5, 32.63 + 0.13 + FR24),                    # S8, N1: shot 14 with its joins
]


def changed_frames():
    out = []
    for a, b in WINDOWS:
        out += range(int(a * RFPS) - 1, int(b * RFPS) + 2)
    return sorted(set(out))


class Frames(dict):
    """{frame: png path} that hands the splice the picture when it asks for it (memory stays low)."""

    def __getitem__(self, k):
        return np.asarray(Image.open(dict.__getitem__(self, k)).convert("RGB"))


def render_job(job):
    ns, d = job
    for n in ns:
        p = Path(d) / f"f{n:05d}.png"
        if not p.exists():
            Image.fromarray(frame(n / RFPS)).save(p, compress_level=1)
    return len(ns)


def main():
    from multiprocessing import get_context
    sys.path.insert(0, str(HERE.parents[1] / "JOIN"))
    import qafix_tools as Q
    ns = changed_frames()
    d = CHECK_DIR / f"frames-{RFPS}"
    d.mkdir(parents=True, exist_ok=True)
    jobs = int(B.arg("--jobs", 4))
    work = [(ns[k::jobs], str(d)) for k in range(jobs)]
    print(f"rendering {len(ns)} frames with {jobs} jobs -> {d}", flush=True)
    with get_context("spawn").Pool(jobs) as pool:
        pool.map(render_job, work)
    new = Frames({n: d / f"f{n:05d}.png" for n in ns})
    tmp = OUT.with_name(OUT.stem + "-noaudio12.mp4")
    info = Q.splice(OLD, new, tmp)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-i", str(AUDIO12), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(OUT)],
                   check=True)
    tmp.unlink()
    (CHECK_DIR / f"splice-{RFPS}.json").write_text(json.dumps(info, indent=1, default=str))
    print("wrote", OUT)


if __name__ == "__main__":
    if "--still" in sys.argv:
        t = float(B.arg("--still", 0))
        CHECK_DIR.mkdir(parents=True, exist_ok=True)
        Image.fromarray(frame(t)).save(CHECK_DIR / f"still_{t:.3f}.png")
        print(CHECK_DIR / f"still_{t:.3f}.png")
    else:
        main()
