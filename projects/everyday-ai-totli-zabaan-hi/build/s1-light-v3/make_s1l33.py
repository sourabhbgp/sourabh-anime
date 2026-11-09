"""S1L-v3.3 = S1L-v3.2 (make_s1l32.py) without the flinch (Sourabh, 2026-11-09): no eye squeeze, no shoulder jolt.
After "...aa raha!" (12.55) she stays on the two-shot: the hope has drained (as before), then a soft natural blink takes
her eyes down (lids only, over the drained brows and mouth: half, 4 closed, half, then eyes down),
and the picture cuts on her lowered eyes (13.25) to the high close, already eyes down in the held hurt (S-H1 base,
head locked), blink at 14.10. Audio: audio-s1-light/mix-S1-L5.wav (L4 without the intake, rustle and creak).
Run (repo root, after faces.py): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/make_s1l33.py [--check | frames...]
Out: render/s1-light/S1L-v3.3.mp4 (+ S1L-v3.3-shots.json)"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s1l32 as Q32
V = Q32.V; fr, FPS, track, ease = V.fr, V.FPS, V.track, V.ease
DUR, N = Q32.DUR, Q32.N
AUDIO = f"{V.P}/audio-s1-light/mix-S1-L5.wav"
H_NEW = fr(13.25)
V.SHOTS[5] = (H_NEW, "7 H close (eyes down, held hurt, blink)", 0)
V.SHOTS[4] = (V.SHOTS[4][0], "6 P two-shot (hope drains, soft blink into eyes down)", V.SHOTS[4][2])
V.SHOTS[2] = (V.SHOTS[2][0], V.SHOTS[2][1], 0); V.SHOTS[6] = (V.SHOTS[6][0], V.SHOTS[6][1], 0)   # her face to her face: straight cuts (one 50/50 frame doubled her face)

# P lids layer over the drained face: drain eyes/brows + mouth stay, only the lids change
# soft natural blink: one half frame, 4 closed, one half frame (3-frame dissolves showed the iris through the lid)
P_LIDS = track([(0, "P-base", 0), (12.85, "P-closed", 1), (12.85 + 5 / FPS, "P-down", 1)])
_ML = {}
def lids_mask(k):
    if k not in _ML: _ML[k] = (cv2.imread(f"{V.MK}/{k}_lids.png", 0).astype(np.float32) / 255)[..., None]
    return _ML[k]
P_DUR2 = (fr(9.05) - fr(4.30)) + (H_NEW - fr(11.45))
def p_cam(f):
    k = (f - fr(4.30)) if f < fr(9.05) else (fr(9.05) - fr(4.30)) + (f - fr(11.45))
    u = ease(k / P_DUR2); return 1.00 + 0.08 * u, .45 + 0.02 * u, .47
V.p_cam = p_cam
H_EYES = track([(0, "H-base", 0)] + V.blink(14.10, "H-base", "H-closed"))

def p_second(f):
    src = V.face_plate("P", f, V.P_EYES, V.mouth_override("P", f, V.P_MOUTH_K, V.MOUTH_P, "P-ai"), V.p_hand)
    st = P_LIDS(f)
    if st != [(1.0, "P-base")]:
        lid = sum(w * V.plate(n) for w, n in st); M = lids_mask("P"); src = src * (1 - M) + lid * M
    return src

_orig = Q32.render_shot
def render_shot(i, f):
    t = f / FPS
    if i == 4:
        z, cx, cy = p_cam(f); return V.view(p_second(f), z, cx, cy)
    if i == 5:
        src = Q32.plate_channels("H", f, [("eyes", H_EYES)])
        z, cx, cy = V.cam(t, 13.25, 14.55, 1.02, 1.05, (.5, .46), (.5, .44)); return V.view(src, z, cx, cy)
    return _orig(i, f)
V.render_shot = render_shot; Q32.render_shot = render_shot

def frame(f):
    i = V.shot_index(f); out = render_shot(i, f); xf = V.SHOTS[i][2]
    if i > 0 and xf and f < V.SHOTS[i][0] + xf:
        a = (f - V.SHOTS[i][0] + 1) / (xf + 1); out = out * a + render_shot(i - 1, f) * (1 - a)
    t = f / FPS
    if t > 27.65: out = out * (1 - ease((t - 27.65) / 0.75))
    return out

def headlock():
    rep = {}
    base = V.plate("P-base"); allow = np.zeros(base.shape[:2], bool)
    for r in ("eyes", "mouth", "hand"): allow |= V.ind("P", r)[..., 0] > 0
    allow |= lids_mask("P")[..., 0] > 0
    rep["P(shot 6)"] = max(float(np.abs(p_second(f) - base).max(2)[~allow].max()) for f in range(V.SHOTS[4][0], H_NEW))
    base = V.plate("H-base"); allow = V.ind("H", "eyes")[..., 0] > 0
    rep["H"] = max(float(np.abs(Q32.plate_channels("H", f, [("eyes", H_EYES)]) - base).max(2)[~allow].max()) for f in range(H_NEW, V.SHOTS[6][0]))
    return rep

if __name__ == "__main__":
    RD = f"{V.P}/render/s1-light"; out = f"{RD}/S1L-v3.3.mp4"
    if "--check" in sys.argv: print(headlock()); sys.exit()
    only = [int(a) for a in sys.argv[1:]]
    if only:
        os.makedirs(f"{H}/dbg", exist_ok=True)
        for f in only: cv2.imwrite(f"{H}/dbg/v33_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    rows = []
    for i, (f0, sid, xf) in enumerate(V.SHOTS):
        f1 = V.SHOTS[i + 1][0] if i + 1 < len(V.SHOTS) else N
        rows.append(dict(shot=sid, start=round(f0 / FPS, 3), end=round(f1 / FPS, 3), xf_in=xf))
    json.dump(dict(audio="audio-s1-light/mix-S1-L5.wav", shots=rows, pats=dict(P=V.PATS, Q=[23.30], T=Q32.T_PATS),
                   blinks=[3.45, 4.66, 12.85, 14.10, 27.05], eyes_down_blink=[12.85, 13.12]),
              open(f"{RD}/S1L-v3.3-shots.json", "w"), indent=1)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{V.W}x{V.HH}", "-r", str(FPS), "-i", "-",
                           "-i", AUDIO, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
