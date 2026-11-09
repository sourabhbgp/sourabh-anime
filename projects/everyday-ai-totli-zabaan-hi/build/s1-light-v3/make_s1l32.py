"""S1L-v3.2 = S1L-v3.1 (make_s1l31.py) with the creator's notes (2026-11-09), cut to audio-s1-light/mix-S1-L4.wav (28.40 s):
1. the flinch is a real startle: on the cut her shoulders hitch up and in (H-shrug, hard swap, 4 frames), release through
   H-shrug-half (held 7 frames) to the base body, hard swaps (any dissolve doubled the collar); only the region below the jaw is pasted, the
   head never moves; the hard blink as before, then the eyes open slowly into the hurt.
2. walk-out: no walking drawing (walk1_1 had fused legs): he is at the door, hand on the handle (walk2_2), from the
   cut; soft 8-frame dissolve to the empty doorway.
3. music: L4, "In This Moment" in very soft at the flinch (12.82), ducked under his line, rising as he leaves.
4. ending: two-shot after he has gone (22.40-24.60, one pat at 23.30), then the TOP VIEW (T1, new): two slow pats
   (25.40, 26.50), a slow blink (27.05), the sadder held face (27.40), a very slow pull out, the fade (27.65-28.40).
Run (repo root, after faces.py): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/make_s1l32.py [--check | frames...]
Out: render/s1-light/S1L-v3.2.mp4 (+ S1L-v3.2-shots.json)"""
import os, sys, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s1l31 as Q31
V = Q31.V; fr, FPS, track, ease = V.fr, V.FPS, V.track, V.ease
DUR = 28.40; N = int(round(DUR * FPS)); V.DUR, V.N = DUR, N
AUDIO = f"{V.P}/audio-s1-light/mix-S1-L4.wav"

V.WALK = track([(0, f"{V.WK}/walk2_2.png", 0), (21.62, f"{V.KP}/K-11d.png", 8)])
V.SHOTS[-1] = (fr(22.40), "11 Q two-shot, he has gone (one pat, button in her hand)", 0)
V.SHOTS.append((fr(24.60), "12 T top view (two slow pats, slow blink, sadder face, pull out, fade)", 0))

# H: startle body + eyes
# peak 4 frames (hard swap on the cut), half release 7 frames, base: held drawings, hard swaps (3/4-frame dissolves and
# even one 50/50 frame doubled the collar and sleeves at full size)
H_BODY = track([(0, "H-shrug", 0), (V.H_START / FPS + 4 / FPS, "H-shrug-half", 0), (V.H_START / FPS + 11 / FPS, "H-base", 0)])
H_EYES = track([(0, "H-flinch", 0), (12.97, "H-closed", 1), (13.20, "H-base", 6)] + V.blink(14.03, "H-base", "H-closed"))
# Q: one pat
def q_hand(f):
    return [(1.0, "Q-lift")] if fr(23.30) - 9 <= f < fr(23.30) else [(1.0, "Q-base")]
# T: top view
T_EYES = track([(0, "T-base", 0), (27.05, "T-closed", 2), (27.05 + 6 / FPS, "T-base", 2), (27.40, "T-sad", 10)])
T_MOUTH = track([(0, "T-base", 0), (27.40, "T-sad", 10)])
T_PATS = [25.40, 26.50]
def t_hand(f):
    for c, lift in zip(T_PATS, (9, 8)):
        if fr(c) - lift <= f < fr(c): return [(1.0, "T-lift")]
    return [(1.0, "T-base")]

def plate_channels(k, f, chans):
    """base + per-region state deltas; chans = [(region, track)]"""
    base = V.plate(f"{k}-base"); out = base.copy()
    for r, tr in chans:
        st = tr(f)
        if st == [(1.0, f"{k}-base")]: continue
        out += sum(w * (V.plate(n) - base) for w, n in st) * ind(k, r)
    return out
_IND = {}
def ind(k, r):
    if (k, r) not in _IND:
        if r == "body":
            m = (V.cv2.imread(f"{V.MK}/{k}_body.png", 0) > 0).astype(np.uint8)
            _IND[(k, r)] = V.cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32)[..., None]
        else: _IND[(k, r)] = V.ind(k, r)
    return _IND[(k, r)]

_orig = V.render_shot
def render_shot(i, f):
    t = f / FPS
    if i == 5:
        src = plate_channels("H", f, [("eyes", H_EYES), ("mouth", V.H_MOUTH), ("body", H_BODY)])
        z, cx, cy = V.cam(t, 12.63, 14.55, 1.02, 1.06, (.5, .46), (.5, .44)); return V.view(src, z, cx, cy)
    if i == 9:
        src = plate_channels("Q", f, [("eyes", Q31.Q_EYES), ("mouth", Q31.Q_MOUTH), ("hand", q_hand)])
        z, cx, cy = V.cam(t, 22.40, 24.60, 1.00, 1.04, (.45, .5), (.45, .5)); return V.view(src, z, cx, cy)
    if i == 10:
        src = plate_channels("T", f, [("eyes", T_EYES), ("mouth", T_MOUTH), ("hand", t_hand)])
        z, cx, cy = V.cam(t, 24.60, DUR, 1.35, 1.00, (.42, .30), (.5, .5)); return V.view(src, z, cx, cy)
    return _orig(i, f)
V.render_shot = render_shot

def frame(f):
    i = V.shot_index(f); out = render_shot(i, f); xf = V.SHOTS[i][2]
    if i > 0 and xf and f < V.SHOTS[i][0] + xf:
        a = (f - V.SHOTS[i][0] + 1) / (xf + 1); out = out * a + render_shot(i - 1, f) * (1 - a)
    t = f / FPS
    if t > 27.65: out = out * (1 - ease((t - 27.65) / 0.75))
    return out

def headlock():
    """max source-plate change outside the allowed regions, per angle, over its shots"""
    rep = {}
    for k, shots, chans in (("H", (5,), [("eyes", H_EYES), ("mouth", V.H_MOUTH), ("body", H_BODY)]),
                            ("Q", (9,), [("eyes", Q31.Q_EYES), ("mouth", Q31.Q_MOUTH), ("hand", q_hand)]),
                            ("T", (10,), [("eyes", T_EYES), ("mouth", T_MOUTH), ("hand", t_hand)])):
        base = V.plate(f"{k}-base"); allow = np.zeros(base.shape[:2], bool)
        for r, _ in chans: allow |= ind(k, r)[..., 0] > 0
        f0 = V.SHOTS[shots[0]][0]; f1 = V.SHOTS[shots[0] + 1][0] if shots[0] + 1 < len(V.SHOTS) else N
        rep[k] = max(float(np.abs(plate_channels(k, f, chans) - base).max(2)[~allow].max()) for f in range(f0, f1))
    return rep

if __name__ == "__main__":
    RD = f"{V.P}/render/s1-light"; out = f"{RD}/S1L-v3.2.mp4"
    if "--check" in sys.argv: print(headlock()); sys.exit()
    only = [int(a) for a in sys.argv[1:]]
    if only:
        import cv2; os.makedirs(f"{H}/dbg", exist_ok=True)
        for f in only: cv2.imwrite(f"{H}/dbg/v32_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    rows = []
    for i, (f0, sid, xf) in enumerate(V.SHOTS):
        f1 = V.SHOTS[i + 1][0] if i + 1 < len(V.SHOTS) else N
        rows.append(dict(shot=sid, start=round(f0 / FPS, 3), end=round(f1 / FPS, 3), xf_in=xf))
    json.dump(dict(audio="audio-s1-light/mix-S1-L4.wav", shots=rows, pats=dict(P=V.PATS, Q=[23.30], T=T_PATS), blinks=[3.45, 4.66, 14.03, 27.05],
                   startle=dict(peak=[V.H_START, V.H_START + 3], half=V.H_START + 4, base_by=V.H_START + 11)),
              open(f"{RD}/S1L-v3.2-shots.json", "w"), indent=1)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{V.W}x{V.HH}", "-r", str(FPS), "-i", "-",
                           "-i", AUDIO, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
