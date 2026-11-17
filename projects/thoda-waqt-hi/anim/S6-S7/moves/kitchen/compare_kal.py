"""kalign compare: left = S6S7-v2.mp4 (the film as Sourabh saw it), right = the new kitchen drawings (frames/ + chart.json,
no builder flame/steam layers), scene t 9.0-12.6, v2's own sound, 3 passes -> compare-kitchen.mp4 (1080x960) + -phone."""
import json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent; S67 = HERE.parents[1]
V2 = S67 / "S6S7-v2.mp4"; A, B, LEAD, FPS = 9.0, 12.6, 0.35, 24
ch = json.loads((HERE / "frames" / "chart.json").read_text())["drawings"]
n = int(round((B - A) * FPS))
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{A + LEAD:.4f}", "-i", str(V2), "-frames:v", str(n), "-vf",
                      "scale=540:960:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
left = np.frombuffer(raw, np.uint8).reshape(-1, 960, 540, 3)
font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
tmp = HERE / "work" / "kal-sbs.mp4"
enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x960", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p", str(tmp)], stdin=subprocess.PIPE)
cache = {}
for i in range(n):
    f = int(round(A * FPS)) + i
    d = max((c for c in ch if c["frame24"] <= f), key=lambda c: c["frame24"])
    if d["plate"] not in cache:
        cache[d["plate"]] = Image.open(HERE / "frames" / d["plate"]).convert("RGB").resize((540, 960), Image.LANCZOS)
    im = Image.new("RGB", (1080, 960))
    im.paste(Image.fromarray(left[min(i, len(left) - 1)]), (0, 0)); im.paste(cache[d["plate"]], (540, 0))
    dr = ImageDraw.Draw(im)
    for k, txt in enumerate(("v2", "aligned: registered plates, handover mask")):
        bb = dr.textbbox((k * 540 + 12, 10), txt, font=font)
        dr.rectangle((bb[0] - 6, bb[1] - 4, bb[2] + 6, bb[3] + 4), fill=(0, 0, 0))
        dr.text((k * 540 + 12, 10), txt, fill=(255, 255, 255), font=font)
        dr.text((k * 540 + 12, 926), f"{f / FPS:5.2f}s", fill=(255, 255, 255), font=font)
    enc.stdin.write(np.asarray(im).tobytes())
enc.stdin.close(); enc.wait()
dur = n / FPS
for out, sc in ((HERE / "compare-kitchen.mp4", ""), (HERE / "compare-kitchen-phone.mp4", "scale=540:480:flags=lanczos,")):
    fc = (f"[0:v]{sc}loop=loop=2:size={n}:start=0[v];"
          f"[1:a]atrim={A + LEAD}:{A + LEAD + dur},asetpts=PTS-STARTPTS,aloop=loop=2:size={int(dur * 48000)}[au]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-i", str(V2), "-filter_complex", fc, "-map", "[v]",
                    "-map", "[au]", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-b:a", "160k", "-r", str(FPS), "-movflags", "+faststart", str(out)], check=True)
print("ok")
