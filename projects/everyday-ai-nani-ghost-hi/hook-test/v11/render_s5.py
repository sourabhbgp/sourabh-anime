"""Render scene S5 "The shadow" (1080x1920, 30 fps) on the APPROVED audio clock (media/voice/s5/mix_s5.py,
out/s5-audio-v1.wav), appended after out/s4-v2.mp4 (S5 starts at 46.00 there), then mux out/s5-v1.mp4 with
s4-v2's audio + the S5 audio exactly as approved. One camera (N5a..N5d register on each other within 0 to 1 px):
  N5a  the door shut, the corridor light strip under it, Beta lit by his phone in the foreground; the fan
  N5b  from the 3rd step: feet break the strip; through the handle the camera pushes slowly on the door
  N5c  on the creak: the gap, a dark shape; hold the suspense (a slow creep)
  N5d  at Mummy's line: her at the gap, lip flap (mouths-N5d, mouth region only)
  N5e  his breath out and "Haan, Mummy" (mouths-N5e)
  N5a  on the door shutting (shut, the strip lit); on the switch the strip goes dark (2 frames)
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s5.py [--frames 46.5,52.5]
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
P = H.parents[1]
sys.path.insert(0, str(H))
_spec = importlib.util.spec_from_file_location("mix_s5", P / "media/voice/s5/mix_s5.py")
M5 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M5)

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
T0 = 46.00  # S5's zero in s4-v2's clock
ST = [T0 + M5.T_STEPS + d for d in (0.18, 0.91, 1.62, 2.36)]
C = dict(start=T0, n5b=ST[2], handle=T0 + M5.T_HANDLE + 0.26, creak=T0 + M5.T_CREAK, mu=T0 + M5.T_MU,
         be=T0 + M5.T_BE, close=T0 + M5.T_CLOSE + 0.30, switch=T0 + M5.T_SWITCH + 0.14, end=T0 + M5.LEN)
N5D_CUT = C["mu"] - 0.10   # Mummy shown just before her first word
N5E_CUT = C["be"] - 0.05   # his breath
CLOSE_CUT = C["close"] - 0.15
BOX = {"N5d": tuple(json.loads((ART / "mouths/N5d/box.json").read_text())["box"]),
       "N5e": tuple(json.loads((ART / "mouths/N5e/box.json").read_text())["box"])}
MOUTHS = {n: [Image.open(ART / f"mouths-{n}-{i}.png").convert("RGBA") for i in range(4)] for n in BOX}


def norm(im):
    """to 2160 tall (the frame's 1920 at zoom 1), centre-cropped to 1440 wide when wider (panels_v113's rule)"""
    w, h = im.size
    nw = round(w * 2160 / h)
    im = im.resize((nw, 2160), Image.LANCZOS)
    if nw > 1440:
        l = (nw - 1440) // 2
        im = im.crop((l, 0, l + 1440, 2160))
    return im


def raw(n, state=None):
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    if state is not None:
        x, y, s = BOX[n]
        m = MOUTHS[n][state]
        if m.size != (s, s):
            m = m.resize((s, s), Image.LANCZOS)
        im.paste(m, (x, y), m)
    return norm(im)


def grade(im):
    return Image.fromarray(np.clip(np.asarray(im).astype(np.float32) * 1.05 + 2.0, 0, 255).round().astype(np.uint8))


PL = {n: grade(raw(n)) for n in ("N5a", "N5b", "N5c")}
for n in BOX:
    for i in range(4):
        PL[f"{n}m{i}"] = grade(raw(n, i))
# the light strip under the door (warm, bright) in N5a: on the switch it goes to the floor's own dark
_a = np.asarray(PL["N5a"]).astype(np.float32)
_L = _a.mean(2)
_warm = (_a[..., 0] - _a[..., 2])
yy, xx = np.mgrid[0:_a.shape[0], 0:_a.shape[1]]
_m = ((_warm > 25) & (_L > 45) & (yy > 1500) & (yy < 1800)).astype(np.float32)
_m = np.clip(gaussian_filter(_m, 6) * 2.0, 0, 1)[..., None]
_dark = gaussian_filter(_a, (25, 25, 0)) * 0.25 + np.array([6, 8, 12], np.float32)
PL["N5a_off"] = Image.fromarray((_a * (1 - _m) + np.minimum(_a, _dark) * _m).clip(0, 255).round().astype(np.uint8))

# ---------------------------------------------------------------- lip flap from the dry lines
SR = M5.SR


def states(x, start_closed=0.0):
    w = int(SR / FPS)
    n = int(np.ceil(len(x) / w)) + 1
    e = np.array([np.sqrt((x[i * w:(i + 1) * w + w // 2] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(n)])
    loud = np.percentile(e[e > 0], 95)
    r = e / max(loud, 1e-9)
    st = np.where(r < 0.12, 0, np.where(r < 0.32, 1, np.where(r < 0.62, 2, 3)))
    st[: int(round(start_closed * FPS))] = 0
    out = st.copy()
    i = 0
    while i < len(out):  # hold each state at least 2 frames
        j = i + 1
        while j < len(out) and st[j] == st[i]:
            j += 1
        if j - i == 1 and i + 1 < len(out):
            out[i + 1] = out[i]
            i += 2
        else:
            i = j
    i = 0
    while i < len(out):  # a long open hold steps to the neighbouring open state every 6 frames
        j = i + 1
        while j < len(out) and out[j] == out[i]:
            j += 1
        if out[i] > 0 and j - i > 6:
            alt = {3: 2, 2: 3, 1: 2}[int(out[i])]
            for k in range(i + 3, j - 2, 6):
                out[k:k + 2] = alt
        i = j
    return out


MU = M5.dec(*M5.MU)
BE = M5.dec(*M5.BE)
LIP = {"N5d": (C["mu"], np.minimum(states(MU), 2)),          # tired and low: no wide mouth
       "N5e": (C["be"], np.minimum(states(BE, start_closed=0.55), 2))}  # the breath out with the mouth closed


def mouth_at(n, t):
    t0, st = LIP[n]
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(st[i]) if 0 <= i < len(st) else 0


# ---------------------------------------------------------------- one camera
def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def view(im, z, cx, cy):
    sc = (H_ / im.size[1]) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    a = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (a, 0, cx - hw, 0, a, cy - hh), resample=Image.BICUBIC)).astype(np.float32)


DOOR = (720.0, 1000.0)


def cam(t):
    """one path for the door shots: a slow drift, a slow push on the door from the handle, a creep through the gap"""
    if t < C["handle"]:
        u = (t - C["start"]) / (C["handle"] - C["start"])
        return 1.0 + 0.02 * u, 720.0, 1080.0
    if t < N5D_CUT:
        u = ease((t - C["handle"]) / (N5D_CUT - C["handle"]))
        return 1.02 + 0.12 * u, 720 + (DOOR[0] - 720) * u, 1080 + (DOOR[1] - 1080) * u
    if t < CLOSE_CUT:  # N5d (and back after N5e): held, a breath of a push
        u = (t - N5D_CUT) / (CLOSE_CUT - N5D_CUT)
        return 1.14 + 0.02 * u, DOOR[0], DOOR[1]
    u = ease((t - CLOSE_CUT) / (C["end"] - CLOSE_CUT))  # back to N5a's framing, the door shut
    return 1.02 - 0.01 * u, 720.0, 1080.0


def frame_at(t):
    if N5E_CUT <= t < CLOSE_CUT:  # his face: a slow push
        u = (t - N5E_CUT) / (CLOSE_CUT - N5E_CUT)
        return view(PL[f"N5em{mouth_at('N5e', t)}"], 1.0 + 0.03 * ease(u), 720, 1080)
    z, cx, cy = cam(t)
    if t < C["n5b"]:
        n = "N5a"
    elif t < C["creak"]:
        n = "N5b"
    elif t < N5D_CUT:
        n = "N5c"
    elif t < N5E_CUT:
        n = f"N5dm{mouth_at('N5d', t)}"
    elif t < C["switch"]:
        n = "N5a"
    else:
        k = min(1.0, (t - C["switch"]) / (2 / FPS))
        a = view(PL["N5a"], z, cx, cy)
        return a + (view(PL["N5a_off"], z, cx, cy) - a) * k
    return view(PL[n], z, cx, cy)


def finish(f, fi):
    rng = np.random.default_rng(5500_000 + fi)
    return np.clip(f + rng.normal(0, 3.4, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    f0, f1 = round(C["start"] * FPS), round(C["end"] * FPS)
    if args.frames:
        d = OUT / "frames" / "s5"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            fi = round(float(ts) * FPS)
            Image.fromarray(finish(frame_at(fi / FPS), fi)).save(d / f"f{fi:04d}.png")
        return
    dst = OUT / "s5-v1-picture.mp4"
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        ff.stdin.write(finish(frame_at(fi / FPS), fi).tobytes())
    ff.stdin.close()
    ff.wait()
    with open(OUT / "s5-v1-mouths.txt", "w") as fh:
        for fi in range(f0, f1):
            t = fi / FPS
            n = "N5d" if N5D_CUT <= t < N5E_CUT else ("N5e" if N5E_CUT <= t < CLOSE_CUT else None)
            if n:
                fh.write(f"{fi} {t:.3f} {n} {mouth_at(n, t)}\n")
    print("wrote", dst, {k: round(v, 2) for k, v in C.items()})


if __name__ == "__main__":
    main()
