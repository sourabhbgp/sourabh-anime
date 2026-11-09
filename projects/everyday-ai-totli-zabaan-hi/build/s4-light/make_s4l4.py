"""Reel eight Scene 4 light, S4L-v4 = S4L-v3 (make_s4l3.py, imported) with one change (creator, 2026-11-09: the cry close is too static):
shot 14 gets one continuous camera move, never stopping: a little wide (1.00) as she starts trying to speak, a slow push that keeps
creeping in through the stutters, tightest (1.20, face centred, eyes about a third from the top) on "Be...ta" (33.95), then a gentle
pull back to about 1.10 as her eyes close and into the 10-frame dissolve. Zoom and centre are PCHIP curves through knots (continuous
speed, no start/stop); whole-frame move only. A light unsharp mask grows with the zoom (0 at 1.00, 0.30 at 1.20) so the upscale holds.
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/make_s4l4.py [frames...]"""
import os, sys, json, subprocess, numpy as np, cv2

def PchipInterpolator(x, y):
    """monotone cubic Hermite (Fritsch-Carlson), continuous speed, no overshoot (scipy is not in this venv)"""
    x = np.asarray(x, float); y = np.asarray(y, float); h = np.diff(x); d = np.diff(y) / h; n = len(x); mk = np.zeros(n)
    for i in range(1, n - 1):
        if d[i - 1] * d[i] > 0:
            w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; mk[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    mk[0], mk[-1] = d[0] * 0.5, d[-1] * 0.5
    def f(t):
        i = int(np.clip(np.searchsorted(x, t) - 1, 0, n - 2)); u = (t - x[i]) / h[i]
        return (2*u**3 - 3*u**2 + 1) * y[i] + (u**3 - 2*u**2 + u) * h[i] * mk[i] + (-2*u**3 + 3*u**2) * y[i + 1] + (u**3 - u**2) * h[i] * mk[i + 1]
    return f
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s4l3 as v3
m, v2 = v3.m, v3.v2
P, FPS, W, HH, N = m.P, m.FPS, m.W, m.HH, m.N
KT = [24.2, 26.8, 30.0, 33.95, 35.3, 36.75]
ZK = PchipInterpolator(KT, [1.00, 1.025, 1.085, 1.20, 1.165, 1.10])
CX = PchipInterpolator(KT, [.50, .505, .515, .53, .53, .525])
CY = PchipInterpolator(KT, [.50, .50, .505, .51, .51, .505])
def cry_cam(t):
    t = min(max(t, KT[0]), KT[-1]); return float(ZK(t)), float(CX(t)), float(CY(t))
v2.CRY_CAM = cry_cam
_rs = m.render_shot
def render_shot(k, f):
    out = _rs(k, f)
    if k == 14:
        z = cry_cam(f / FPS)[0]; a = 0.30 * max(0.0, (z - 1.0) / 0.20)
        if a > 0.005: out = out + a * (out - cv2.GaussianBlur(out, (0, 0), 1.2))
    return out
m.render_shot = render_shot
frame = v3.frame

if __name__ == "__main__":
    R = f"{P}/render/s4-light"; out = f"{R}/S4L-v4.mp4"
    d = v2.shot_table(); d["cry_camera"] = {"knots_s": KT, "zoom": [1.00, 1.025, 1.085, 1.20, 1.165, 1.10], "interp": "pchip"}
    json.dump(d, open(f"{R}/S4L-v4-shots.json", "w"), indent=1)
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
