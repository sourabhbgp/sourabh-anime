#!/usr/bin/env python3
"""sheets: 1 s of each changed shot from the renders (6 frames, 0.2 s apart), crop on the effect + a full frame
-> render/motion/<sid>-<shot>.jpg.   python3 new/derived/motion/sheets.py"""
import os, subprocess
from PIL import Image, ImageDraw
COPY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
OUT = os.path.join(COPY, "render/motion"); TMP = os.path.join(OUT, "frames"); os.makedirs(TMP, exist_ok=True)
JOBS = [  # sid, shot, t0 (scene s), crop box (frame px)
 ("hook-c", "a-call", 0.6, (0, 450, 600, 1000)), ("hook-c", "b-hurt", 3.0, (0, 450, 600, 1000)),
 ("hook-c", "c-grip", 4.6, (1200, 120, 1920, 760)), ("hook-c", "d-open", 6.4, (1200, 120, 1920, 760)),
 ("hook-c", "f-still", 9.6, (1300, 380, 1700, 680)), ("hook-c", "rewind", 11.4, (0, 0, 1920, 1080)),
 ("b-s5", "a-call", 0.4, (0, 450, 600, 1000)), ("b-s5", "c-call", 4.0, (0, 450, 600, 1000)),
 ("b-s5", "g-spoon", 11.0, (1300, 420, 1650, 700)), ("b-s5", "j-cover", 14.6, (1150, 560, 1750, 960)),
 ("b-s5", "d-angry", 5.6, (1100, 200, 1920, 900)), ("b-s5", "k-door", 17.0, (1000, 200, 1920, 1080)),
 ("s1", "a-calendar", 0.6, (300, 60, 1300, 1000)), ("s1", "b-wide", 3.2, (1100, 200, 1920, 900)),
 ("s1", "d-beta", 10.4, (1200, 80, 1920, 960)),
 ("s3", "d-wave", 5.5, (1100, 200, 1800, 1080)), ("s3", "e-hands", 6.75, (800, 0, 1920, 450)),
 ("s3", "f-hurt", 7.6, (900, 150, 1750, 1000)),
 ("b-s7", "a-game", 0.0, (900, 150, 1700, 900)), ("b-s7", "c-freeze", 3.2, (1100, 100, 1920, 900)),
]
for sid, shot, t0, box in JOBS:
    fr = []
    for k in range(6):
        p = os.path.join(TMP, f"{sid}-{shot}-{k}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0 + k * 0.2:.3f}", "-i", os.path.join(COPY, f"render/{sid}-wide.mp4"),
                        "-frames:v", "1", p], check=True)
        fr.append(Image.open(p).convert("RGB"))
    x0, y0, x1, y1 = box; h = 330; w = int((x1 - x0) * h / (y1 - y0))
    full = fr[0].resize((587, 330))
    sheet = Image.new("RGB", (587 + 6 * w, h)); sheet.paste(full, (0, 0))
    ImageDraw.Draw(sheet).rectangle([x0 * 587 / 1920, y0 * 330 / 1080, x1 * 587 / 1920, y1 * 330 / 1080], outline=(0, 255, 255), width=2)
    for k, f in enumerate(fr):
        sheet.paste(f.crop(box).resize((w, h)), (587 + k * w, 0))
        ImageDraw.Draw(sheet).text((587 + k * w + 4, 4), f"{t0 + k * 0.2:.1f}s", fill=(255, 255, 0))
    ImageDraw.Draw(sheet).text((4, 4), f"{sid} {shot}", fill=(255, 255, 0))
    sheet.save(os.path.join(OUT, f"{sid}-{shot}.jpg"), quality=88)
    print(sid, shot)
