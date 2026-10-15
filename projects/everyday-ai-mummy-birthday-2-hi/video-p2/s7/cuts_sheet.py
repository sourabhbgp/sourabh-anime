# Contact sheet of the S7 render: one frame per shot (0.15 s after its cut) plus one frame just after every hard swap,
# labelled. .venv-parler python video-p2/s7/cuts_sheet.py render/s7-v3.mp4 snap/v3-cuts-sheet.jpg  (paths from video-p2/s7)
import subprocess, sys, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
src, out = HERE / sys.argv[1], HERE / sys.argv[2]
sys.path.insert(0, str(HERE)); import make_s7 as m
pts = []
for s in m.SHOTS:
    pts.append((s[2] + 0.15, f"{s[0]} {s[2]:.2f} {s[1].split('/')[-1]}"))
    for pose, a, b, _ in s[8]:
        pts.append((b + 0.12, f"  {s[0]} -> {pose.split('/')[-1]} {a:.2f}"))
W, H = 270, 480; cols = 8; rows = (len(pts) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 24)), "white"); d = ImageDraw.Draw(sheet)
tmp = HERE / "snap/_f.png"
for i, (t, lab) in enumerate(pts):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", str(tmp)], check=True)
    im = Image.open(tmp).convert("RGB").resize((W, H)); x, y = (i % cols) * W, (i // cols) * (H + 24)
    sheet.paste(im, (x, y + 24)); d.text((x + 4, y + 6), f"{t:.2f} {lab}", fill="black")
tmp.unlink(); sheet.save(out, quality=88); print(out, len(pts), "frames")
