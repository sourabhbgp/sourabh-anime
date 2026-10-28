"""Render the hook v11 picture (1080x1920, 30 fps) from media/art/hook11 on the cues_v11.py clock.
Rules: every drawing change is a hard cut; camera moves are slow eased pushes on one drawing (a whole-frame scale and
shift only, no part warps); lightning = the drawn panel brightened cold blue-white in pulses, the dark frames are the
same panel graded down to a low cold exposure (matte.dark_of's floor and tint). Nani never appears.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_v11.py            # the MP4
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_v11.py --frames 0,1.6  # stills
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).parent))
import cues_v11 as cues  # noqa: E402

C, FPS = cues.C, cues.FPS
P = cues.P
ART = P / "media/art/hook11"
OUT = P / "out"
W, H = 1080, 1920
PH_H = 2160  # every panel cropped to its top 2160 rows (they are 2156 to 2179 tall; N3 padded)
S0 = H / PH_H  # panel px -> frame px at zoom 1
REG = json.loads((Path(__file__).parent / "register.json").read_text())

DARK_FLOOR = np.array([9.0, 11.0, 16.0], np.float32)  # matte.py: the cool near-black the dark frames sit on
DARK_TINT = np.array([0.88, 1.0, 1.18], np.float32)
COLD = np.array([0.85, 1.0, 1.2], np.float32)  # the flash peak: a cold blue brightening of the drawn light


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def ease_out(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 2


def ease_in(x):
    x = min(max(x, 0.0), 1.0)
    return x * x


def ease_io(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# v11.1 (QA #7): the S1/S2 phone sits only 100 px from the drawing's right edge, so no crop can clear Instagram's
# right-side icons. The two drawings get PAD px of extension on the right: their last 24 columns (headboard, pillow
# edge, blanket) stretched and softened; it lands under the icon column, the rest of the drawing is untouched.
PAD = {"S1": 100, "S2": 100}


def load(name):
    a = np.asarray(Image.open(ART / f"{name}-hd.png").convert("RGB")).astype(np.float32)
    if a.shape[0] < PH_H:
        a = np.concatenate([a, np.repeat(a[-1:], PH_H - a.shape[0], 0)], 0)
    a = a[:PH_H].copy()
    # v11.1: every drawing has a 7 px light/dark border line left from the grid crop (v11.0 showed it at the frame's
    # top and right edges); the outer 8 px take the 9th px row/column instead
    E = 8
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    pad = PAD.get(name, 0)
    if pad:  # the drawing's last 24 columns stretched across 24 + pad (texture and level carry on), then softened
        strip = Image.fromarray(a[:, -32:-8].round().astype(np.uint8)).resize((32 + pad, a.shape[0]), Image.BICUBIC)
        strip = np.asarray(strip.filter(ImageFilter.GaussianBlur(2))).astype(np.float32)
        a = np.concatenate([a[:, :-32], strip], 1)
    return a


def dark_of(lit, target):
    """the panel at a low cold exposure on the cool floor, mean luma = target (matte.dark_of, solved for k)"""
    base = lum(DARK_FLOOR[None, None])[0, 0]
    k = (target - base) / max(lum(lit * DARK_TINT).mean(), 1e-3)
    return np.clip(DARK_FLOOR + lit * k * DARK_TINT, 0, 255)


def phone_lit(lit, target):
    """S2: the night grade, but the lit screen keeps its drawn white and throws a soft cold glow"""
    d = dark_of(lit, target)
    L = lum(lit)
    m = np.clip((L - 150.0) / 70.0, 0, 1)[..., None]
    out = d * (1 - m) + lit * m
    g = Image.fromarray((m[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(70))
    glow = np.asarray(g).astype(np.float32)[..., None] / 255.0
    # v11.1 (QA #11): a wider, softer cold spill so his cheek and ear catch the screen too
    g2 = Image.fromarray((m[..., 0] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(170))
    spill = np.clip(np.asarray(g2).astype(np.float32)[..., None] / 255.0 * 3.0, 0, 1)
    return np.clip(out + glow * np.array([70.0, 80.0, 95.0], np.float32) + spill * np.array([22.0, 28.0, 38.0], np.float32), 0, 255)


def day(lit):
    """v11.1 (QA #10): the morning lifted bright and warm (walls about +10 luma), the sun patch still the brightest"""
    out = 255.0 * (lit / 255.0) ** 0.86 * np.array([1.03, 1.0, 0.95], np.float32)
    return np.clip(out, 0, 255)


# ------------------------------------------------------------------ plates (graded once)
LIT = {n: load(n) for n in ("N1", "N1b", "N2", "N3", "N4", "N4c", "S1", "S2", "M1", "M2", "M3")}
DOOR_LUMA = 28.0  # v11.1 (QA #1): frame 0 a little less of a black rectangle   # the door swing must read in the dark (QA v9.2/v10: a near-black opening reads as a still)
N4_LUMA = 24.0
N4C_LUMA = 24.0  # N4c (a step closer, curtain hanging) graded to N4 dark
S1_LUMA = 30.0
PLATE = {
    "N1": dark_of(LIT["N1"], DOOR_LUMA), "N1b": dark_of(LIT["N1b"], DOOR_LUMA), "N2": dark_of(LIT["N2"], DOOR_LUMA),
    "N3": dark_of(LIT["N3"], DOOR_LUMA), "N4": dark_of(LIT["N4"], N4_LUMA),
    "N4c": dark_of(LIT["N4c"], N4C_LUMA),
    "S1": dark_of(LIT["S1"], S1_LUMA), "S2": phone_lit(LIT["S2"], S1_LUMA),
    "M1": day(LIT["M1"]), "M2": day(LIT["M2"]), "M3": day(LIT["M3"]),
}
PLATE_IM = {k: Image.fromarray(v.round().astype(np.uint8)) for k, v in PLATE.items()}
LIT_IM = {k: Image.fromarray(LIT[k].round().astype(np.uint8)) for k in ("N3", "N4")}

# ------------------------------------------------------------------ cameras (reference panel px)
# N cameras: door states registered onto N2. cx 780 keeps the open leaf left of the right-hand icon column (x 940).
# S1/S2: cx at the panel's right limit so the phone sits as far left as the panel allows.
HALF_W = W / S0 / 2  # half the crop width in panel px at zoom 1 (607.5)
PHONE_R = 1339.0  # S1/S2: the phone's right edge (panel px)


def cam(t):
    """(zoom, cx, cy) of the current shot at time t; zoom only ever >= 1"""
    if t < C["curtain"]:  # the door: one push across N1 -> N1b -> N2, already moving at frame 0 (ease-out)
        u = t / C["curtain"]
        return 1.0 + 0.075 * ease_out(u), 780 + 30 * ease_out(u), 1040.0
    if t < C["n2b"]:  # N4 dark, the flash on N4: a slow drift in
        u = (t - C["curtain"]) / (C["n2b"] - C["curtain"])
        return 1.0 + 0.03 * u, 720.0, 1080.0
    if t < C["n2c"]:  # the open door again (N2, then the N3 flash), a slow push on
        u = (t - C["n2b"]) / (C["n2c"] - C["n2b"])
        return 1.08 + 0.02 * u, 800.0, 1040.0
    if t < C["creep"]:  # N4 dark held still; the creep starts from rest at 4.6
        return 1.03, 720.0, 1080.0
    # v11.1 (QA #5): the creep is anchored right of the door leaf (the crop's left edge stays past panel x 110, so the
    # leaf and handle never grow into frame), and at 5.8 it cuts a step closer to N4c and creeps on there
    if t < C["step"]:  # N4: accelerating from rest
        u = ease_in((t - C["creep"]) / (C["step"] - C["creep"]))
        return 1.03 + 0.19 * u, 720 + (610 - 720) * u, 1080 + (1110 - 1080) * u
    if t < C["close"]:  # N4c: creeping on at about the speed N4 ended with
        u = (t - C["step"]) / (C["close"] - C["step"])
        return 1.0 + 0.16 * u, 720 + (640 - 720) * u, 1080 + (1150 - 1080) * u
    if t < C["cut"]:  # S1 -> S2: very slow creep about the phone, whose right edge holds at frame x 912 (QA #7)
        u = (t - C["close"]) / (C["cut"] - C["close"])
        z = 1.0 + 0.035 * u
        return z, PHONE_R - (912.0 - W / 2) / (S0 * z), 1100.0
    u = (t - C["cut"]) / (C["end"] - C["cut"])  # M1 -> M2 -> M3: one tiny breathing push across the cuts
    return 1.0 + 0.035 * ease_io(u), 690.0, 1000.0


def view(name, im, z, cx, cy):
    """render panel `name` (PIL image) at zoom z, frame centre on reference point (cx, cy), with registration"""
    s, tx, ty = REG.get(name, [1.0, 0.0, 0.0])
    sc = S0 * z
    hw, hh = W / sc / 2, H / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)  # never off the drawing (S1/S2 include their right extension)
    cy = min(max(cy, hh), PH_H - hh)
    # frame (X, Y) -> ref q = (cx, cy) + ((X, Y) - (540, 960)) / sc -> panel p = (q - c_ref - t) / s + c_p
    cpx, cpy = 720.0, PH_H / 2  # every drawing is 1440 wide; a right extension does not move its centre
    crx, cry = 720.0, PH_H / 2
    a = 1 / (sc * s)
    bx = ((cx - W / 2 / sc) - crx - tx) / s + cpx
    by = ((cy - H / 2 / sc) - cry - ty) / s + cpy
    return np.asarray(im.transform((W, H), Image.AFFINE, (a, 0, bx, 0, a, by), resample=Image.BICUBIC)).astype(np.float32)


def flash_level(t):
    for cue, pat in (("flash1", cues.FLASH1), ("flash2", cues.FLASH2)):
        n = round((t - C[cue]) * FPS)
        if 0 <= n < len(pat):
            return pat[n]
    return 0.0


def frame_at(t):
    cue, name, mode = cues.segment_at(t)
    z, cx, cy = cam(t)
    f = view(name, PLATE_IM[name], z, cx, cy)
    if mode.startswith("flash"):
        lvl = flash_level(t)
        if lvl > 0:
            lit = view(name, LIT_IM[name], z, cx, cy)
            if lvl > 1.0:
                lit = np.clip(lit * (1.0 + (lvl - 1.0) * COLD), 0, 255)
            f = f + (lit - f) * min(lvl, 1.0)
    return f


def finish(f, fi):
    rng = np.random.default_rng(1100_000 + fi)
    t = fi / FPS
    sd = 2.2 if t >= C["cut"] else 3.2
    grain = rng.normal(0, sd, (H, W)).astype(np.float32)[..., None]
    return np.clip(f + grain, 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", help="comma-separated frame indices (or times with a dot): PNG stills only")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    if args.frames:
        d = OUT / "frames" / "v11"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS) if "." in ts else int(ts)
            Image.fromarray(finish(frame_at(fi / FPS), fi)).save(d / f"f{fi:04d}.png")
        return
    n = round(C["end"] * FPS)
    dst = OUT / f"hook-test-{cues.VERSION}-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(n):
        ff.stdin.write(finish(frame_at(fi / FPS), fi).tobytes())
        if fi % 60 == 0:
            print(f"frame {fi}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    print("wrote", dst)


if __name__ == "__main__":
    main()
