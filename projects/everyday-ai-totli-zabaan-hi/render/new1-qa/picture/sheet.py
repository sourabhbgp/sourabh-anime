"""QA contact sheet: sheet.py OUT f0 f1 step cols width [crop=w:h:x:y] [gamma]
Frames f0..f1 inclusive (film frame numbers, 30 fps), labelled with frame and time."""
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont

F = "/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-totli-zabaan-hi/render/film-NEW1.mp4"
out, f0, f1, step, cols, width = sys.argv[1], *map(int, sys.argv[2:7])
crop = sys.argv[7] if len(sys.argv) > 7 and sys.argv[7] != "-" else None
gamma = float(sys.argv[8]) if len(sys.argv) > 8 else 1.0
frames = list(range(f0, f1 + 1, step))
vf = f"select='between(n\\,{f0}\\,{f1})*not(mod(n-{f0}\\,{step}))'"
if crop:
    vf += f",crop={crop}"
cw, ch = (1080, 1920) if not crop else tuple(map(int, crop.split(":")[:2]))
h = round(width * ch / cw)
vf += f",scale={width}:{h}"
if gamma != 1.0:
    vf += f",eq=gamma={gamma}"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", F, "-vf", vf, "-vsync", "0", "-f", "rawvideo",
                      "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
n = len(raw) // (width * h * 3)
arr = np.frombuffer(raw[: n * width * h * 3], np.uint8).reshape(n, h, width, 3)
rows = (n + cols - 1) // cols
sheet = Image.new("RGB", (cols * width, rows * h), (40, 40, 40))
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", max(14, width // 14))
except Exception:
    font = ImageFont.load_default()
for i in range(n):
    x, y = (i % cols) * width, (i // cols) * h
    sheet.paste(Image.fromarray(arr[i]), (x, y))
    fr = frames[i] if i < len(frames) else -1
    d.rectangle([x, y, x + width * 0.62, y + width // 11], fill=(0, 0, 0))
    d.text((x + 3, y + 1), f"{fr} {fr/30:.2f}s", fill=(255, 255, 0), font=font)
sheet.save(out, quality=88)
print(out, n, "frames", sheet.size)
