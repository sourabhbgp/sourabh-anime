"""r14h contact sheet: one frame per changed shot of the final, labelled r14h time + shot id -> reviews/r14/r14h-changed.png
Run (repo root): .venv-parler/bin/python projects/reel14-darwaza/video/r14/sheet_r14h.py <r14h.mp4>"""
import subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

PRJ = Path(__file__).resolve().parents[2]
SHOTS = [(480, "S2S3-c1 shoes v3"), (520, "S2S3-c2 v3"), (548, "S2S3-c3 v3"),
         (2618, "S8-01 LIFT (new)"), (2644, "S8-02 POLISH rub"), (2698, "S8-02 C look"), (2748, "S8-03 SET nudge"),
         (2788, "S8-03c shoes alone"), (2825, "S8-04 gate (lost)"),
         (3835, "S10-04 Aa gaya"), (3993, "S10-09a"), (4023, "S10-09b aap kaun"), (4258, "S10-11a"),
         (4368, "S10-11b itna sa"), (4408, "S10-12a scold"), (4518, "S10-12b"), (4590, "S10-14a"),
         (4638, "S10-14b bow"), (4778, "S10-15 (no wipe)"), (4848, "S10-16a"), (4898, "S10-16b past him"),
         (4978, "S10-17 last")]
mp4 = sys.argv[1]
tw, th = 216, 384
sel = "+".join(f"eq(n\\,{f})" for f, _ in SHOTS)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"select='{sel}',scale={tw}:{th}", "-vsync", "0", "-f",
                      "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, th, tw, 3)
cols = 11
rows = -(-len(SHOTS) // cols)
S = Image.new("RGB", (cols * (tw + 4), rows * (th + 34)), (20, 20, 20)); d = ImageDraw.Draw(S)
for i, (f, name) in enumerate(SHOTS):
    x, y = (i % cols) * (tw + 4), (i // cols) * (th + 34)
    S.paste(Image.fromarray(fr[i]), (x, y + 32))
    t = f / 30
    d.text((x + 3, y + 3), f"{int(t // 60)}:{t % 60:05.2f}  f{f}", fill=(255, 210, 90))
    d.text((x + 3, y + 17), name, fill=(235, 235, 235))
dst = PRJ / "reviews/r14/r14h-changed.png"
S.save(dst)
print(dst)
