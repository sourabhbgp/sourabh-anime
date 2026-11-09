"""Reel eight Scene 4 light, S4L-v5 = S4L-v3 (make_s4l3.py, imported) with the director's Option 2 for the cry close
(board/s4-light/DIRECTOR-CRY-MOVE.md): the composed CRY2 plate (941x1672, head locked, eyes/mouth/tears as before) is pasted into the
wider outpainted canvas (prep_cry2_wide.py: 1317x2341, original pixels at offset 188,334, alpha 1 over every patch), and the camera
follows the director's move exactly (DIRECTOR-CRY-MOVE-2.md): log-space push 1.00 -> 1.40 from 24.35 to 34.4 (smoothstep of u^1.35,
centre drifting 42 px right and 20 px down), held still through "..ta" (34.4 to 35.0), pull back to 1.15 from 35.0 to 36.9 through
the dissolve. No door insert. At 1.40 the crop is 941 canvas px = the old CRY2 framing (1.15x upscale), no sharpening. v4 stays.
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/make_s4l5.py [frames...]"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s4l3 as v3
m, v2 = v3.m, v3.v2
P, FPS, W, HH, N = m.P, m.FPS, m.W, m.HH, m.N
def hermite(x, y):
    """monotone cubic Hermite (Fritsch-Carlson): continuous speed, no overshoot"""
    x = np.asarray(x, float); y = np.asarray(y, float); h = np.diff(x); d = np.diff(y) / h; n = len(x); mk = np.zeros(n)
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; mk[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    mk[0], mk[-1] = d[0] * 0.5, d[-1] * 0.5
    def f(t):
        t = min(max(t, x[0]), x[-1]); i = int(np.clip(np.searchsorted(x, t) - 1, 0, n - 2)); u = (t - x[i]) / h[i]
        return (2*u**3 - 3*u**2 + 1) * y[i] + (u**3 - 2*u**2 + u) * h[i] * mk[i] + (-2*u**3 + 3*u**2) * y[i + 1] + (u**3 - u**2) * h[i] * mk[i + 1]
    return f
# camera: board/s4-light/DIRECTOR-CRY-MOVE-2.md, exactly (S4 local times; Z on the whole canvas; centre in canvas px)
CWp, CHp = 1317.0, 2341.0
def sstep(v): v = min(max(v, 0.0), 1.0); return v * v * (3 - 2 * v)
def cry_cam(t):
    if t <= 34.4:                                                            # push 24.35 -> 34.4, log space
        u = min(max((t - 24.35) / 10.05, 0.0), 1.0); p = sstep(u ** 1.35)
        z = float(np.exp(np.log(1.40) * p)); cx, cy = 658.5 + 41.5 * p, 1170.5 + 19.5 * p
    elif t <= 35.0:                                                          # hold through "..ta"
        z, cx, cy = 1.40, 700.0, 1190.0
    else:                                                                    # pull back 35.0 -> 36.9, through the dissolve
        p = sstep((t - 35.0) / 1.9); z = float(np.exp(np.log(1.40) + (np.log(1.15) - np.log(1.40)) * p))
        cx, cy = 700 + (670 - 700) * p, 1190 + (1180 - 1190) * p
    return z, cx / CWp, cy / CHp
KT = [24.35, 34.4, 35.0, 36.9]
CAN = cv2.imread(f"{H}/prep/CRY2-CANVAS.png").astype(np.float32)
PA = cv2.imread(f"{H}/prep/masks/C2_paste.png", 0).astype(np.float32)[..., None] / 255
OX, OY = json.load(open(f"{H}/prep/cry2_wide.json"))["offset"]
def cry_canvas(f):
    c = CAN.copy(); sub = c[OY:OY + 1672, OX:OX + 941]
    c[OY:OY + 1672, OX:OX + 941] = sub * (1 - PA) + v2.cry2_plate(f) * PA
    return c
_rs = m.render_shot
def render_shot(k, f):
    if k == 14:
        z, cx, cy = cry_cam(f / FPS); return m.view(cry_canvas(f), z, cx, cy)
    return _rs(k, f)
m.render_shot = render_shot
frame = v3.frame

if __name__ == "__main__":
    R = f"{P}/render/s4-light"; out = f"{R}/S4L-v5.mp4"
    d = v2.shot_table(); d["cry_camera"] = {"canvas": "prep/CRY2-CANVAS.png 1317x2341", "spec": "board/s4-light/DIRECTOR-CRY-MOVE-2.md", "push": [24.35, 34.4, 1.00, 1.40], "hold": [34.4, 35.0], "pull": [35.0, 36.9, 1.40, 1.15]}
    json.dump(d, open(f"{R}/S4L-v5-shots.json", "w"), indent=1)
    only = [int(a) for a in sys.argv[1:]]
    if only:
        for f in only: cv2.imwrite(f"{R}/dbg_{f:04d}.png", np.clip(frame(f), 0, 255).astype(np.uint8))
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{HH}", "-r", str(FPS), "-i", "-",
                           "-i", v3.AUD, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "320k", "-t", str(m.DUR), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(N):
        ff.stdin.write(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8).tobytes())
        if f % 200 == 0: print(f, flush=True)
    ff.stdin.close(); ff.wait(); print(out)
