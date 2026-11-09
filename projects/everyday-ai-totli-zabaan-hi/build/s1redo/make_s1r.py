"""Scene 1 redo, rough cut R1 (2026-11-08): new frames board/chatgpt/s1-redo, approved J2 audio 0 to 36.5 s, no lip sync.
Run: .venv-parler/bin/python build/s1redo/make_s1r.py  -> render/s1-redo-R2.mp4"""
import os, subprocess, numpy as np
from PIL import Image
P = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
A = f"{P}/board/chatgpt/s1-redo"; FPS = 30; W, H = 1080, 1920; END = 36.5
IM = {}
def im(n):
    if n not in IM: IM[n] = Image.open(f"{A}/S1R-{n}.png").convert("RGB")
    return IM[n]
# shots: (start, end, zoom0, zoom1, centre x0,y0 -> x1,y1 as fractions, states [(t_from, name)])
S = [
 (0.00, 4.20, 1.00, 1.08, (.45,.6), (.4,.62), [(0, "01b")]),
 (4.20, 9.30, 1.00, 1.06, (.5,.5), (.45,.48), [(0, "02a-sad"), (5.98, "02b-sad"), (6.11, "02a-sad"), (7.68, "02b-sad"), (7.81, "02a-sad")]),
 (9.30, 13.80, 1.07, 1.00, (.55,.45), (.5,.5), [(0, "03-his")]),
 (13.80, 15.55, 1.00, 1.03, (.5,.5), (.5,.5), [(0, "04a0-lift"), (14.35, "04a-reach"), (15.03, "04b-fall")]),
 (15.55, 18.60, 1.03, 1.00, (.5,.5), (.5,.5), [(0, "05-floor")]),
 (18.60, 24.60, 1.00, 1.08, (.5,.5), (.35,.55), [(0, "06-shame")]),
 (24.60, 30.40, 1.00, 1.06, (.5,.5), (.45,.5), [(0, "07a-sad"), (26.40, "07b-sad"), (28.55, "07bc-mid"), (28.85, "07c-sad")]),
 (30.40, 33.10, 1.00, 1.04, (.5,.5), (.55,.5), [(0, "08a2-leave")]),
 (33.10, 35.00, 1.00, 1.04, (.5,.5), (.45,.45), [(0, "09a-patclose"), (33.17, "09b-patup"), (33.33, "09a-patclose"), (33.77, "09b-patup"), (33.93, "09a-patclose"), (34.47, "09b-patup"), (34.63, "09a-patclose")]),
 (35.00, END, 1.00, 1.06, (.5,.4), (.5,.35), [(0, "10-top")]),
]
XF_SHOT = {1: 8, 2: 8, 3: 3, 4: 2, 5: 6, 6: 10, 7: 10, 8: 10, 9: 12}  # dissolve frames INTO shot i
XF_STATE = 3  # frames for a pose change inside a shot (pats use 3)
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
    out = frame(cur)
    nf = 3 if ("pat" in cur or "pat" in str(prev)) else XF_STATE
    if prev and ts and t < ts + nf/FPS:
        a = (t-ts)/(nf/FPS); out = out*a + frame(prev)*(1-a)
    return out
def shot_at(t):
    for i in range(len(S)-1, -1, -1):
        if t >= S[i][0]: return i
    return 0
os.makedirs(f"{P}/render", exist_ok=True)
out = f"{P}/render/s1-redo-R2.mp4"; wav = f"{P}/audio-s1-test/mix-S1S2-J2-final.wav"
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
     "-ss", "0", "-t", str(END), "-i", wav, "-af", f"afade=t=out:st={END-1.0}:d=1.0",
     "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-shortest", out], stdin=subprocess.PIPE)
N = int(END*FPS)
for f in range(N):
    t = f/FPS; i = shot_at(t); img = render_shot(i, t)
    xf = XF_SHOT.get(i, 0)
    if i > 0 and xf and t < S[i][0] + xf/FPS:
        a = (t-S[i][0])/(xf/FPS); img = img*a + render_shot(i-1, t)*(1-a)
    if t > END-0.6: img = img*max(0, (END-t)/0.6)
    ff.stdin.write(np.clip(img, 0, 255).astype(np.uint8).tobytes())
ff.stdin.close(); ff.wait(); print(out)
