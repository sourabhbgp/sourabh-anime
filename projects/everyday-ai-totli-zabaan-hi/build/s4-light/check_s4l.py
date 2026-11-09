"""QA for render/s4-light/S4L-v1.mp4: contact sheet every 0.25 s, flash scan (luma and frame-to-frame change outside the
planned cuts and dissolves), mouth strip across the cry (every frame, face crop at full size), every join (4 frames either side),
head lock on the composed plates (prep.json outside-mask diff) and stream facts.
Run: ~/Desktop/blender-experiments/.venv/bin/python projects/everyday-ai-totli-zabaan-hi/build/s4-light/check_s4l.py [version]"""
import os, sys, json, subprocess, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{H}/../.."); R = f"{P}/render/s4-light"
V = sys.argv[1] if len(sys.argv) > 1 else "S4L-v1"; MP4 = f"{R}/{V}.mp4"; Q = f"{R}/qa-{V}"; os.makedirs(Q, exist_ok=True)
shots = json.load(open(f"{R}/{V}-shots.json"))
W, HH = 1080, 1920
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", MP4, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, HH, W, 3); n = len(F); fps = 30
rep = dict(version=V, frames=n, seconds=round(n / fps, 3))
pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,bit_rate,sample_rate,channels:format=duration", "-of", "json", MP4], capture_output=True, text=True).stdout
rep["probe"] = json.loads(pr)
# contact sheet every 0.25 s
idx = list(range(0, n, int(fps * 0.25))); tiles = []
for i in idx:
    a = cv2.resize(F[i], (180, 320)); cv2.putText(a, f"{i / fps:.2f}", (4, 16), 0, 0.5, (255, 255, 255), 2); tiles.append(a)
cols = 12
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
sheet = np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)])
cv2.imwrite(f"{R}/{V}-contact.jpg", sheet, [cv2.IMWRITE_JPEG_QUALITY, 88])
# flash scan
sm = [cv2.resize(f, (135, 240), interpolation=cv2.INTER_AREA).astype(np.float32) for f in F]
luma = np.array([s.mean() for s in sm]); d = np.array([0] + [np.abs(sm[i] - sm[i - 1]).mean() for i in range(1, n)])
cut_frames = set()
for s in shots["shots"]:
    f0 = int(round(s["start"] * fps)); x = s["xf_in"]
    for k in range(f0 - x // 2 - 1, f0 + x - x // 2 + 2): cut_frames.add(k)
    for t, _ in s["plates"]:
        if isinstance(t, str): continue                      # v2 cry: described, not a plate list (whole shot is checked below)
        fp = int(round(t * fps))
        for k in range(fp - 1, fp + 14): cut_frames.add(k)
flags = [(i, round(float(d[i]), 2), round(float(luma[i] - luma[i - 1]), 2)) for i in range(1, n) if d[i] > 6 and i not in cut_frames]
rep["flash_flags"] = flags; rep["max_change_outside_events"] = round(float(max([d[i] for i in range(1, n) if i not in cut_frames] or [0])), 2)
rep["luma_min_max"] = [round(float(luma.min()), 1), round(float(luma.max()), 1)]
rep["black_frames"] = [i for i in range(n) if luma[i] < 8]
rep["frozen_runs_over_1s"] = []
run = 0
for i in range(1, n):
    run = run + 1 if d[i] < 0.02 else 0
    if run == 30: rep["frozen_runs_over_1s"].append(round(i / fps, 2))
# joins: 4 frames either side of every shot start
rows = []
for s in shots["shots"][1:]:
    f0 = int(round(s["start"] * fps)); fs = [max(0, min(n - 1, f0 + k)) for k in (-6, -3, -1, 0, 1, 3, 6)]
    row = np.hstack([cv2.resize(F[f], (180, 320)) for f in fs]); cv2.putText(row, f"{s['shot']} @ {s['start']}", (4, 16), 0, 0.5, (255, 255, 255), 2); rows.append(row)
cv2.imwrite(f"{Q}/joins.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
# mouth strip across the cry (24.5 to 36.6): face crop at full render size, every frame
cry = next(s for s in shots["shots"] if s["shot"].startswith("14"))
a, b = int(cry["start"] * fps), int(cry["end"] * fps); crops = []
for i in range(a, b):
    y0_, x0_ = (700, 300) if V == "S4L-v1" else (560, 300)
    c = F[i][y0_:y0_ + 520, x0_:x0_ + 520].copy(); cv2.putText(c, f"{i} {i / fps:.2f}", (4, 18), 0, 0.55, (255, 255, 255), 2); crops.append(cv2.resize(c, (208, 208)))
for part in range(0, len(crops), 120):
    blk = crops[part:part + 120]
    while len(blk) % 12: blk.append(np.zeros_like(crops[0]))
    cv2.imwrite(f"{Q}/mouth-{part // 120 + 1}.jpg", np.vstack([np.hstack(blk[i:i + 12]) for i in range(0, len(blk), 12)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
pj = json.load(open(f"{H}/prep/prep.json")); rep["plates_outside_mask_maxdiff"] = pj["outside_mask_maxdiff"]
rep["head_lock_ok"] = all(v == 0 for v in pj["outside_mask_maxdiff"].values())
json.dump(rep, open(f"{Q}/qa.json", "w"), indent=1)
print(json.dumps({k: v for k, v in rep.items() if k not in ("probe", "plates_outside_mask_maxdiff")}, indent=0))
