"""T1 copy of make_s1p.py (2026-11-09, P7 untouched): Scenes 1+2 picture for render/s1s2s4-T1.mp4, video only.
Only change: the plug insert at 30.40 to 31.40 inside the door shot (K-plug-a, then K-plug-b at 30.90: his sneaker catches the grey
coiled cord by the bedside socket, the plug pops out, he walks on), hard cut in and out, a slight push. Out: build/s1redo/T1-s12-video.mp4.
Original doc: Scene 1 polish P1: old Scene 1 redrawn (board/chatgpt/s1-polish); was redo R1/R2 (2026-11-08): new frames board/chatgpt/s1-redo, approved J2 audio 0 to 36.5 s, no lip sync.
Run: .venv-parler/bin/python build/s1redo/make_s1r.py  -> render/s1s2-polish-P7.mp4"""
import os, subprocess, numpy as np
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = f"{P}/board/chatgpt/s1-polish"; FPS = 30; W, H = 1080, 1920; END = 42.1
IM = {}
def im(n):
    if n not in IM: IM[n] = Image.open(f"{A}/../s2-polish/{n[3:]}.png" if n.startswith("S2:") else (f"{A}/up2/K-{n}.png" if os.path.exists(f"{A}/up2/K-{n}.png") else f"{A}/K-{n}.png")).convert("RGB")
    return IM[n]
# shots: (start, end, zoom0, zoom1, centre x0,y0 -> x1,y1 as fractions, states [(t_from, name)])
S = [
 (0.00, 3.27, 1.00, 1.05, (.5,.5), (.5,.48), [(0, "03t1"), (1.27, "03t6")]),
 (3.27, 6.70, 1.00, 1.04, (.5,.5), (.5,.5), [(0, "04a"), (4.25, "04b"), (4.90, "04p1"), (5.92, "04p5"), (6.11, "04p1")]),
 (6.70, 9.40, 1.55, 1.65, (.32,.47), (.31,.46), [(0, "05b")]),
 (9.40, 13.57, 1.55, 1.65, (.36,.46), (.35,.45), [(0, "06Rb"), (11.30, "06blink"), (11.43, "06Rb")]),
 (13.57, 15.60, 1.00, 1.03, (.5,.5), (.6,.5), [(0, "07g1s"), (15.03, "07g4s"), (15.40, "07g8s")]),
 (15.60, 16.97, 1.04, 1.00, (.5,.5), (.5,.5), [(0, "07Fa"), (15.94, "07Fb")]),
 (16.97, 18.97, 1.00, 1.05, (.5,.5), (.5,.42), [(0, "09P")]),
 (18.97, 21.97, 1.00, 1.04, (.5,.5), (.55,.45), [(0, "09Wnb-down"), (19.70, "09Wnb-mid"), (19.92, "09W8nb"), (20.36, "09Wnb-turn"), (20.48, "09Wnb-friend")]),
 (21.97, 24.97, 1.55, 1.65, (.32,.48), (.31,.47), [(0, "08a")]),
 (24.97, 29.90, 1.00, 1.05, (.5,.5), (.45,.55), [(0, "10a"), (25.62, "10c"), (27.85, "10r3"), (28.25, "10r6"), (28.75, "10r8")]),
 (29.90, 32.90, 1.00, 1.04, (.5,.5), (.6,.45), [(0, "11c"), (31.30, "11c2"), (31.60, "11d")]),
 (32.90, 35.00, 1.00, 1.04, (.5,.5), (.4,.4), [(0, "12p1"), (33.18, "12p5"), (33.33, "12p1"), (33.78, "12p5"), (33.93, "12p1"), (34.48, "12p5"), (34.63, "12p1")]),
 (35.00, 36.50, 1.00, 1.05, (.5,.4), (.5,.35), [(0, "13a")]),
 (36.50, 38.10, 1.00, 1.05, (.5,.5), (.42,.45), [(0, "S2:up-S2-04aF")]),
 (38.10, 40.60, 1.12, 1.20, (.5,.42), (.5,.4), [(0, "S2:K-02aL-close"), (39.67, "S2:K-02aM-close")]),
 (40.60, END, 1.00, 1.04, (.5,.5), (.45,.5), [(0, "S2:K-05bF")]),
]
XF_SHOT = {1: 0, 2: 4, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0, 9: 8, 10: 0, 11: 0, 12: 10, 13: 6, 14: 2, 15: 3}  # dissolve frames INTO shot i
XF_STATE = 3  # frames for a pose change inside a shot (pats use 3)
import json as _json
_V = _json.load(open(f"{P}/build/s1redo/voice-env.json"))
# lip flap: (base drawing, from, to): voice windows where that face speaks; the base itself is the "open" mouth except 03t1
TALK = [("03t1", 0.15, 1.27), ("03t6", 1.27, 3.27), ("05b", 6.70, 9.40), ("09Wnb-friend", 20.48, 22.20)]
def mouth(base, t):
    for b, t0, t1 in TALK:
        if b == base and t0 <= t < t1:
            f = int(t * FPS) // 2 * 2            # on twos
            e = max(_V["env"][f], _V["env"][f + 1]); c = _V["cen"][f]
            m = "closed" if e < (-30 if base == "09Wnb-friend" else -38) else "slight" if e < -26 else "round" if e < -17 and c <= 1500 else "slight" if e < -17 else ("open" if c > 1500 else "round")
            if m == "open" and base != "03t1": return base
            return f"{base}__{m}"
    if os.path.exists(f"{A}/K-{base}__closed.png"): return f"{base}__closed"
    return base
def ease(u): return u*u*(3-2*u)
def render_shot(i, t):
    t0, t1, z0, z1, c0, c1, st = S[i]
    u = ease(min(max((t-t0)/(t1-t0), 0), 1))
    z = z0+(z1-z0)*u; cx = c0[0]+(c1[0]-c0[0])*u; cy = c0[1]+(c1[1]-c0[1])*u
    def frame(name):
        src = im(name); sw, sh = src.size
        cw, ch = sw/z, sh/z
        x0 = min(max(cx*sw-cw/2, 0), sw-cw); y0 = min(max(cy*sh-ch/2, 0), sh-ch)
        return np.asarray(src.transform((W, H), Image.EXTENT, (x0, y0, x0+cw, y0+ch), Image.BICUBIC), np.float32)
    # pose state with short blend
    cur = st[0][1]; prev = None; ts = 0
    for k, (tf, n) in enumerate(st):
        if t >= (t0 if tf == 0 else tf): prev, cur, ts = (st[k-1][1] if k else None), n, tf
    out = frame(mouth(cur, t))
    nf = {"03t6": 2, "09Wnb-mid": 1, "09W8nb": 1, "09Wnb-turn": 1, "09Wnb-friend": 1, "10c": 4, "10r3": 4, "10r6": 3, "10r8": 3, "11c2": 1, "11d": 1, "04b": 4, "04p1": 2, "07Fb": 3, "07g8s": 1, "06blink": 2, "06Rb": 2, "S2:K-02aM-close": 10}.get(cur, 3)
    if prev and ts and t < ts + nf/FPS:
        a = (t-ts)/(nf/FPS); out = out*a + frame(mouth(prev, t))*(1-a)
    return out
PLUG = (30.40, 31.40, 30.90)                 # T1: the plug insert (J2 times; Scenes 1+2 times are unchanged in T1)
def plug(t):
    u = ease(min(max((t - PLUG[0]) / (PLUG[1] - PLUG[0]), 0), 1)); z = 1.00 + 0.03 * u
    src = im("plug-a" if t < PLUG[2] else "plug-b"); sw, sh = src.size; cw, ch = sw / z, sh / z
    x0 = (sw - cw) * 0.45; y0 = (sh - ch) * 0.60
    return np.asarray(src.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC), np.float32)
def shot_at(t):
    for i in range(len(S)-1, -1, -1):
        if t >= S[i][0]: return i
    return 0
os.makedirs(f"{P}/render", exist_ok=True)
out = f"{P}/build/s1redo/T1-s12-video.mp4"
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
N = int(END*FPS)
for f in range(N):
    t = f/FPS; i = shot_at(t); img = render_shot(i, t)
    DIP = {10: (5, 8), 11: (5, 8)}               # soft dip through dark instead of a dissolve (no double image)
    if i in DIP and t < S[i][0] + sum(DIP[i])/FPS:
        k = (t - S[i][0]) * FPS; d0, d1 = DIP[i]
        img = render_shot(i-1, t) * (1 - 0.6*k/d0) if k < d0 else img * (0.4 + 0.6*(k-d0)/d1)
    xf = XF_SHOT.get(i, 0)
    if i > 0 and xf and t < S[i][0] + xf/FPS:
        a = (t-S[i][0])/(xf/FPS); img = img*a + render_shot(i-1, t)*(1-a)
    if PLUG[0] <= t < PLUG[1]: img = plug(t)
    ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print(out)
