"""side_v4 step 7 (16_composite_v2.py reading parts4/plan.json) (from 07_composite.py; plan = parts4/plan.json, camera = the plan's constant-speed cam x): composite the transparent hero renders over the scrolling room, write mp4s and the strip.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/28_composite_v4.py side_v4   (from lab/blender-walk/)

Geometry: the hero window (1500 x 1700 source px, camera on the hip x) is scaled by SH and pinned to the screen;
the room is a world-fixed texture, so it moves left by exactly SH * (camera x travel). The planted foot is
world-fixed in the plan, so it stays locked to the floor.
Extras: faint floor reflection (the floor is glossy tile), soft contact shadows under grounded feet.
Out: render/<ver>/comp/c_####.png, <ver>.mp4 (ones), <ver>_twos.mp4 (whole picture held on twos),
<ver>_strip.png (one cycle, 8 key poses).
"""
import json, os, subprocess, sys
import numpy as np, cv2
from PIL import Image

VER = sys.argv[1] if len(sys.argv) > 1 else "side_v4"
LAB = "/Users/sourabh/Desktop/sourabh-anime/lab/blender-walk"
OUT = f"{LAB}/render/{VER}"
PLAN = json.load(open(LAB + "/parts4/plan.json"))
OW, OH = 1920, 1080
SH = 0.38           # hero scale: 1475 px drawing -> 560 px on screen (about 0.85 of a door)
SB = 1.4            # room scale
BG_TOP = 201        # room row at the top of the frame
X_C, Y_F = 860, 950  # screen x of the camera centre (hip), screen y of the near floor line
WIN_W, WIN_H, WIN_TOP = 1500, 1700, 110  # hero window; window row 0 = source y -110
HIP0 = 468.0

os.makedirs(OUT + "/comp", exist_ok=True)

# ---- room: crop, scale, mirror-tile (doors at both edges make the mirror seam a door pair) ----
bg = cv2.imread(LAB + "/src/bg_side.png", cv2.IMREAD_COLOR)[BG_TOP:]
bg = cv2.resize(bg, (round(bg.shape[1] * SB), round(bg.shape[0] * SB)), interpolation=cv2.INTER_LANCZOS4)[:OH]
tile = np.concatenate([bg, bg[:, ::-1], bg], 1).astype(np.float32) / 255.0
U0 = 60.0  # room x at the left edge on frame 1


def cam_x(fr):
    return fr["cam"]


def room(fr):
    shift = U0 + SH * (cam_x(fr) - cam_x(PLAN["frames"][0]))
    M = np.float32([[1, 0, -shift], [0, 1, 0]])
    return cv2.warpAffine(tile, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def hero(f):
    im = cv2.imread(f"{OUT}/hero/h_{f:04d}.png", cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0
    rgb, a = im[..., :3], im[..., 3:4]
    pm = np.concatenate([rgb * a, a], -1)  # premultiplied for clean downscaling
    w, h = round(WIN_W * SH), round(WIN_H * SH)
    pm = cv2.resize(pm, (w, h), interpolation=cv2.INTER_AREA)
    ox = X_C - (WIN_W / 2) * SH
    oy = Y_F - (1484 + WIN_TOP) * SH
    M = np.float32([[1, 0, ox], [0, 1, oy]])
    return cv2.warpAffine(pm, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def to_screen(fr, x, Y):
    return X_C + SH * (x - cam_x(fr)), Y_F - SH * (Y - (1536 - 1484))


yy = np.arange(OH, dtype=np.float32)[:, None]
fade = np.clip(1 - (yy - Y_F) / 170.0, 0, 1) * (yy > Y_F)

for fr in PLAN["frames"]:
    f = fr["f"]
    c = room(fr)
    h = hero(f)
    # contact shadows: soft dark ellipse under each foot, fading as the foot lifts
    sh = np.zeros((OH, OW), np.float32)
    for s in ("near", "far"):
        heel, toe = fr[s]["heel"], fr[s]["toe"]
        floorY = 1536 - (1484 if s == "near" else 1456)
        lift = max(min(heel[1], toe[1]) - floorY, 0)
        k = max(0.0, 1 - lift / 60.0)
        if k <= 0:
            continue
        x0, y0 = to_screen(fr, heel[0], floorY)
        x1, _ = to_screen(fr, toe[0], floorY)
        cv2.ellipse(sh, (int((x0 + x1) / 2), int(y0 + 2)), (int(abs(x1 - x0) / 2 + 8), 6), 0, 0, 360, 0.30 * k, -1)
    sh = cv2.GaussianBlur(sh, (0, 0), 5)
    c = c * (1 - sh[..., None])
    # floor reflection: hero mirrored about the near floor line, faint, blurred, fading down
    rf = h[::-1].copy()
    rf = np.roll(rf, int(2 * Y_F - OH + 1), axis=0)
    rf = cv2.GaussianBlur(rf, (0, 0), 1.6) * (0.14 * fade)[..., None]
    c = c * (1 - rf[..., 3:4]) + rf[..., :3]
    c = c * (1 - h[..., 3:4]) + h[..., :3]
    cv2.imwrite(f"{OUT}/comp/c_{f:04d}.png", np.clip(c * 255 + 0.5, 0, 255).astype(np.uint8))

n0 = PLAN["frames"][0]["f"]
enc = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "slow", "-movflags", "+faststart"]
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-start_number", str(n0),
                "-i", f"{OUT}/comp/c_%04d.png", *enc, f"{LAB}/render/{VER}.mp4"], check=True)
# twos: every drawing held 2 frames, room included (so the planted foot stays locked to the floor)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-start_number", str(n0),
                "-i", f"{OUT}/comp/c_%04d.png", "-vf", "select='not(mod(n\\,2))',setpts=N/12/TB,fps=24",
                *enc, f"{LAB}/render/{VER}_twos.mp4"], check=True)

# strip: one cycle, 8 key poses, cropped around him
keys = [(1, "contact"), (4, "down"), (7, "passing"), (10, "up"), (13, "contact"), (16, "down"), (19, "passing"), (22, "up")]
cw, ch = 420, 640
strip = Image.new("RGB", (cw * 8, ch + 30), (20, 20, 20))
from PIL import ImageDraw
d = ImageDraw.Draw(strip)
for i, (f, lab) in enumerate(keys):
    im = Image.open(f"{OUT}/comp/c_{f + n0 - 1:04d}.png").crop((int(X_C - cw / 2), int(Y_F - ch + 40), int(X_C + cw / 2), int(Y_F + 40)))
    strip.paste(im, (i * cw, 30))
    d.text((i * cw + 8, 8), f"f{f} {lab}", fill=(255, 255, 255))
strip.save(f"{LAB}/render/{VER}_strip.png")
print("wrote", f"{LAB}/render/{VER}.mp4", f"{VER}_twos.mp4", f"{VER}_strip.png")
