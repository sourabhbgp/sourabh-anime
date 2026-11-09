"""Reel eight, new Scene 1 "light", version S1L-v2 (v1 = make_s1l.py). v2 changes (coordinator, 2026-11-09):
1. walk-out: he walks in from the right edge to the door and out through it (walk1/walk2 grids pasted on the K-11d plate);
2. two slow weak lone pats of her hand holding the button on K-11d (contacts 19.90, 21.00);
3. crane window content = S-M1 everywhere (crane2.py: room outpainted from S-M1 itself, no old outpaint);
4. eye lift earlier (shot 3 -> 4 cut at 3.55, G1 by 4.13) so the flap covers the first "Be..";
5. hard cuts between in-between drawings (no dissolves inside the runs) and a wider, softer head mask (prep/plates2).
Was: S1L-v1 (board/s1-light/BUILD-BRIEF.md, DIRECTOR-ANGLES.md section 1).
Picture cut to the fixed audio audio-s1-light/mix-S1-L2.wav (23.15 s, timing-L2.json).
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light/make_s1l2.py
Needs prep/plates2 (S1L_PREP=plates2 prep_light.py), prep/walk (prep_v2.py).  Out: render/s1-light/S1L-v2.mp4 (+ S1L-v2-shots.json)
Every frame: one full plate composed at source size (941x1672: base drawing + face/mouth drawing + pat layer), then ONE
whole-frame Lanczos resample to 1080x1920 that is both the upscale and the camera move (scale/translate only)."""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); sys.path.insert(0, H)
import crane2 as crane
FPS, W, HH = 30, 1080, 1920; DUR = 23.15; N = int(round(DUR * FPS))   # 695 frames (last one at 23.133)
PL = f"{H}/prep/plates2"; V2 = f"{P}/board/chatgpt/s1-light/v2"; WK = f"{H}/prep/walk"; KP = f"{P}/board/chatgpt/s1-polish"; PAT = f"{P}/board/chatgpt/s1-light/pat"
_I = {}
def img(name):
    if name not in _I:
        p = next(q for q in (f"{PL}/{name}.png", f"{WK}/{name}.png", f"{KP}/{name}.png") if os.path.exists(q))
        a = cv2.imread(p)
        if a.shape[:2] != (1672, 941): a = cv2.resize(a, (941, 1672), interpolation=cv2.INTER_LANCZOS4)   # K-10/K-11 are 940-942 x 1670-1672
        _I[name] = a.astype(np.float32)
    return _I[name]
_L = {}
def pat(name):
    if name not in _L:
        a = cv2.imread(f"{PAT}/layers/{name}.png", cv2.IMREAD_UNCHANGED).astype(np.float32)
        _L[name] = (a[..., :3], a[..., 3:] / 255)
    return _L[name]
_LP = {}
def lone(name):
    if name not in _LP:
        a = cv2.imread(f"{WK}/{name}.png", cv2.IMREAD_UNCHANGED).astype(np.float32); _LP[name] = (a[..., :3], a[..., 3:] / 255)
    return _LP[name]
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def fr(t): return int(round(t * FPS))

# ---------------- voice envelope -> mouth (on twos, min 2 frames, true closed in pauses) ----------------
def envelope():
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{P}/audio-s1-light/stems-S1-L2/voices.wav", "-ac", "1", "-ar", "48000",
                                      "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    hop = 1600; e = []
    for f in range(N + 2):
        s = x[max(f * hop - 400, 0): f * hop + hop + 400]
        e.append(20 * np.log10(np.sqrt((s.astype(np.float64) ** 2).mean()) + 1e-7) if len(s) else -120)
    return np.array(e)
ENV = envelope()
def talk_track(t0, t1, floor, cap=6):
    """dict frame -> open? for frames in [t0,t1). Speech = level above floor; inside speech the mouth opens on the
    syllables and closes in the dips between them, decided per pair of frames (on twos), open runs capped at `cap`
    frames by a 2-frame close, closed in every pause."""
    f0, f1 = fr(t0), fr(t1); out = {}
    for f in range(f0, f1, 2):
        e = max(ENV[f], ENV[min(f + 1, N)]); nb = max(ENV[max(f - 3, 0): f].max(), ENV[f + 2: f + 5].max())
        o = e > floor and not (e < nb - 3.0)                     # a dip between two syllables closes it
        out[f] = o; out[f + 1] = o
    run = 0
    for f in range(f0, f1 + 1, 2):
        if out.get(f): 
            run += 2
            if run > cap: out[f] = out[f + 1] = False; run = 0
        else: run = 0
    return out
MOUTH_M = talk_track(0.10, 2.60, -24)      # b1 (ends 2.46)
MOUTH_C = talk_track(7.30, 9.90, -24)      # b2 on his single
MOUTH_G = talk_track(4.13, 7.06, -33, cap=10)      # m1 after her eyes are up ("be.. bai.. bai..")

# ---------------- shots ----------------
# each: (start s, name, camera(t)->(zoom, cx, cy), states(t)->list of (weight, plate-maker))
def cam(t, t0, t1, z0, z1, c0, c1):
    u = ease((t - t0) / (t1 - t0)); return z0 + (z1 - z0) * u, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u

def seq_schedule(start_f, names, holds, xf):
    """drawings with frame holds; returns list of (frame_from, name); crossfade xf frames into each new drawing"""
    out = []; f = start_f
    for n, h in zip(names, holds): out.append((f, n)); f += h
    return out, f
def state_at(f, sched, xf):
    """[(w, name)] for frame f given [(frame_from, name)] (first entry is the start), short crossfades"""
    cur = None; k = -1
    for i, (ff, n) in enumerate(sched):
        if f >= ff: cur, k = n, i
    if k > 0 and xf and f < sched[k][0] + xf:
        a = (f - sched[k][0] + 1) / (xf + 1); return [(a, cur), (1 - a, sched[k - 1][1])]
    return [(1.0, cur)]

# shot 4 (G): face schedule, pats
G_START = fr(3.55); G_END = fr(7.30)
LIFT, LIFT_END = seq_schedule(G_START, ["G0"] + [f"lift{j}" for j in range(1, 7)], [3, 3, 2, 2, 2, 3, 3], 0)
LIFT.append((LIFT_END, "G1"))                                 # G1 from 4.13 s
CONTACTS = [3.96, 4.56, 5.23, 5.96]
def pat_schedule():
    s = {}; cyc = [["p01", "p02", "p03", "p04", "p05"], ["p06", "p07", "p08", "p09", "p10"]]
    for i, c in enumerate(CONTACTS):
        cf = fr(c); L = cyc[i % 2]; parts = [(L[0], 3), (L[1], 5), (L[2], 3), (L[3], 3)]
        f = cf - 11
        for n, h in parts:
            for k in range(h): s[f + k] = n
            f += h
        nxt = fr(CONTACTS[i + 1]) - 11 if i + 1 < len(CONTACTS) else fr(6.60)
        for k in range(f, nxt): s[k] = L[4]
    return {k: v for k, v in s.items() if k >= G_START}
PATS = pat_schedule()                                          # after 6.60 the plate's own (flat) hand, = p10 within 3/255
S6_START = fr(9.70); H_START = fr(10.80) + 2                    # the one hard cut: "RA-" + 2 frames
FADE, FADE_END = seq_schedule(fr(10.00), [f"fade{j}" for j in range(1, 7)], [5, 3, 3, 3, 4, 6], 0)
FADE = [(S6_START, "G1")] + FADE + [(FADE_END, "G3")]
OPEN, OPEN_END = seq_schedule(fr(11.30), [f"open{j}_b2" for j in (1, 2, 3)] + [f"open{j}_b1" for j in (4, 5, 6)], [6, 4, 4, 4, 5, 7], 0)
OPEN = [(H_START, "H2")] + OPEN + [(OPEN_END, "H1")]
E_START = fr(12.95); INS = [(E_START, "K-10a"), (fr(13.45), "K-10c"), (fr(15.40), "K-10r3"), (fr(15.85), "K-10r6"), (fr(16.25), "K-10r8")]
F_START = fr(16.60);   # cut on his hand gone right; 16.20 in the plan left him frozen mid-stride 2.1 s on K-11c
# walk: he comes in from the right edge (walk1 cell 1), walks to the door (walk1b cells 2-6, steadily smaller), his hand
# on the handle and through the doorway (walk2 cells 2-5), empty doorway (K-11d) at 19.05. walk1b_1 (= the start key),
# K-11c and walk2_1 are left out: K-11c and walk2_1 are drawn 6 to 12 percent bigger than their neighbours (he would grow).
# Latch 18.31 on walk2_2 (hand on the handle). Holds 7-8 frames (10 drawings fill 2.45 s), none over 0.28 s.
WALK = [(F_START, "walk1_1"), (fr(16.87), "walk1b_2"), (fr(17.13), "walk1b_3"), (fr(17.40), "walk1b_4"), (fr(17.67), "walk1b_5"),
        (fr(17.95), "walk1b_6"), (fr(18.23), "walk2_2"), (fr(18.50), "walk2_3"), (fr(18.73), "walk2_4"), (fr(18.90), "walk2_5"),
        (fr(19.05), "K11d")]
LONE = {}                                                          # lone pats on K-11d: frame -> layer
# lp_lift came out lower-left of the plate hand (reads as a jiggle, not a lift), lp_down sits a little above the plate
# hand: so lp_down is the small lift on both sides of the peak; the second pat is weaker (small lift only)
for c, parts in ((19.90, [("lp_down", 4), ("lp_peak", 6), ("lp_down", 4)]), (21.00, [("lp_down", 7)])):
    f = fr(c) - sum(h for _, h in parts)
    for n, h in parts:
        for k in range(h): LONE[f + k] = n
        f += h

def G_face(f):
    """G shot plate names with weights at frame f (shots 4 and 6)"""
    if f < S6_START:
        st = state_at(f, LIFT, 0)
        if st == [(1.0, "G1")] and f in MOUTH_G and MOUTH_G[f]: st = [(1.0, "G2")]
        return st
    return state_at(f, FADE, 0)

SHOTS = [  # (first frame, id, camera)
    (0,          "1-2 crane+master", None),
    (fr(2.60),   "3 D1",   lambda t: cam(t, 2.60, 3.55, 1.02, 1.07, (.5, .55), (.5, .55))),
    (G_START,    "4 G",    None),
    (fr(7.30),   "5 C",    lambda t: cam(t, 7.30, 9.70, 1.02, 1.08, (.52, .45), (.56, .42))),
    (S6_START,   "6 G",    None),
    (H_START,    "7 H",    lambda t: cam(t, 10.867, 12.95, 1.02, 1.07, (.5, .46), (.5, .44))),
    (E_START,    "8 E",    lambda t: cam(t, 12.95, 16.60, 1.15, 1.20, (1.0, .5), (1.0, .5))),   # right-aligned: crops the old long blue sleeve at the left edge
    (F_START,    "9-10 F", lambda t: cam(t, 16.60, 21.60, 1.00, 1.10, (.5, .5), (.6, .45))),
]
XF_IN = {1: 3, 2: 2, 3: 3, 4: 3, 5: 0, 6: 3, 7: 4}            # crossfade frames into shot i (5 = the hard cut)
G_DUR = (fr(7.30) - G_START) + (H_START - S6_START)            # one G camera clock over shots 4 + 6
def g_cam(f):
    k = (f - G_START) if f < fr(7.30) else (fr(7.30) - G_START) + (f - S6_START)
    u = ease(k / G_DUR); return 1.02 + 0.10 * u, .5, .5

def plate(name, f):
    """source plate (float BGR) for a drawing name at frame f, with the pat layer in G"""
    a = img(name)
    if name == "K11d" and f in LONE:
        L, al = lone(LONE[f]); a = a * (1 - al) + L * al
    if name.startswith(("G", "lift", "fade")) and f in PATS:
        L, al = pat(PATS[f]); a = a * (1 - al) + L * al
    return a

def view(src, z, cx, cy, extra=1.0):
    h, w = src.shape[:2]; cw, ch = w / z, h / z
    x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch)
    s = W / cw; M = np.float32([[s, 0, -x0 * s], [0, HH / ch, -y0 * HH / ch]])
    return cv2.warpAffine(src, M, (W, HH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)

def shot_index(f):
    for i in range(len(SHOTS) - 1, -1, -1):
        if f >= SHOTS[i][0]: return i
def render_shot(i, f):
    t = f / FPS; first, sid, camf = SHOTS[i]
    if i == 0:
        m = "M1" if MOUTH_M.get(f, False) else "M2"
        return np.ascontiguousarray(crane.frame(min(t, 2.6), m)[..., ::-1], dtype=np.float32)
    if i in (2, 4): st = G_face(f); z, cx, cy = g_cam(f)
    elif i == 1: st = [(1.0, "D1")]
    elif i == 3: st = [(1.0, "C1" if MOUTH_C.get(f, False) else "C2")]
    elif i == 5: st = state_at(f, OPEN, 0)
    elif i == 6: st = state_at(f, INS, 4)
    elif i == 7: st = state_at(f, WALK, 0)
    if camf: z, cx, cy = camf(t)
    if i == 7 and t > 21.6: z += 0.004 * (t - 21.6)            # the push has eased out; a hair of creep keeps it alive
    src = sum(w * plate(n, f) for w, n in st)
    return view(src, z, cx, cy)

def frame(f):
    i = shot_index(f); out = render_shot(i, f)
    xf = XF_IN.get(i, 0)
    if i > 0 and xf and f < SHOTS[i][0] + xf:
        a = (f - SHOTS[i][0] + 1) / (xf + 1); out = out * a + render_shot(i - 1, f) * (1 - a)
    t = f / FPS
    if t > 22.35: out = out * (1 - ease((t - 22.35) / 0.78))     # fade to night with the audio's end fade
    return out

def shot_table():
    rows = []
    for i, (f0, sid, _) in enumerate(SHOTS):
        f1 = SHOTS[i + 1][0] if i + 1 < len(SHOTS) else N
        rows.append(dict(shot=sid, start=round(f0 / FPS, 3), end=round(f1 / FPS, 3), xf_in=XF_IN.get(i, 0)))
    return dict(shots=rows, lift=LIFT, fade=FADE, open=OPEN, insert=INS, walk=WALK, lone={str(k): v for k, v in sorted(LONE.items())}, pats={str(k): v for k, v in sorted(PATS.items())},
                mouth_M=[k for k, v in sorted(MOUTH_M.items()) if v], mouth_C=[k for k, v in sorted(MOUTH_C.items()) if v],
                mouth_G=[k for k, v in sorted(MOUTH_G.items()) if v])

if __name__ == "__main__":
    R = f"{P}/render/s1-light"; os.makedirs(R, exist_ok=True)
    out = f"{R}/S1L-v2.mp4"
    json.dump(shot_table(), open(f"{R}/S1L-v2-shots.json", "w"), indent=1)
    only = [int(a) for a in sys.argv[1:]]
    if only:                                                    # debug: write single frames
        for f in only: cv2.imwrite(f"{R}/dbg_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", f"{P}/audio-s1-light/mix-S1-L2.wav", "-map", "0:v", "-map", "1:a",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k",
                           "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 100 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
