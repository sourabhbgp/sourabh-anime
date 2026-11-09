# Stage 0 composite: painted street slides under the in-place walk at the feet's exact ground speed, stepped on
# twos like the walk; soft contact shadow; a 2D tilt from the feet up to the face. Output 1080x1920, 24 fps.
# Usage: <python with numpy+PIL> 05_composite.py <bg.png> <out.mp4> [frames_dir] [m_per_frame] [loop_frames] [tilt|full]
import sys, pathlib, subprocess, tempfile, math
import numpy as np
from PIL import Image, ImageFilter

HERE = pathlib.Path(__file__).resolve().parents[1]
BG, OUT = sys.argv[1], sys.argv[2]
FDIR = pathlib.Path(sys.argv[3]) if len(sys.argv) > 3 else HERE / "renders/walk"
MPF = float(sys.argv[4]) if len(sys.argv) > 4 else 0.56 / 12
LOOP_ARG = int(sys.argv[5]) if len(sys.argv) > 5 else 48
MODE = sys.argv[6] if len(sys.argv) > 6 else "tilt"
FPS, DUR, OW, OH = 24, 6.0, 1080, 1920
CW, CH = 1620, 3240                         # render canvas (ortho 2.1 m tall)
PXM = CH / 2.1                              # pixels per metre
SPEED = MPF * PXM                           # ground px per frame (stride / frames per step)
FLOOR_Y = round((0.98 + 1.05 - 0.0) * PXM)  # z = 0 on the canvas
LOOP = LOOP_ARG                             # frames in two walk cycles

bg = Image.open(BG).convert("RGB")
S = 4.5; bg = bg.resize((round(bg.width * S), round(bg.height * S)), Image.LANCZOS)
from PIL import ImageOps
strip = Image.new("RGB", (bg.width * 4, bg.height))      # street repeats, mirrored at each seam so it never ends
for k in range(4): strip.paste(bg if k % 2 == 0 else ImageOps.mirror(bg), (k * bg.width, 0))
bg = strip
ROAD_SRC_Y = 640                            # road surface in the original background
top = FLOOR_Y - 70 - round(ROAD_SRC_Y * S)
sky = Image.new("RGB", (bg.width, max(0, top)), bg.getpixel((bg.width // 2, 2)))

shadow = Image.new("L", (CW, CH), 0)
from PIL import ImageDraw
ImageDraw.Draw(shadow).ellipse((CW / 2 - 260, FLOOR_Y - 26, CW / 2 + 260, FLOOR_Y + 26), fill=110)
shadow = shadow.filter(ImageFilter.GaussianBlur(14))

def ease(x): return x * x * (3 - 2 * x)
CAM = [(0.0, 1700, 2880), (6.0, 1700, 2880)] if MODE == "full" else [(0.0, 2590, 1300), (1.0, 2590, 1300), (4.8, 1080, 2300), (6.0, 1080, 2300)]
def cam(t):
    for (t0, y0, h0), (t1, y1, h1) in zip(CAM, CAM[1:]):
        if t <= t1:
            u = ease(min(1, max(0, (t - t0) / (t1 - t0)))); return y0 + (y1 - y0) * u, h0 + (h1 - h0) * u
    return CAM[-1][1], CAM[-1][2]

tmp = pathlib.Path(tempfile.mkdtemp()); n = int(DUR * FPS)
frames = {}
for i in range(n):
    held = (i // 2) * 2                               # on twos: pose AND street change every 2 frames
    pose_f = 1 + held % LOOP
    if pose_f not in frames: frames[pose_f] = Image.open(FDIR / f"f_{pose_f:04d}.png").convert("RGBA")
    x0 = round(held * SPEED)                          # he walks right, the street moves left
    canvas = Image.new("RGB", (CW, CH))
    canvas.paste(sky.crop((x0, 0, x0 + CW, sky.height)), (0, 0))
    canvas.paste(bg.crop((x0, 0, x0 + CW, bg.height)), (0, top))
    canvas.paste((30, 28, 40), (0, 0, CW, CH), Image.eval(shadow, lambda v: v))
    canvas.paste(frames[pose_f], (0, 0), frames[pose_f])
    cy, h = cam(i / FPS); w = h * OW / OH
    t0 = min(max(cy - h / 2, 0), CH - h); l = (CW - w) / 2
    canvas.crop((round(l), round(t0), round(l + w), round(t0 + h))).resize((OW, OH), Image.LANCZOS).save(tmp / f"{i:05d}.png")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(tmp / "%05d.png"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", OUT], check=True)
print("wrote", OUT, n, "frames; ground px/frame", round(SPEED, 1), "floor y", FLOOR_Y)
