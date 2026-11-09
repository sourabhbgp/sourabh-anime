"""Reel eight, new Scene 1 "light", version S1L-v3 (v2 = build/s1-light/make_s1l2.py; plan board/s1-light/S1-PLAN-V3.md).
v3 (Sourabh scored v2 5/10): mostly medium shots (new two-shot P), one tight face moment (H, 1.93 s), HEAD LOCKED in
every shot (faces.py: only eyes/brows, lids and mouth regions change, 4 to 10 frame dissolves), blinks, the L3 pauses,
a two-drawing walk-out with dissolves, and the ending pat close (lab Test C drawings on K-12p1, pills removed).
Picture cut to audio-s1-light/mix-S1-L3.wav (26.40 s, timing-L3.json).
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/faces.py
                 ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/make_s1l3.py [frames...]
Out: render/s1-light/S1L-v3.mp4 (+ S1L-v3-shots.json). Every frame: one source plate at 941x1672, then ONE Lanczos
resample to 1080x1920 that is both the upscale and the camera move."""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); R = os.path.abspath(f"{P}/../..")
OLD = f"{P}/build/s1-light"; sys.path.insert(0, OLD)
import crane2 as crane
FPS, W, HH = 30, 1080, 1920; DUR = 26.40; N = int(round(DUR * FPS))
PL = f"{H}/plates"; MK = f"{H}/masks"
def fr(t): return int(round(t * FPS))
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
_I = {}
def img(path):
    if path not in _I:
        a = cv2.imread(path)
        if a.shape[:2] != (1672, 941): a = cv2.resize(a, (941, 1672), interpolation=cv2.INTER_LANCZOS4)
        _I[path] = a.astype(np.float32)
    return _I[path]
def plate(n): return img(f"{PL}/{n}.png")
def ind(k, r):
    key = ("ind", k, r)
    if key not in _I:
        m = cv2.imread(f"{MK}/{k}_{r}.png", 0) > 0
        if r == "eyes": m |= cv2.imread(f"{MK}/{k}_lids.png", 0) > 0
        _I[key] = cv2.dilate(m.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)[..., None]
    return _I[key]

# ---------------- voice envelope -> mouth (on twos, true closed in pauses), as v2 ----------------
def envelope():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{P}/audio-s1-light/stems-S1-L3/voices.wav", "-ac", "1", "-ar", "48000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    hop = 1600; e = []
    for f in range(N + 2):
        s = x[max(f * hop - 400, 0): f * hop + hop + 400]
        e.append(20 * np.log10(np.sqrt((s.astype(np.float64) ** 2).mean()) + 1e-7) if len(s) else -120)
    return np.array(e)
ENV = envelope()
def talk_track(t0, t1, floor, cap=6):
    f0, f1 = fr(t0), fr(t1); out = {}
    for f in range(f0, f1, 2):
        e = max(ENV[f], ENV[min(f + 1, N)]); nb = max(ENV[max(f - 3, 0): f].max(), ENV[f + 2: f + 5].max())
        o = e > floor and not (e < nb - 3.0); out[f] = o; out[f + 1] = o
    run = 0
    for f in range(f0, f1 + 1, 2):
        if out.get(f):
            run += 2
            if run > cap: out[f] = out[f + 1] = False; run = 0
        else: run = 0
    return out
MOUTH_M = talk_track(0.10, 2.60, -24)          # b1 (ends 2.46) on the master
MOUTH_C = talk_track(9.05, 11.65, -24)         # b2 on his single
MOUTH_P = talk_track(5.96, 8.80, -33, cap=10)  # m1 "Be.. be.. bai.. bai.." (her voice under him from 8.81)

# ---------------- region timelines: list of (t, state) keys; dissolve of `xf` frames INTO each key ----------------
def track(keys):
    """keys: [(t, name, xf)]; returns f -> [(w, name)]"""
    ks = [(fr(t), n, xf) for t, n, xf in keys]
    def at(f):
        cur = 0
        for i, (ff, n, xf) in enumerate(ks):
            if f >= ff: cur = i
        ff, n, xf = ks[cur]
        if cur > 0 and xf and f < ff + xf:
            a = (f - ff + 1) / (xf + 1); return [(a, n), (1 - a, ks[cur - 1][1])]
        return [(1.0, n)]
    return at
def blink(t, base, closed, half_xf=1):
    """natural blink at t: half (1 frame), closed (2 frames), half (1 frame) = 50/50 single frames"""
    return [(t, closed, 1), (t + 3 / FPS, base, 1)]

# D (L-D1): eyes down, blink at 3.45; second visit (14.55-15.90) hurt
D_EYES = track([(0, "D-base", 0)] + blink(3.45, "D-base", "D-closed") + [(14.40, "D-hurt", 0)])
D_MOUTH = track([(0, "D-base", 0), (14.40, "D-hurt", 0)])
# P: eyes down 4.30-4.66, blink into the lift (lids close over 3 frames, closed 3, open into mid), mid, up (8-frame
# the irises move only from mid to up as a saccade: one blend frame, no double iris), hope; the drain from "Kuch" (11.90, 10 frames)
P_EYES = track([(0, "P-down", 0), (4.66, "P-closed", 3), (4.86, "P-mid", 3), (5.17, "P-base", 1), (11.90, "P-drain", 10)])
P_MOUTH_K = track([(0, "P-down", 0), (4.70, "P-base", 8), (11.90, "P-drain", 10)])
PATS = [5.71, 6.31, 6.98, 7.71]
def p_hand(f):
    for c in PATS:
        cf = fr(c)
        if cf - 7 <= f < cf: return [(1.0, "P-lift")]                              # held drawing, hard swaps (a blend frame ghosts the hand)
    return [(1.0, "P-base")]
# H (S-H1): the flinch is the hard blink at the cut, eyes open into the hurt, blink in the hurt hold
H_START = fr(12.55) + 2
H_EYES = track([(0, "H-flinch", 0), (12.97, "H-closed", 1), (13.13, "H-base", 4)] + blink(14.03, "H-base", "H-closed"))
H_MOUTH = track([(0, "H-flinch", 0), (12.97, "H-base", 6)])

def face_plate(k, f, eyes, mouth, hand=None):
    base = plate(f"{k}-base"); out = base.copy()
    for st, r in ((eyes(f), "eyes"), (mouth(f), "mouth")) + (((hand(f), "hand"),) if hand else ()):
        d = sum(w * (plate(n) - base) for w, n in st)
        out += d * ind(k, r)
    return out

def mouth_override(k, f, st_fn, track_open, open_name):
    def m(ff):
        if track_open.get(ff, False): return [(1.0, open_name)]
        return st_fn(ff)
    return m

# ---------------- other shots ----------------
INS_SHIFT = 2.95                               # L3 button 16.05 - L2 button 13.10: the v2 insert timing, moved
KP = f"{P}/board/chatgpt/s1-polish"; WK = f"{OLD}/prep/walk"; PL2 = f"{OLD}/prep/plates2"
INS = track([(0, f"{KP}/K-10a.png", 0), (13.45 + INS_SHIFT, f"{KP}/K-10c.png", 4), (15.40 + INS_SHIFT, f"{KP}/K-10r3.png", 4),
             (15.85 + INS_SHIFT, f"{KP}/K-10r6.png", 4), (16.25 + INS_SHIFT, f"{KP}/K-10r8.png", 4)])
WALK = track([(0, f"{WK}/walk1_1.png", 0), (20.95, f"{WK}/walk2_2.png", 6), (21.62, f"{KP}/K-11d.png", 8)])   # short dissolves: a long one shows two of him
# ending pat close: Test C drawings (lab/gif-test/C-frames/comp, held, GIF timing), contacts on the lone pat sounds
LAB = f"{R}/lab/gif-test"
def k_seq():
    s = [(22.30, 10)]
    for c, step in ((23.30, 0.12), (24.40, 0.135)):          # cycle C-06..C-10, contact on C-09; the second one slower
        t0 = c - 3 * step
        s += [(t0, 6), (t0 + step, 7), (t0 + 2 * step, 8), (c, 9), (c + step + 0.02, 10)]
    return s
KSEQ = k_seq()
def k_draw(f):
    t = f / FPS; k = KSEQ[0][1]
    for tt, i in KSEQ:
        if t + 1e-6 >= tt: k = i
    return k
_K = {}
def k_plate(i):
    """Test C composite with the floor above the bed taken from K-clean (pill organizer and tablets removed)"""
    if i not in _K:
        if "clean" not in _K:
            p1 = cv2.imread(f"{LAB}/K-12p1.png").astype(np.float32); kc = cv2.imread(f"{P}/board/chatgpt/s1-light/v3/K-clean.png")
            kc = cv2.resize(kc, (941, 1672), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
            g = lambda a: cv2.GaussianBlur(cv2.cvtColor(a.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32), (0, 0), 2)
            m = np.zeros((1672, 941), np.uint8); m[150:560, 0:941] = 255; m[300:540, 480:900] = 0
            Wm = np.eye(2, 3, dtype=np.float32)
            _, Wm = cv2.findTransformECC(g(p1), g(kc), Wm, cv2.MOTION_TRANSLATION, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), m, 5)
            kc = cv2.warpAffine(kc, Wm, (941, 1672), flags=cv2.INTER_LANCZOS4 | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
            # floor above the bed edge (the dark outline), x >= 495
            gray = cv2.cvtColor(p1.astype(np.uint8), cv2.COLOR_BGR2GRAY); M = np.zeros((1672, 941), np.float32)
            for x in range(495, 941):
                col = gray[500:620, x]; ey = 500 + int(np.argmin(col))
                M[280:ey - 6, x] = 1
            M = cv2.GaussianBlur(M, (0, 0), 4)[..., None]; _K["clean"] = (kc, M, Wm.tolist())
        kc, M, _ = _K["clean"]
        c = cv2.imread(f"{LAB}/C-frames/comp/C-{i:02d}.png").astype(np.float32)
        _K[i] = c * (1 - M) + kc * M
    return _K[i]

# ---------------- shots and cameras ----------------
def cam(t, t0, t1, z0, z1, c0, c1):
    u = ease((t - t0) / (t1 - t0)); return z0 + (z1 - z0) * u, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u
SHOTS = [  # (first frame, id, xf_in: blend frames into the shot; face-to-face cuts 1 to 2 frames, longer ones double the face)
    (0,          "1-2 A crane + B master", 0),
    (fr(2.60),   "3 D medium (eyes down, blink)", 3),
    (fr(4.30),   "4 P two-shot (blink-lift, hope, Be.. bai.., pats)", 1),
    (fr(9.05),   "5 C his single", 2),
    (fr(11.45),  "6 P two-shot (hope drains)", 2),
    (H_START,    "7 H close (flinch, hurt, blink)", 0),
    (fr(14.55),  "8 D medium (hurt held)", 1),
    (fr(15.90),  "9 E insert (button)", 3),
    (fr(19.55),  "10 F over her shoulder (walk-out, door, gone)", 4),
    (fr(22.40),  "11 K pat close (empty bed)", 10),
]
P_DUR = (fr(9.05) - fr(4.30)) + (H_START - fr(11.45))
def p_cam(f):
    k = (f - fr(4.30)) if f < fr(9.05) else (fr(9.05) - fr(4.30)) + (f - fr(11.45))
    u = ease(k / P_DUR); return 1.00 + 0.08 * u, .45 + 0.02 * u, .47
def d_cam(f):
    t = f / FPS
    if f < fr(14.55): return cam(t, 2.60, 4.30, 1.02, 1.06, (.5, .52), (.5, .52))
    return cam(t, 14.55, 15.90, 1.06, 1.09, (.5, .52), (.5, .52))

def view(src, z, cx, cy):
    h, w = src.shape[:2]; cw, ch = w / z, h / z
    x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch)
    s = W / cw; M = np.float32([[s, 0, -x0 * s], [0, HH / ch, -y0 * HH / ch]])
    return cv2.warpAffine(src, M, (W, HH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)

def shot_index(f):
    for i in range(len(SHOTS) - 1, -1, -1):
        if f >= SHOTS[i][0]: return i

def render_shot(i, f):
    t = f / FPS
    if i == 0:
        m = "M1" if MOUTH_M.get(f, False) else "M2"
        return np.ascontiguousarray(crane.frame(min(t, 2.6), m)[..., ::-1], dtype=np.float32)
    if i in (1, 6):
        src = face_plate("D", f, D_EYES, D_MOUTH); z, cx, cy = d_cam(f)
    elif i in (2, 4):
        src = face_plate("P", f, P_EYES, mouth_override("P", f, P_MOUTH_K, MOUTH_P, "P-ai"), p_hand); z, cx, cy = p_cam(f)
    elif i == 3:
        src = img(f"{PL2}/{'C1' if MOUTH_C.get(f, False) else 'C2'}.png"); z, cx, cy = cam(t, 9.05, 11.45, 1.02, 1.08, (.52, .45), (.56, .42))
    elif i == 5:
        src = face_plate("H", f, H_EYES, H_MOUTH); z, cx, cy = cam(t, 12.63, 14.55, 1.02, 1.06, (.5, .46), (.5, .44))
    elif i == 7:
        src = sum(w * img(n) for w, n in INS(f)); z, cx, cy = cam(t, 15.90, 19.55, 1.15, 1.20, (1.0, .5), (1.0, .5))
    elif i == 8:
        src = sum(w * img(n) for w, n in WALK(f)); z, cx, cy = cam(t, 19.55, 22.20, 1.00, 1.09, (.5, .5), (.58, .46))
    elif i == 9:
        src = k_plate(k_draw(f)); z, cx, cy = cam(t, 22.40, 26.40, 1.00, 1.04, (.5, .5), (.5, .5))
    return view(src, z, cx, cy)

def frame(f):
    i = shot_index(f); out = render_shot(i, f); xf = SHOTS[i][2]
    if i > 0 and xf and f < SHOTS[i][0] + xf:
        a = (f - SHOTS[i][0] + 1) / (xf + 1); out = out * a + render_shot(i - 1, f) * (1 - a)
    t = f / FPS
    if t > 25.62: out = out * (1 - ease((t - 25.62) / 0.75))      # fade to night with the audio's end fade
    return out

def shot_table():
    rows = []
    for i, (f0, sid, xf) in enumerate(SHOTS):
        f1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else N
        rows.append(dict(shot=sid, start=round(f0 / FPS, 3), end=round(f1 / FPS, 3), xf_in=xf))
    return dict(shots=rows, pats_P=PATS, k_seq=KSEQ, mouth_M=[k for k, v in sorted(MOUTH_M.items()) if v],
                mouth_C=[k for k, v in sorted(MOUTH_C.items()) if v], mouth_P=[k for k, v in sorted(MOUTH_P.items()) if v])

if __name__ == "__main__":
    RD = f"{P}/render/s1-light"; out = f"{RD}/S1L-v3.mp4"
    only = [int(a) for a in sys.argv[1:]]
    if only:
        os.makedirs(f"{H}/dbg", exist_ok=True)
        for f in only: cv2.imwrite(f"{H}/dbg/f{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    json.dump(shot_table(), open(f"{RD}/S1L-v3-shots.json", "w"), indent=1)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", f"{P}/audio-s1-light/mix-S1-L3.wav", "-map", "0:v", "-map", "1:a",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k",
                           "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 100 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
