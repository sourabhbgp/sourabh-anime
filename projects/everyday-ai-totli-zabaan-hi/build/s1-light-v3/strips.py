"""Face/hand strips from the render, frame by frame at full size: qa-v3/strip_<name>.png"""
import sys, subprocess, numpy as np, cv2, os
P = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../.."); RD = f"{P}/render/s1-light"
def frames(f0, f1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{RD}/" + os.environ.get("S1L_VID", "S1L-v3.mp4"), "-vf", f"select=between(n\\,{f0}\\,{f1 - 1})", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
def strip(name, f0, f1, box, per=8, scale=1.0):
    x0, y0, x1, y1 = box; fs = frames(f0, f1); t = []
    for i, a in enumerate(fs):
        c = cv2.resize(a[y0:y1, x0:x1], None, fx=scale, fy=scale).copy(); cv2.putText(c, str(f0 + i), (4, 20), 0, .6, (0, 255, 255), 2); t.append(c)
    while len(t) % per: t.append(np.zeros_like(t[0]))
    cv2.imwrite(f"{RD}/qa-v3/strip_{name}.png", np.vstack([np.hstack(t[i:i + per]) for i in range(0, len(t), per)]))
S = {"Dblink": (100, 110, (180, 450, 620, 830)), "Plift": (136, 164, (100, 420, 440, 760)), "Pmouth": (178, 230, (180, 560, 400, 760)),
     "Phand": (160, 236, (500, 1000, 900, 1400)), "Pdrain": (352, 382, (100, 420, 440, 760)), "H": (376, 436, (150, 400, 850, 1050)),
     "Dhurt": (434, 444, (180, 450, 620, 830)), "Cmouth": (272, 344, (380, 380, 760, 700)), "Walk": (624, 676, (0, 300, 1080, 1500)), "Qface": (660, 790, (100, 420, 440, 760)), "Qhand": (676, 744, (300, 950, 860, 1500)), "Hstartle": (374, 404, (0, 500, 1080, 1700)), "Tface": (738, 852, (250, 150, 750, 650)), "Thand": (738, 852, (500, 600, 1080, 1300)), "Door": (584, 680, (0, 0, 1080, 1920)), "Lower": (370, 410, (100, 420, 440, 760)), "Hhurt": (395, 440, (150, 400, 850, 1050)), "Bai": (208, 232, (180, 560, 400, 760))}
for n in (sys.argv[1:] or S):
    f0, f1, b = S[n]; strip(n, f0, f1, b, 8 if n not in ("H", "Hstartle", "Door", "Hhurt") else 6, 0.5 if n in ("H", "Hhurt") else (0.4 if n in ("Hstartle",) else (0.25 if n == "Door" else 1.0)))
