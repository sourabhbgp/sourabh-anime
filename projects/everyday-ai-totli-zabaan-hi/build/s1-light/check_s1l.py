"""S1L checks (argument: v1 or v2). Run (repo root): ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s1-light/check_s1l.py
Out in render/s1-light/: S1L-v1-contact.png (every 0.25 s, bottom-20% line), qa/joins.png, qa/mouth-*.png, qa/hand.png,
qa/ib-*.png (in-between strips at full size around the head), qa/checks.json (numbers)."""
import os, sys, json, subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); R = f"{P}/render/s1-light"; Q = f"{R}/qa"
VER = sys.argv[1] if len(sys.argv) > 1 else "v1"; Q = f"{R}/qa" if VER == "v1" else f"{R}/qa-{VER}"
os.makedirs(Q, exist_ok=True); V = f"{R}/S1L-{VER}.mp4"; FPS = 30
S = json.load(open(f"{R}/S1L-{VER}-shots.json"))
def frames():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, 1920, 1080, 3)
F = frames(); N = len(F); rep = {"frames": N}
rep["ffprobe"] = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,sample_rate,channels,bit_rate:format=duration",
                                 "-of", "compact", V], capture_output=True, text=True).stdout.strip().split("\n")
try: FONT = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 22)
except Exception: FONT = ImageFont.load_default()
def label(a, txt):
    im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 8 + 12 * len(txt), 28), fill=(0, 0, 0)); d.text((4, 2), txt, fill=(255, 255, 0), font=FONT)
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
# contact sheet every 0.25 s
th = []
for k in range(0, int(N / FPS / 0.25) + 1):
    f = min(int(round(k * 0.25 * FPS)), N - 1); a = cv2.resize(F[f], (180, 320), interpolation=cv2.INTER_AREA)
    a = a.copy(); cv2.line(a, (0, 256), (180, 256), (0, 0, 255), 1); th.append(label(a, f"{f / FPS:.2f}"))
while len(th) % 12: th.append(np.zeros_like(th[0]))
cv2.imwrite(f"{R}/S1L-{VER}-contact.png", np.vstack([np.hstack(th[i:i + 12]) for i in range(0, len(th), 12)]))
# joins: 3 frames before and 4 after every shot start
rows = []
for s in S["shots"][1:]:
    f0 = int(round(s["start"] * FPS)); rows.append(np.hstack([label(cv2.resize(F[f], (216, 384), interpolation=cv2.INTER_AREA), f"{f}") for f in range(f0 - 3, f0 + 4)]))
cv2.imwrite(f"{Q}/joins.png", np.vstack(rows))
# frame to frame change (mean abs diff on a small copy): every big jump must sit on a planned cut
sm = np.stack([cv2.resize(a, (108, 192), interpolation=cv2.INTER_AREA).astype(np.float32) for a in F])
d = np.abs(np.diff(sm, axis=0)).mean((1, 2, 3)); cuts = {int(round(s["start"] * FPS)) for s in S["shots"][1:]}
rep["frame_diff_top"] = [(int(i + 1), round(float(d[i]), 2), (i + 1) in cuts) for i in np.argsort(-d)[:15]]
# flash frames: luma of f differs from both neighbours in the same direction by much more than they differ
y = sm.mean((1, 2, 3)); fl = []
for i in range(1, N - 1):
    a, b, c = y[i - 1], y[i], y[i + 1]
    if abs(b - a) > 6 and abs(b - c) > 6 and np.sign(b - a) == np.sign(b - c) and abs(a - c) < 3: fl.append((i, round(float(a), 1), round(float(b), 1)))
rep["flash_frames"] = fl
rep["flicker_scan"] = subprocess.run([sys.executable, f"{P}/../../scripts/flicker_scan.py", V], capture_output=True, text=True).stdout.strip()
# mouth strips (crop of the speaker's mouth area on the output frames, every frame of a talking stretch)
def strip(name, f0, f1, box, step=1):
    x0, y0, x1, y1 = box; cs = [label(cv2.resize(F[f][y0:y1, x0:x1], (150, 150)), f"{f}") for f in range(f0, f1, step)]
    rows = [np.hstack(cs[i:i + 16] + [np.zeros_like(cs[0])] * (16 - len(cs[i:i + 16]))) for i in range(0, len(cs), 16)]
    cv2.imwrite(f"{Q}/{name}.png", np.vstack(rows))
strip("mouth-M", 54, 78, (560, 460, 760, 660))
strip("mouth-C", 219, 297, (600, 560, 800, 760))
strip("mouth-G", int(S["lift"][-1][0]) - 4, 219, (380, 520, 640, 780))
strip("ib-lift", int(S["lift"][0][0]) - 2, int(S["lift"][-1][0]) + 4, (0, 0, 1000, 1000))
strip("ib-fade", 296, 327, (0, 0, 1000, 1000))
strip("ib-open", 326, 380, (0, 0, 1080, 1100))
if "lone" in S: strip("walk", int(16.6 * FPS) - 2, int(19.2 * FPS), (300, 200, 1080, 1300)); strip("lone", int(19.3 * FPS), int(21.3 * FPS), (450, 1300, 1080, 1920))
strip("hand", int(S["lift"][0][0]) - 2, 219, (380, 1150, 1080, 1850))
# background steadiness inside the G and H shots: frame diff over the room only (outside the face box and the hand),
# after undoing nothing (the camera moves slowly; a jump would show as a spike against the neighbours)
def room_steady(f0, f1, *boxes):
    v = []
    for f in range(f0 + 1, f1):
        a = F[f].astype(np.float32); b = F[f - 1].astype(np.float32); m = np.ones(a.shape[:2], bool)
        for x0, y0, x1, y1 in boxes: m[y0:y1, x0:x1] = False
        v.append(round(float(np.abs(a - b)[m].mean()), 2))
    return dict(max=max(v), median=float(np.median(v)), at=int(f0 + 1 + int(np.argmax(v))))
rep["room_steady_G4"] = room_steady(int(S["lift"][0][0]) + 3, int(7.30 * FPS), (0, 0, 1000, 1000), (330, 1000, 1080, 1650))
rep["room_steady_G6"] = room_steady(int(9.70 * FPS) + 4, 325, (0, 0, 1000, 1000), (330, 1000, 1080, 1650))
rep["room_steady_H"] = room_steady(327, 388, (0, 0, 760, 1920), (760, 520, 1080, 1920))   # lamp + headrail corner only
json.dump(rep, open(f"{Q}/checks.json", "w"), indent=1)
for k, v in rep.items(): print(k, v)
