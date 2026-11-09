"""Reel eight, new Scene 4 "light", version S4L-v1 (board/s4-light/S4-PLAN-V2.md: 15 shots, 38.4 s).
Picture cut to the fixed audio audio-s4-light/mix-S4-L1.wav (timing-S4-L1.json). Style of build/s1-light/make_s1l2.py:
every frame = ONE source plate (941x1672) from prep_s4.py (base drawing + small registered region pastes: eyes, mouth, tear,
arm, hand, glass), then ONE whole-frame Lanczos resample to 1080x1920 that is both the upscale and the eased camera move
(scale/translate only, never a part of the image). Inside a shot the head is the base drawing's head in every frame.
Changes inside a shot are region-only plates: blinks 1-2-1 (half, closed x2, half), expression changes 6 to 10 frame
dissolves, in-between drawings on hard switches (2 to 3 frames each), mouths on hard switches from the syllable map.
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/make_s4l1.py [frames...]
Out: render/s4-light/S4L-v1.mp4 + S4L-v1-shots.json (+ dbg_NNNN.png when frames are given)"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); PR = f"{H}/prep"; BD = f"{P}/board/chatgpt/s4-light"
AUD = f"{P}/audio-s4-light/mix-S4-L1.wav"; TIM = json.load(open(f"{P}/audio-s4-light/timing-S4-L1.json"))
FPS, W, HH = 30, 1080, 1920; DUR = TIM["dur"]; N = int(round(DUR * FPS))
_I = {}
def img(name):
    if name not in _I:
        p = next(q for q in (f"{PR}/{name}.png", f"{BD}/v2/{name}.png", f"{BD}/{name}.png") if os.path.exists(q))
        a = cv2.imread(p)
        if a.shape[:2] != (1672, 941): a = cv2.resize(a, (941, 1672), interpolation=cv2.INTER_LANCZOS4)
        _I[name] = a.astype(np.float32)
    return _I[name]
def ease(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def fr(t): return int(round(t * FPS))
def cam(t0, t1, z0, z1, c0, c1):
    def f(t):
        u = ease((t - t0) / (t1 - t0)); return z0 + (z1 - z0) * u, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u
    return f
def view(src, z, cx, cy):
    h, w = src.shape[:2]; cw, ch = w / z, h / z
    x0 = min(max(cx * w - cw / 2, 0), w - cw); y0 = min(max(cy * h - ch / 2, 0), h - ch)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, HH / ch, -y0 * HH / ch]])
    return cv2.warpAffine(src, M, (W, HH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)

def timeline(events, default):
    """events: list of (frame, plate, dissolve_frames). Returns f -> [(w, plate)]"""
    ev = sorted(events)
    def at(f):
        cur, prev, k = default, None, None
        for i, (ff, pl, xf) in enumerate(ev):
            if f >= ff: prev, cur, k = cur, pl, i
        if k is not None:
            ff, pl, xf = ev[k]
            if xf and f < ff + xf:
                a = (f - ff + 1) / (xf + 1); return [(a, cur), (1 - a, prev)]
        return [(1.0, cur)]
    return at
def with_blinks(events, blinks, default):
    """events with 1-2-1 blink overlays (half, closed x2, half), then back to whatever the timeline held"""
    out = []; base = sorted(events)
    for f0, closed, half in blinks:
        before = [e for e in base if e[0] <= f0]; back = before[-1][1] if before else default
        out += [(f0, half, 0), (f0 + 1, closed, 0), (f0 + 3, half, 0), (f0 + 4, back, 0)]
    return sorted(base + out, key=lambda e: e[0])

A = TIM["anchors"]
# ---------------- shot 14 mouth map (frames, scene time; the peak file starts at 26.8 = frame 804), from the voice envelope
MOUTH = [(806, "B"), (808, "E"), (814, "PART"), (816, "REST"),
         (833, "B"), (835, "E"), (841, "PART"), (843, "REST"),
         (856, "B"), (858, "AI"), (866, "E"), (868, "PART"), (870, "REST"),
         (879, "B"), (881, "AI"), (888, "E"), (892, "PART"), (895, "REST"),
         (919, "B"), (921, "PART"), (923, "E"), (927, "B"), (928, "E"), (931, "B"), (933, "PART"), (936, "B"), (937, "E"), (940, "AI"), (945, "E"), (948, "PART"), (954, "REST"),
         (970, "B"), (978, "PART"), (980, "B"), (987, "PART"), (989, "B"), (993, "PART"), (995, "B"),
         (1001, "E"), (1007, "PART"), (1013, "REST"),
         (1030, "TA"), (1032, "AI"), (1038, "E"), (1041, "PART")]
def cry_plate_name(shape): return f"CRY_t_{shape}"

# ---------------- shots: (first frame, id, plate timeline f -> [(w, plate)], camera t -> (z, cx, cy))
S = {}
S[1] = (0, "1-2 tray day/night", timeline([(fr(0.7), "TP-NIGHT", 36)], "TP-DAY"), cam(0.0, 2.7, 1.00, 1.07, (.5, .55), (.5, .58)))
S[3] = (fr(2.5), "3 master", timeline(with_blinks([], [(fr(3.4), "N-MASTER_bl", "N-MASTER_half")], "N-MASTER"), "N-MASTER"), cam(2.3, 4.5, 1.10, 1.03, (.45, .5), (.5, .5)))
S[4] = (fr(4.3), "4 ceiling reach", timeline([(142, "REACH_c2", 0), (145, "REACH_c3", 0), (148, "REACH_b", 0)], "REACH-A"), cam(4.15, 5.4, 1.02, 1.07, (.48, .58), (.45, .6)))
S[5] = (fr(5.4), "5 overhead tip", timeline([(182, "TIP_c2", 0), (186, "TIP_b", 0)], "TIP-A2"), cam(5.4, 7.05, 1.00, 1.035, (.55, .4), (.55, .42)))
S[6] = (fr(6.9), "6 profile look", timeline(with_blinks([(fr(8.1), "LOOK_b", 8)], [(fr(7.6), "LOOK_bl", "LOOK_half")], "LOOK-A2"), "LOOK-A2"), cam(6.75, 9.3, 1.02, 1.30, (.4, .45), (.33, .42)))
S[7] = (fr(9.3), "7 jug over shoulder", timeline([], "JUG"), cam(9.3, 11.0, 1.00, 1.08, (.55, .45), (.62, .38)))
S[8] = (fr(10.8), "8 doorway POV", timeline([], "BELL-DOOR2"), cam(10.6, 12.2, 1.00, 1.05, (.5, .5), (.58, .48)))
S[9] = (fr(12.2), "9 bell hand", timeline([(fr(12.55), "BH_b", 2), (fr(13.03), "BELL-HAND-A", 2), (fr(13.6), "BH_c", 4)], "BELL-HAND-A"), cam(12.2, 14.1, 1.00, 1.03, (.45, .62), (.45, .6)))
S[10] = (fr(14.1), "10 plug tilt", timeline([], "PLUG"), cam(14.1, 15.85, 1.35, 1.35, (.5, .37), (.52, .63)))
S[11] = (fr(15.7), "11 strain", timeline(with_blinks([], [(fr(16.6), "STR_bl", "STR_half")], "STR"), "STR"), cam(15.55, 17.45, 1.00, 1.05, (.5, .45), (.48, .42)))
S[12] = (fr(17.3), "12 POV feet", timeline([(fr(17.42), "FEET-A", 6), (fr(17.92), "FEET-B", 8)], "FEET-B"), cam(17.15, 21.9, 1.00, 1.12, (.5, .5), (.62, .4)))
S[13] = (fr(22.1), "13 profile swallow", timeline([(668, "SWL_c1", 0), (671, "SWL_c2", 0), (674, "SWL_c3", 0), (677, "SWL_c4", 0),
                                                 (680, "SWL-A", 0), (fr(23.25), "SWL_after", 0)], "SWL_0"), cam(21.9, 24.7, 1.02, 1.08, (.35, .5), (.3, .46)))
cry_ev = [(fr(26.4), "CRY_t_B", 12)] + [(f, cry_plate_name(s), 0) for f, s in MOUTH] + [(fr(35.0), "CRY_t_half", 6), (fr(35.2), "CRY_t_closed", 6)]
cry_ev = with_blinks(cry_ev, [(fr(25.1), "CRY_bl", "CRY_half"), (905, "CRY_t_bl", "CRY_t_bl_half")], "CRY-A")
S[14] = (fr(24.5), "14 the cry (close)", timeline(cry_ev, "CRY-A"), cam(24.3, 36.6, 1.00, 1.04, (.42, .42), (.4, .38)))
S[15] = (fr(36.6), "15 end wide", timeline([], "END-WIDE"), cam(36.0, 38.4, 1.08, 1.02, (.5, .5), (.5, .5)))
ORDER = [1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
# transition INTO each shot: frames of crossfade centred on the cut (0 = hard cut)
XF = {3: 12, 4: 10, 5: 0, 6: 10, 7: 0, 8: 12, 9: 0, 10: 0, 11: 10, 12: 10, 13: 12, 14: 12, 15: 36}

def plate(name):
    if name.endswith("_half") and name in ("N-MASTER_half", "LOOK_half", "STR_half"):
        base = {"N-MASTER_half": ("N-MASTER", "N-MASTER_bl"), "LOOK_half": ("LOOK-A2", "LOOK_bl"), "STR_half": ("STR", "STR_bl")}[name]
        return 0.5 * img(base[0]) + 0.5 * img(base[1])
    return img(name)
def render_shot(k, f):
    f0, sid, tl, cm = S[k]; t = f / FPS
    st = tl(f); src = sum(w * plate(n) for w, n in st)
    z, cx, cy = cm(t); return view(src, z, cx, cy)
def shot_at(f):
    cur = ORDER[0]
    for k in ORDER:
        if f >= S[k][0]: cur = k
    return cur
def frame(f):
    k = shot_at(f); i = ORDER.index(k)
    nxt = ORDER[i + 1] if i + 1 < len(ORDER) else None
    if nxt and XF[nxt] and f >= S[nxt][0] - XF[nxt] // 2:          # inside the first half of the crossfade into the next shot
        k, i = nxt, i + 1
    xf = XF.get(k, 0)
    if i > 0 and xf and f < S[k][0] + (xf - xf // 2):
        a = (f - (S[k][0] - xf // 2) + 1) / (xf + 1)
        return render_shot(k, f) * a + render_shot(ORDER[i - 1], f) * (1 - a)
    return render_shot(k, f)

def shot_table():
    rows = []
    for i, k in enumerate(ORDER):
        f0 = S[k][0]; f1 = S[ORDER[i + 1]][0] if i + 1 < len(ORDER) else N
        tl = S[k][2]; plates = []
        for f in range(f0, f1):
            n = [p for w, p in tl(f) if w > 0.5][0] if any(w > 0.5 for w, p in tl(f)) else tl(f)[0][1]
            if not plates or plates[-1][1] != n: plates.append([round(f / FPS, 3), n])
        rows.append(dict(shot=S[k][1], start=round(f0 / FPS, 3), end=round(f1 / FPS, 3), xf_in=XF.get(k, 0), plates=plates))
    return dict(dur=DUR, frames=N, shots=rows, mouth=MOUTH)

if __name__ == "__main__":
    R = f"{P}/render/s4-light"; os.makedirs(R, exist_ok=True); out = f"{R}/S4L-v1.mp4"
    json.dump(shot_table(), open(f"{R}/S4L-v1-shots.json", "w"), indent=1)
    only = [int(a) for a in sys.argv[1:]]
    if only:
        for f in only: cv2.imwrite(f"{R}/dbg_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", AUD, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 100 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
