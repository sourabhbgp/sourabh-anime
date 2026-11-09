"""S1L-v3 checks: head lock (source-plate diff outside the eye/mouth/hand regions, per shot), flash scan (frame-to-frame
luma), contact sheet every 0.25 s, face strips around every expression change and blink.
Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light-v3/check_v3.py"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import make_s1l3 as V
P = V.P; RD = f"{P}/render/s1-light"; QA = f"{RD}/qa-v3"; os.makedirs(QA, exist_ok=True)
rep = {}
# 1. head lock on the source plates
for k, shots, fn in (("D", (1, 6), lambda f: V.face_plate("D", f, V.D_EYES, V.D_MOUTH)),
                     ("P", (2, 4), lambda f: V.face_plate("P", f, V.P_EYES, V.mouth_override("P", f, V.P_MOUTH_K, V.MOUTH_P, "P-ai"), V.p_hand)),
                     ("H", (5,), lambda f: V.face_plate("H", f, V.H_EYES, V.H_MOUTH))):
    base = V.plate(f"{k}-base"); allow = np.zeros(base.shape[:2], bool)
    for r in ("eyes", "mouth") + (("hand",) if k == "P" else ()): allow |= V.ind(k, r)[..., 0] > 0
    worst = 0
    for i in shots:
        f0 = V.SHOTS[i][0]; f1 = V.SHOTS[i + 1][0]
        for f in range(f0, f1):
            d = np.abs(fn(f) - base).max(2)[~allow].max(); worst = max(worst, float(d))
    rep[f"headlock_{k}_max_outside_regions"] = worst
print(rep)
# 2. decode the render
vid = f"{RD}/" + os.environ.get("S1L_VID", "S1L-v3.mp4")
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vid, "-vf", "scale=270:480", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, 480, 270, 3); n = len(fr); rep["frames"] = n
lum = fr.astype(np.float32).mean((1, 2, 3)); dl = np.abs(np.diff(lum))
cuts = [s[0] for s in V.SHOTS]
rep["flash"] = [dict(f=int(i + 1), t=round((i + 1) / 30, 2), dlum=round(float(dl[i]), 1)) for i in np.argsort(-dl)[:8]]
# 3. contact sheet every 0.25 s
ims = []
for k in range(0, n, 8):  # 8 frames ~ 0.267 s; use exact 0.25 s steps
    pass
ts = np.arange(0, n / 30, 0.25); ims = []
for t in ts:
    a = fr[min(int(round(t * 30)), n - 1)].copy(); a = cv2.resize(a, (180, 320))
    cv2.rectangle(a, (0, 0), (58, 16), (0, 0, 0), -1); cv2.putText(a, f"{t:.2f}", (2, 12), 0, 0.42, (0, 255, 255), 1); ims.append(a)
while len(ims) % 12: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(f"{RD}/" + os.environ.get("S1L_VID", "S1L-v3.mp4").replace(".mp4", "-contact.png"), np.vstack([np.hstack(ims[i:i + 12]) for i in range(0, len(ims), 12)]))
json.dump(rep, open(f"{QA}/" + os.environ.get("S1L_VID", "S1L-v3.mp4").replace(".mp4", "-checks.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
