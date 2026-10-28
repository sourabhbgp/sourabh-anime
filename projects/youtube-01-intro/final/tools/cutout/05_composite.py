"""Step 5 (venv python): composite rendered hero frames over the still plate, add the floor reflection,
write walk_v1.mp4, the 8-frame strip, the side-by-side, and the checks.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/cutout/05_composite.py [restcheck]
  restcheck: only compare render/rest/hero_0001.png composited against S1-02i (rest-pose proof).
"""
import glob, os, subprocess, sys
import numpy as np, cv2
from PIL import Image

FINAL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CUT = FINAL + "/art/wip/cutout"
SRC = np.array(Image.open(FINAL + "/art/graded3/S1-02i.png").convert("RGB")).astype(np.float32)
PLATE_NAME = sys.argv[3] if len(sys.argv) > 3 else "plate.png"  # walk_v2B uses plate_v2b.png
PLATE = np.array(Image.open(CUT + "/" + PLATE_NAME).convert("RGB")).astype(np.float32)
OWNED = np.array(Image.open(CUT + "/owned.png")) > 127
FLOOR_Y = 958  # mirror line for the reflection (sole contact line in S1-02i)
REFL_ALPHA = 0.22


def over(bg, rgba):
    a = rgba[..., 3:4] / 255.0
    return bg * (1 - a) + rgba[..., :3] * a


def floor_of(rgba):
    """Mirror line = his lowest opaque row (the planted sole), so the reflection follows him up the hall."""
    rows = np.nonzero((rgba[..., 3] > 128).any(1))[0]
    return int(min(rows.max() + 1, 1079)) if len(rows) else FLOOR_Y


def reflection(rgba):
    """Grey, faded mirror image of his legs and feet below the floor line (the world is grey)."""
    FLOOR_Y = floor_of(rgba)
    a = rgba[..., 3].astype(np.float32) / 255.0
    rgb = rgba[..., :3]
    g = rgb.mean(2, keepdims=True) * 0.55 + 40
    src_rows = np.arange(FLOOR_Y - 1, FLOOR_Y - 1 - (1080 - FLOOR_Y), -1)
    out_a = np.zeros_like(a)
    out_rgb = np.zeros((1080, 1920, 1), np.float32)
    n = len(src_rows)
    out_a[FLOOR_Y:FLOOR_Y + n] = a[src_rows]
    out_rgb[FLOOR_Y:FLOOR_Y + n] = g[src_rows]
    fade = np.clip(1 - (np.arange(1080) - FLOOR_Y) / 120.0, 0, 1)[:, None]
    out_a *= fade * REFL_ALPHA
    out_a = cv2.GaussianBlur(out_a, (0, 0), 1.5)
    return out_rgb, out_a[..., None]


def frame(rgba):
    rgba = rgba.astype(np.float32)
    rrgb, ra = reflection(rgba)
    bg = PLATE * (1 - ra) + rrgb * ra
    return np.clip(over(bg, rgba), 0, 255)


if len(sys.argv) > 1 and sys.argv[1] == "restcheck":
    r = np.array(Image.open(CUT + "/render/rest/hero_0001.png").convert("RGBA"))
    comp = np.clip(over(PLATE, r.astype(np.float32)), 0, 255)  # no reflection: compare the hero only
    d = np.abs(comp - SRC).max(2)
    inner = cv2.erode(OWNED.astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    print("hero area: max %.0f mean %.2f | interior (2px in): max %.0f mean %.2f p99 %.0f" % (
        d[OWNED].max(), d[OWNED].mean(), d[inner].max(), d[inner].mean(), np.percentile(d[inner], 99)))
    print("pixels > 8: %d of %d" % ((d[OWNED] > 8).sum(), OWNED.sum()))
    Image.fromarray(np.clip(d * 8, 0, 255).astype(np.uint8)).crop((780, 0, 1140, 1080)).save(CUT + "/render/rest/diff_x8.png")
    Image.fromarray(comp.astype(np.uint8)).save(CUT + "/render/rest/rest_comp.png")
    sys.exit()

VER = sys.argv[1] if len(sys.argv) > 1 else "walk_v1"
DSTEP = int(sys.argv[2]) if len(sys.argv) > 2 else 2  # frames per drawing (2 on twos, 3 on threes)
RD = CUT + "/render/" + VER
files = sorted(glob.glob(RD + "/hero_*.png"))
os.makedirs(RD + "/comp", exist_ok=True)
prev = None
bgmax = 0
for f in files:
    rgba = np.array(Image.open(f).convert("RGBA"))
    out = frame(rgba).astype(np.uint8)
    Image.fromarray(out).save(RD + "/comp/" + os.path.basename(f).replace("hero_", "f_"))
    # background stillness: outside hero + reflection zone of both frames, pixels must equal the plate
    zone = cv2.dilate((rgba[..., 3] > 0).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    zone[floor_of(rgba):] |= True
    bgmax = max(bgmax, np.abs(out.astype(np.float32) - PLATE)[~zone].max())
print("frames", len(files), "| background max diff vs plate outside hero:", bgmax)

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", RD + "/comp/f_%04d.png",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", RD + ".mp4"], check=True)
# 8 consecutive frames, full res crop around him
crops = [Image.open(RD + "/comp/f_%04d.png" % i).crop((760, 0, 1140, 1080)) for i in range(1, 1 + 8 * DSTEP, DSTEP)]  # 8 distinct drawings
strip = Image.new("RGB", (380 * 8, 1080))
for i, c in enumerate(crops):
    strip.paste(c, (380 * i, 0))
strip.save(RD + "_strip.png")
print("wrote", RD + ".mp4", RD + "_strip.png")
