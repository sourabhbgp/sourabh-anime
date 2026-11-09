"""S1L-v3.1 = S1L-v3 (make_s1l3.py) with three fixes (coordinator, 2026-11-09):
1. the ending is the two-shot angle after he has gone: P-empty (P1 edited: him removed, the button in her hand), her eyes
   on the empty spot (Q-mid lids), the small smile gone (Q-sad mouth), two slow weak pats with the button (Q-lift, hard
   swaps, contacts on the lone pat sounds 23.30 / 24.40), a slow blink, the fade. Head locked (faces.py angle Q).
2. walk-out: 2-frame dissolve between the two walk drawings (he never shows twice), 4 frames as he clears the door.
3. hard cut from the empty doorway into the ending (no dissolve over two different pictures of her).
Run (repo root, after faces.py): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/make_s1l31.py
Out: render/s1-light/S1L-v3.1.mp4 (+ S1L-v3.1-shots.json)"""
import os, sys, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s1l3 as V
fr, FPS = V.fr, V.FPS

V.WALK = V.track([(0, f"{V.WK}/walk1_1.png", 0), (20.95, f"{V.WK}/walk2_2.png", 2), (21.62, f"{V.KP}/K-11d.png", 4)])
V.SHOTS[-1] = (fr(22.40), "11 Q two-shot, he has gone (her hand pats the empty sheet, button in it)", 0)

Q_EYES = V.track([(0, "Q-mid", 0), (24.95, "Q-mid", 0)] + [(24.95, "Q-closed", 2), (24.95 + 6 / FPS, "Q-mid", 2)])  # slow blink: 2 half, 4 closed, 2 half
Q_MOUTH = V.track([(0, "Q-sad", 0)])
LONE = [23.30, 24.40]
def q_hand(f):
    for c, lift in zip(LONE, (9, 8)):                     # slow weak pats: held lift, hard swaps, down on the sound
        if fr(c) - lift <= f < fr(c): return [(1.0, "Q-lift")]
    return [(1.0, "Q-base")]
_orig = V.render_shot
def render_shot(i, f):
    if i == 9:
        t = f / FPS; src = V.face_plate("Q", f, Q_EYES, Q_MOUTH, q_hand)
        z, cx, cy = V.cam(t, 22.40, 26.40, 1.00, 1.05, (.45, .5), (.45, .5))
        return V.view(src, z, cx, cy)
    return _orig(i, f)
V.render_shot = render_shot

if __name__ == "__main__":
    RD = f"{V.P}/render/s1-light"; out = f"{RD}/S1L-v3.1.mp4"
    only = [int(a) for a in sys.argv[1:]]
    if only:
        import cv2; os.makedirs(f"{H}/dbg", exist_ok=True)
        for f in only: cv2.imwrite(f"{H}/dbg/q{f:04d}.png", np.clip(V.frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    tb = V.shot_table(); tb.pop("k_seq", None); tb["pats_end"] = LONE; json.dump(tb, open(f"{RD}/S1L-v3.1-shots.json", "w"), indent=1)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{V.W}x{V.HH}", "-r", str(FPS), "-i", "-",
                           "-i", f"{V.P}/audio-s1-light/mix-S1-L3.wav", "-map", "0:v", "-map", "1:a",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k",
                           "-t", str(V.DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(V.N):
        ff.stdin.write(np.clip(V.frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
