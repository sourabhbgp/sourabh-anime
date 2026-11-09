"""S1L-v3.4 = S1L-v3.3 (make_s1l33.py), picture fixes from the full-film picture QA (render/new1-qa/PICTURE-QA.md):
1. (critical, issue 2) over-her-shoulder door shot (19.55-22.40): re-framed so her hand and the call button are out of
   frame (the plate shows the button in her RIGHT hand; she holds it in her LEFT everywhere else, and it sat in the
   caption zone). Crop y <= 1230 of the 941x1672 plate (the hand starts at y 1290): her hair edge at the left, the room,
   him at the door. Push 1.36 -> 1.42, straight cut in from the insert, a light unsharp mask on this shot only (upscale about 1.6x).
2. (minor, issue 13) her mouth opens on her first "bai" (7.14) 5 frames earlier (frame 216, was 221).
Same timing; audio still mix-S1-L5.wav (the assembler swaps in L6).
Run (repo root, after faces.py): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/make_s1l34.py [frames...]
Out: render/s1-light/S1L-v3.4.mp4 (+ S1L-v3.4-shots.json)"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s1l33 as Q33
V = Q33.V; fr, FPS, ease = V.fr, V.FPS, V.ease
DUR, N, AUDIO = Q33.DUR, Q33.N, Q33.AUDIO

for f in range(216, 221): V.MOUTH_P[f] = True          # first "bai" (voice 7.14 = frame 214): open from 216

Y_MAX = 1230                                             # bottom of the crop: above her hand (y 1290+)
def door_cam(t):
    u = ease((t - 19.55) / (22.40 - 19.55))
    z = 1.36 + 0.06 * u; ch, cw = 1672 / z, 941 / z
    x0 = 185 + 40 * u; return z, (x0 + cw / 2) / 941, (Y_MAX - ch / 2) / 1672
def sharpen(a, amt=0.35, sig=1.2):
    return a + amt * (a - cv2.GaussianBlur(a, (0, 0), sig))

V.SHOTS[8] = (V.SHOTS[8][0], V.SHOTS[8][1], 0)   # straight cut on his hand leaving (the 4-frame dissolve laid her hand over him)
_orig = Q33.render_shot
def render_shot(i, f):
    if i == 8:
        t = f / FPS; src = sum(w * V.img(n) for w, n in V.WALK(f)); z, cx, cy = door_cam(t)
        return sharpen(V.view(src, z, cx, cy))
    return _orig(i, f)
V.render_shot = render_shot; Q33.render_shot = render_shot; Q33.Q32.render_shot = render_shot

def frame(f):
    i = V.shot_index(f); out = render_shot(i, f); xf = V.SHOTS[i][2]
    if i > 0 and xf and f < V.SHOTS[i][0] + xf:
        a = (f - V.SHOTS[i][0] + 1) / (xf + 1); out = out * a + render_shot(i - 1, f) * (1 - a)
    t = f / FPS
    if t > 27.65: out = out * (1 - ease((t - 27.65) / 0.75))
    return out

if __name__ == "__main__":
    RD = f"{V.P}/render/s1-light"; out = f"{RD}/S1L-v3.4.mp4"
    only = [int(a) for a in sys.argv[1:]]
    if only:
        os.makedirs(f"{H}/dbg", exist_ok=True)
        for f in only: cv2.imwrite(f"{H}/dbg/v34_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    d = json.load(open(f"{RD}/S1L-v3.3-shots.json")); d["shots"][8]["shot"] = "10 F over her shoulder, re-framed: hand and button out of frame (crop y <= 1230, push 1.36-1.42)"
    d["fixes_v3.4"] = ["door shot re-framed (no hand, no button)", "first 'bai' mouth opens at frame 216 (was 221)"]
    json.dump(d, open(f"{RD}/S1L-v3.4-shots.json", "w"), indent=1)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{V.W}x{V.HH}", "-r", str(FPS), "-i", "-",
                           "-i", AUDIO, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
