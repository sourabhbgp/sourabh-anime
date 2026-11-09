"""Scene 4 polish S4P1 (2026-11-09): frames board/chatgpt/s4-polish (x2 in up2/), approved audio audio-s4-new/scene4-mix.wav (40.5 s).
Camera = keyframes (t, zoom, cx, cy) per shot, eased; pose states inside a shot blend over nf frames.
Run: .venv-parler/bin/python build/s4redo/make_s4p.py -> render/s4-polish-S4P2.mp4"""
import os, json, subprocess, numpy as np
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = f"{P}/board/chatgpt/s4-polish"; S2 = f"{P}/board/chatgpt/s2-polish"
FPS = 30; W, H = 1080, 1920; END = 40.5
IM = {}
def im(n):
    if n not in IM:
        p = f"{S2}/{n[3:]}.png" if n.startswith("S2:") else (f"{A}/up2/{n}.png" if os.path.exists(f"{A}/up2/{n}.png") else f"{A}/{n}.png")
        IM[n] = Image.open(p).convert("RGB")
    return IM[n]
# (start, end, camera keys [(t, z, cx, cy)], states [(t, name, nf)])
S = [
 (0.0, 3.0, [(0, 1.04, .481, .50), (3.0, 1.10, .46, .48)], [(0, "S2:K-05bF", 0), (0.4, "S2:K-05bF-night", 66)]),
 (3.0, 7.0, [(3.0, 1.9, .30, .30), (3.6, 1.9, .30, .30), (5.0, 1.9, .70, .735), (5.8, 2.2, .60, .74), (7.0, 2.5, .58, .74)], [(0, "B-travel1", 0)]),
 (7.0, 9.0, [(7.0, 1.60, .34, .38), (9.0, 1.70, .33, .37)], [(0, "A-hurt", 0)]),
 (9.0, 13.0, [(9.0, 1.12, .45, .55), (13.0, 1.18, .45, .55)], [(0, "A", 0), (9.62, "A-press1", 3), (10.2, "A", 3), (11.42, "A-press2", 3), (12.35, "A", 3)]),
 (13.0, 16.0, [(13.0, 1.7, .32, .30), (13.5, 1.7, .32, .30), (15.4, 1.7, .52, .70), (16.0, 1.75, .53, .71)], [(0, "C-travel2", 0)]),
 (16.0, 18.0, [(16.0, 1.60, .34, .38), (18.0, 1.70, .33, .37)], [(0, "A-understands", 0)]),
 (18.0, 22.0, [(18.0, 1.30, .40, .48), (22.0, 1.42, .38, .47)], [(0, "D-closed", 0)]),
 (22.0, 26.0, [(22.0, 1.15, .45, .55), (26.0, 1.22, .42, .5)], [(0, "A-look-tray", 0), (22.3, "A-pick", 3), (23.15, "A-mouth", 4), (23.95, "A-swallow", 4)]),
 (26.0, 37.5, [(26.0, 1.20, .40, .45), (37.5, 1.45, .40, .44)], [(0, "E-break", 0), (27.15, "E-cry", 4), (27.9, "E-break", 3), (28.05, "E-cry", 2), (28.65, "E-break", 3), (28.8, "E-cry", 2), (29.45, "E-break", 3), (29.6, "E-cry", 2), (30.85, "E-strain", 4), (32.73, "E-word-be", 2), (33.65, "E-cry", 3), (35.7, "E-word-ta", 2), (36.32, "E-stop", 6)]),
 (37.5, END, [(37.5, 1.00, .5, .5), (END, 1.04, .48, .5)], [(0, "F-end", 0)]),
]
XF = {1: 0, 2: 0, 3: 2, 4: 0, 5: 2, 6: 3, 7: 0, 8: 3}
# call lip flap from the voice stem (18.5 to ~20.5), on twos
import soundfile as sf
v, sr = sf.read(f"{P}/audio-s4-new/stems/voices-prebus.wav", always_2d=True); v = v.mean(1)
def env(f):
    s = v[int(f*sr/FPS):int((f+2)*sr/FPS)]; return 20*np.log10(np.sqrt((s**2).mean()+1e-12))
def call_mouth(t):
    if 18.45 <= t < 20.8:
        e = env(int(t*FPS)//2*2)
        return "D-closed" if e < -40 else "D-slight" if e < -28 else "D-open"
    return None
def ease(u): return u*u*(3-2*u)
def cam(keys, t):
    if t <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease((t-t0)/(t1-t0)); return [x+(y-x)*u for x, y in zip(a, b)]
    return keys[-1][1:]
def frame(name, z, cx, cy):
    src = im(name); sw, sh = src.size; cw, ch = sw/z, sh/z
    x0 = min(max(cx*sw-cw/2, 0), sw-cw); y0 = min(max(cy*sh-ch/2, 0), sh-ch)
    return np.asarray(src.transform((W, H), Image.EXTENT, (x0, y0, x0+cw, y0+ch), Image.BICUBIC), np.float32)
def shot(i, t):
    t0, t1, keys, st = S[i]; z, cx, cy = cam(keys, t)
    cur, prev, ts, nf = st[0][1], None, 0, 0
    for k, (tf, n, f) in enumerate(st):
        if t >= (t0 if tf == 0 else tf): prev, cur, ts, nf = (st[k-1][1] if k else None), n, tf, f
    m = call_mouth(t) if cur.startswith("D-") else None
    out = frame(m or cur, z, cx, cy)
    if prev and ts and nf and t < ts + nf/FPS:
        a = (t-ts)/(nf/FPS); out = out*a + frame(prev, z, cx, cy)*(1-a)
    return out
def shot_at(t):
    for i in range(len(S)-1, -1, -1):
        if t >= S[i][0]: return i
    return 0
out = f"{P}/render/s4-polish-S4P2.mp4"
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-i", f"{P}/audio-s4-new/scene4-mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "256k", "-shortest", out], stdin=subprocess.PIPE)
for f in range(int(END*FPS)):
    t = f/FPS; i = shot_at(t); img = shot(i, t); xf = XF.get(i, 0)
    if i == 9 and t < S[9][0] + 24/FPS:          # dip: the close fades to 35 %, then the wide rises from 35 % (no double image)
        k = (t - S[9][0]) * FPS
        img = shot(8, t) * (1 - 0.65*k/10) if k < 10 else img * (0.35 + 0.65*(k-10)/14)
    if i > 0 and xf and t < S[i][0] + xf/FPS:
        a = (t-S[i][0])/(xf/FPS); img = img*a + shot(i-1, t)*(1-a)
    ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print(out)
