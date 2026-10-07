# S5 v3 contact sheet: one frame per shot (0.15 s in), mid-shot for shots over 2 s, and every hard swap (+0.12 s).
#   .venv-parler/bin/python video-p2/s5/cuts_sheet_v3.py render/s5-v3.mp4 snap/v3-sheet.jpg     (paths from video-p2/s5)
import json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parent
src, out = HERE / sys.argv[1], HERE / sys.argv[2]
T = json.loads(subprocess.run(["python3", str(HERE / "make_s5v3.py"), "--times"], capture_output=True, text=True, check=True, cwd=HERE.parents[1]).stdout)
pts = []
for s, a in sorted(T["start"].items(), key=lambda kv: kv[1]):
    b = T["end"][s]; pts.append((a + 0.15, s))
    if b - a > 2.0: pts.append(((a + b) / 2, f"{s} mid"))
pts += [(0.50 + 0.12, "hp lift"), (1.00 + 0.12, "hp on"), (17.00 + 0.12, "da + heart"), (18.30 + 0.12, "db + Mummy"), (18.70 + 0.12, "db + lettering"), (T["dur"] - 0.1, "end")]
pts.sort()
W, H, cols = 270, 480, 6; rows = (len(pts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 24)), "white"); d = ImageDraw.Draw(sheet); tmp = HERE / "snap/_f.png"
for i, (t, lab) in enumerate(pts):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 24)
    sheet.paste(im, (x, y + 24)); d.text((x + 4, y + 6), f"{t:.2f} {lab}", fill="black")
tmp.unlink(); sheet.save(out, quality=88); print(out, len(pts), "frames")
