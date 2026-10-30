"""Render S9 "Unpacking" + S10 "Morning: the bag" (1080x1920, 30 fps) on the approved audio clock
(media/voice/s910/mix_s910.py; S9 starts at 113.54 global = frame 3406 of the joined reel).
S9 (dark; graded later with grade_night.py like S5 to S8):
  F9   0.00  him pressed to the shut door, terrified (a slow creep)
  M9   0.70  flash 1: cut to her on his bed, the bag on her lap; zip pull 1 (M9a's bag/hands region from 1.90)
  F9   2.30  him; pull 2 heard over his face; a slow push onto his face; "Nani...?" with mouths-F9
  M9a  4.60  flash 2: back on her (zip open); M9b's head (lifted, one milky eye) on the laugh (5.45); flash 3 on it
  F9   7.60  him, wide; F9b on the fall (8.55, a 2-frame jolt); black 9.60 to 10.35
S10 (morning, day grade):
  YA -> YC (the waking breath) -> Y1 (eyes open, confused) under Mummy; his reply on Y1 with mouths transplanted
  from mouths-Y8 (scaled, turned, colour-matched); S10b (empty room, the door leaf cropped out: the steps and the
  door off screen left) from his first step; S10c (the bag under the bed) on the drone, a slow low push; black at end.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s910.py [--frames 1.0,4.0]
Writes out/s9-v1-picture.mp4 (S9, ungraded) and out/s10-v1-picture.mp4 (S10).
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
sys.path.insert(0, str(P / "media/voice/s5"))
_spec = importlib.util.spec_from_file_location("mix_s910", P / "media/voice/s910/mix_s910.py")
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
F0 = 3406                      # the joined reel's frame where S9 starts
G0 = 113.54
N9 = 311                       # S9 frames (local t < 10.35)
NALL = round((G0 + M.LEN) * FPS) - F0  # 676
S10 = M.S9_END


def lt(i):
    """local S9/S10 time of picture frame i (frame F0 + i)"""
    return (F0 + i) / FPS - G0


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def rgb(n):
    a = np.asarray(Image.open(ART / f"{n}-hd.png").convert("RGB")).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


def box_mask(shape, x0, y0, x1, y1, f):
    m = np.zeros(shape[:2], np.float32)
    m[y0:y1, x0:x1] = 1
    return gaussian_filter(m, f)[..., None]


def view(a, z, cx, cy, dx=0.0, dy=0.0):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (H_ / im.size[1]) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw - dx * k, 0, k, cy - hh - dy * k),
                                   resample=Image.BICUBIC)).astype(np.float32)


def at(a, z, p, f):
    """camera centre that puts plate point p at frame point f at zoom z"""
    s = (H_ / a.shape[0]) * z
    return p[0] - (f[0] - W / 2) / s, p[1] - (f[1] - H_ / 2) / s


# ---------------------------------------------------------------- lip flap
def states(x, cap=2):
    w = int(M.SR / FPS)
    n = int(np.ceil(len(x) / w)) + 1
    e = np.array([np.sqrt((x[i * w:(i + 1) * w + w // 2] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(n)])
    r = e / max(np.percentile(e[e > 0], 95), 1e-9)
    st = np.where(r < 0.12, 0, np.where(r < 0.32, 1, np.where(r < 0.62, 2, 3)))
    out = st.copy()
    i = 0
    while i < len(out):  # every state held at least 2 frames
        j = i + 1
        while j < len(out) and st[j] == st[i]:
            j += 1
        if j - i == 1 and i + 1 < len(out):
            out[i + 1] = out[i]
            i += 2
        else:
            i = j
    out = np.minimum(out, cap)
    out[-1] = 0
    return out


def m_closes(x, st, a, b):
    """the lips close for the m of "Mummy": the quietest interior frame (with its neighbour) inside [a, b) s"""
    w = int(M.SR / FPS)
    e = np.array([np.sqrt((x[i * w:(i + 1) * w] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(len(st))])
    i0, i1 = int(a * FPS), min(int(b * FPS), len(st) - 1)
    k = i0 + int(np.argmin(e[i0:i1]))
    st = st.copy()
    st[k:k + 2] = 0
    return st


_NX = M.dec(*M.NANI)
LIP_NANI = (M.T_NANI, states(_NX, cap=2))
_BX = M.dec(*M.BETA)
_bst = states(_BX, cap=2)
_bst = m_closes(_BX, _bst, 1.15, 1.75)  # "Mum-my" sits at the end of "Haan, aata hoon Mummy"
LIP_BETA = (S10 + M.T_BETA, _bst)


def mouth(lip, t):
    t0, st = lip
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(st[i]) if 0 <= i < len(st) else 0


# ---------------------------------------------------------------- S9 plates
B8REF = np.array([4.3, 12.6, 16.7], np.float32)  # B8b's channel means: the S5 to S8 night
M9RAW = rgb("M9")
GAIN = B8REF / M9RAW.reshape(-1, 3).mean(0) * 1.15  # M9 is twice as bright and bluer: bring it to S8's teal dark


def night9(a):
    return np.clip((a * GAIN) * 1.08 + 2.0, 0, 255)


def lift(a, boxes):
    """she must read in the dark (as the peeks): inside her box what is brighter than its surround is lifted"""
    L = a.mean(2)
    bg = gaussian_filter(L, 30)
    gain = np.zeros_like(L)
    for x0, y0, x1, y1, kk in boxes:
        b = np.zeros_like(L)
        b[y0:y1, x0:x1] = 1
        gain = np.maximum(gain, gaussian_filter(b, 25) * kk)
    add = np.clip(L - bg - 1.5, 0, None) * gain
    return np.clip(a + add[..., None] * (a / np.maximum(L, 1.0)[..., None]), 0, 255)


HER = [(250, 740, 800, 1900, 1.2)]
HEAD = [(260, 720, 700, 1120, 2.4)]
M9A_REG = box_mask(M9RAW.shape, 300, 1040, 780, 1420, 22)   # the bag and hands (zip open)
M9B_REG = box_mask(M9RAW.shape, 250, 700, 720, 1085, 22)    # the head, lifted
_m9, _m9a, _m9b = M9RAW, rgb("M9a"), rgb("M9b")
RAW9 = {"M9": _m9, "M9a": _m9 * (1 - M9A_REG) + _m9a * M9A_REG}
RAW9["M9ab"] = RAW9["M9a"] * (1 - M9B_REG) + _m9b * M9B_REG  # zip open + the head lifted
# the flash light as a low-frequency ratio of M9-flash over M9, laid on every state (cold)
_fl = rgb("M9-flash")
RATIO = (gaussian_filter(_fl, (10, 10, 0)) + 2.0) / (gaussian_filter(_m9, (10, 10, 0)) + 2.0)
RATIO = np.clip(RATIO, 1.0, 8.0)
FACE_LIGHT = box_mask(_m9.shape, 270, 720, 680, 1180, 40)  # "cold light falls straight on her face"
DARK9 = {k: lift(night9(v), HER) for k, v in RAW9.items()}
LIT9 = {k: lift(np.clip(night9(v * RATIO) * 1.45 * (1 + 0.6 * FACE_LIGHT) * np.array([0.92, 1.0, 1.1], np.float32), 0, 255), HER + HEAD)
        for k, v in RAW9.items()}


def flash_env(t):
    """a lightning pulse: a hard first strike, a dip, a second flicker, a decay back to the room (never below it)"""
    if t < 0:
        return 0.0
    f = t * FPS
    pts = [(0, 1.0), (1, 0.9), (2, 0.35), (3, 0.2), (4, 0.7), (5, 0.55), (7, 0.3), (10, 0.15), (16, 0.04), (22, 0.0)]
    xs, ys = zip(*pts)
    return float(np.interp(f, xs, ys))


FLASHES = [t for t, _ in M.THUNDER]  # 0.70, 4.60, 6.90


def m9_frame(name, t):
    e = max(flash_env(t - t0) for t0 in FLASHES)
    return DARK9[name] if e <= 0 else DARK9[name] * (1 - e) + LIT9[name] * e


_mf = json.loads((ART / "mouths/F9/box.json").read_text())["box"]
MF = [Image.open(ART / f"mouths-F9-{i}.png").convert("RGBA") for i in range(4)]


def f9_with(i):
    im = Image.open(ART / "F9-hd.png").convert("RGB")
    x, y, s = _mf
    m = MF[i] if MF[i].size == (s, s) else MF[i].resize((s, s), Image.LANCZOS)
    im.paste(m, (x, y), m)
    a = np.asarray(im).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


g8 = lambda a: np.clip(a * 1.08 + 2.0, 0, 255)  # noqa: E731  (render_s8's grade: F9 is already at S8's level)
F9 = g8(rgb("F9"))
F9M = {i: g8(f9_with(i)) for i in range(4)}
F9B = g8(rgb("F9b"))
FACE_F9 = (955.0, 665.0)


def f9_cam(t, a):
    """shot C: the camera creeps, then pushes onto his face for the whisper"""
    u = ease((t - 3.25) / 0.6)
    z = 1.08 + 0.03 * ease((t - 2.30) / 1.0) + 0.75 * u
    cx0, cy0 = 900.0, 1028.0
    fx, fy = at(a, z, FACE_F9, (540, 820))
    return view(a, z, cx0 + (fx - cx0) * u, cy0 + (fy - cy0) * u)


# ---------------------------------------------------------------- S10 plates
def day_soft(a):
    return np.clip(255.0 * (a / 255.0) ** 0.94 * np.array([1.02, 1.0, 0.97], np.float32), 0, 255)


YA, YC, Y1 = (day_soft(rgb(n)) for n in ("YA", "YC", "Y1"))
S10B, S10C = day_soft(rgb("S10b")), day_soft(rgb("S10c"))

# Y1 talking: mouths-Y8 (same boy, same morning light, a near-frontal face) moved onto Y1's mouth
Y1_MOUTH = (800.0, 1397.0)   # Y1's drawn mouth (centre), drawing px
Y8_MOUTH = (419.0, 412.0)    # the mouth centre in the mouths-Y8 box
MSCALE, MROT = 0.62, 16.0    # Y1's face is drawn a little smaller; its mouth rises to picture-right
_yy, _xx = np.mgrid[0:Y1.shape[0], 0:Y1.shape[1]].astype(np.float32)
_ell = (((_xx - Y1_MOUTH[0]) / 74.0) ** 2 + ((_yy - Y1_MOUTH[1]) / 54.0) ** 2)
YMASK = np.clip((1.0 - _ell) / 0.35, 0, 1)[..., None]  # a feathered ellipse that covers Y1's own open mouth
_ring = (_ell > 0.75) & (_ell < 1.0)


def _y1_mouth(i):
    sp = Image.open(ART / f"mouths-Y8-{i}.png").convert("RGB")
    cx, cy = Y8_MOUTH
    r = 130
    c = sp.crop((int(cx - r), int(cy - r), int(cx + r), int(cy + r)))
    n = int(round(2 * r * MSCALE))
    c = c.resize((n, n), Image.LANCZOS).rotate(MROT, resample=Image.BICUBIC)
    a = gaussian_filter(np.asarray(c).astype(np.float32), (0.8, 0.8, 0))  # Y1 is softer than the mouth art
    out = Y1.copy()
    x0, y0 = int(round(Y1_MOUTH[0] - n / 2)), int(round(Y1_MOUTH[1] - n / 2))
    layer = Y1.copy()
    layer[y0:y0 + n, x0:x0 + n] = day_soft(a)
    # colour match: the patch's skin ring to Y1's skin ring
    k = Y1[_ring].mean(0) / np.maximum(layer[_ring].mean(0), 1.0)
    layer = np.clip(layer * k, 0, 255)
    return out * (1 - YMASK) + layer * YMASK


Y1T = {i: _y1_mouth(i) for i in range(4)}
FACE_Y = (780.0, 1250.0)


def y_cam(t, a):
    u = (t - S10) / (S10 + M.T_STEPS[0] - S10)
    z = 1.0 + 0.08 * ease(u)
    return view(a, z, *at(a, z, FACE_Y, (540, 900 - 40 * ease(u))))


# ---------------------------------------------------------------- the timeline
T_C, T_D, T_E = 2.30, M.THUNDER[1][0], 7.60
T_ZIPSWAP = M.T_ZIP[0] + 0.45
T_HEAD = M.T_LAUGH - 0.10
T_BLACK = M.T_FALL + 1.05     # the sound's black silence
HEADC = (470.0, 930.0)


def frame_at(t):
    if t < M.THUNDER[0][0]:                       # A: him at the door
        z = 1.05 + 0.03 * ease(t / 0.7)
        return view(F9, z, 900, 1028)
    if t < T_C:                                    # B: flash 1, her; zip pull 1
        name = "M9a" if t >= T_ZIPSWAP else "M9"
        u = ease((t - M.THUNDER[0][0]) / (T_C - M.THUNDER[0][0]))
        z = 1.0 + 0.06 * u
        return view(m9_frame(name, t), z, 720 - 60 * u, 1080 - 30 * u)
    if t < T_D:                                    # C: him; "Nani...?"
        return f9_cam(t, F9M[mouth(LIP_NANI, t)])
    if t < T_E:                                    # D: flash 2, her (zip open); the head lifts on the laugh; flash 3
        name = "M9ab" if t >= T_HEAD else "M9a"
        u = ease((t - T_D) / (T_E - T_D))
        z = 1.06 + 0.40 * u
        cx, cy = at(DARK9["M9"], z, HEADC, (540, 760))
        cx0, cy0 = 660.0, 1050.0
        return view(m9_frame(name, t), z, cx0 + (cx - cx0) * u, cy0 + (cy - cy0) * u)
    if t < M.T_FALL:                               # E: him, wide
        z = 1.02 + 0.02 * ease((t - T_E) / (M.T_FALL - T_E))
        return view(F9, z, 900, 1028)
    if t < T_BLACK:                                # F: on the floor
        k = round((t - M.T_FALL) * FPS)
        dy = {0: 5.0, 1: -3.0, 2: 1.0}.get(k, 0.0)
        return view(F9B, 1.04 + 0.01 * ease((t - M.T_FALL) / 1.0), 900, 1028, 0.0, dy)
    if t < S10:
        return np.zeros((H_, W, 3), np.float32)
    # ---------------- S10
    t_breath = S10 + M.T_BREATH + 0.05
    t_open = S10 + M.T_BREATH + 0.70
    if t < S10 + M.T_STEPS[0]:
        if t < t_breath:
            return y_cam(t, YA)
        if t < t_open:
            return y_cam(t, YC)
        return y_cam(t, Y1T[mouth(LIP_BETA, t)] if t >= S10 + M.T_BETA - 0.1 else Y1)
    if t < S10 + M.T_SWELL:                        # the empty room (the door leaf cropped out at the left)
        u = ease((t - S10 - M.T_STEPS[0]) / (M.T_SWELL - M.T_STEPS[0]))
        z = 1.06 + 0.03 * u
        return view(S10B, z, 860 + 10 * u, 1100)
    u = ease((t - S10 - M.T_SWELL) / 3.0)          # low under the bed: a slow push onto the bag
    z = 1.0 + 0.12 * u                             # the whole bag stays in frame
    cx, cy = at(S10C, z, (560.0, 1290.0), (540, 1050))
    return view(S10C, z, 720 + (cx - 720) * u, 1280 + (cy - 1280) * u)


def finish(f, i):
    rng = np.random.default_rng(9910_000 + i)
    return np.clip(f + rng.normal(0, 3.4 if lt(i) < S10 else 2.0, (H_, W)).astype(np.float32)[..., None], 0, 255).astype(np.uint8)


def encode(dst, rng):
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for i in rng:
        ff.stdin.write(finish(frame_at(lt(i)), i).tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, len(rng), "frames")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    args = ap.parse_args()
    if args.frames:
        d = OUT / "frames" / "s910"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            i = round((float(ts) + G0) * FPS) - F0
            Image.fromarray(finish(frame_at(lt(i)), i)).save(d / f"t{float(ts):06.2f}.png")
        return
    encode(OUT / "s9-v1-picture.mp4", range(0, N9))
    encode(OUT / "s10-v1-picture.mp4", range(N9, NALL))
    with open(OUT / "s10-v1-mouths.txt", "w") as fh:
        for i in range(NALL):
            t = lt(i)
            if M.T_NANI <= t < T_D:
                fh.write(f"{i} {t:.3f} F9 {mouth(LIP_NANI, t)}\n")
            if S10 + M.T_BETA - 0.1 <= t < S10 + M.T_STEPS[0]:
                fh.write(f"{i} {t:.3f} Y1 {mouth(LIP_BETA, t)}\n")


if __name__ == "__main__":
    main()
