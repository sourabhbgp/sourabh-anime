"""side_v7 step 7 (plan parts7) side_v6 step 7 (= 37_composite_v5.py on parts6/plan.json) side_v5 step 7 (from 28_composite_v4.py): bigger and further back in the room, grounded and lit.
- Scale 0.38 -> 0.448 (+18 %): he is as tall as the doors now (he stands in front of them), feet at y 905 (was 950),
  nearer the wall. The room still moves exactly SH x camera travel, so the planted foot stays locked to the floor.
- Contact shadows: a tight dark core + a soft wide one under each foot; smaller and darker when planted, fading as
  the foot lifts.
- Floor reflection: him mirrored about the floor line, 0.38 at the feet fading out over 230 px, blurred 1.5 px.
- Light: warm grade from the wall tone, a darker shadow side away from the window (his front), and a thin warm rim
  on the window-facing (left/back) edges, inside the silhouette only (no glow, no halo).
v4 notes: composite

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/55_composite_v7.py side_v7   (from lab/blender-walk/)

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

VER = sys.argv[1] if len(sys.argv) > 1 else "side_v7"
LAB = "/Users/sourabh/Desktop/sourabh-anime/lab/blender-walk"
OUT = f"{LAB}/render/{VER}"
PLAN = json.load(open(LAB + "/parts7/plan.json"))
OW, OH = 1920, 1080
SH = 0.448          # v5 hero scale: 1475 px drawing -> 661 px on screen (door height; v4 0.38)
SB = 1.4            # room scale
BG_TOP = 201        # room row at the top of the frame
X_C, Y_F = 860, 905  # screen x of the camera centre (hip), screen y of the near floor line (v4 950)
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
    pm = cv2.warpAffine(pm, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
    return light(pm)


WARM = np.array([158, 193, 227], np.float32) / 227.0      # wall tone, BGR, normalised
GRADE = 1.0 + 0.22 * (WARM - 1.0)                          # 22 % toward the wall tone
RIM = np.array([0.55, 0.80, 1.0], np.float32)              # warm sunlight, BGR


def light(pm):
    a = pm[..., 3]
    rgb = pm[..., :3] * GRADE
    ys, xs = np.nonzero(a > 0.5)
    if len(xs):
        # shadow side: the window is on the left (behind him); his front half darkens up to 12 % at the far edge
        x0, x1 = xs.min(), xs.max()
        gx = np.clip((np.arange(OW, dtype=np.float32) - x0) / max(x1 - x0, 1), 0, 1)
        rgb = rgb * (1 - 0.12 * gx * gx)[None, :, None]
        # rim: pixels whose neighbour 3 px toward the window (left, slightly up) is empty; inside the silhouette only
        sh_ = np.zeros_like(a); sh_[1:, 3:] = a[:-1, :-3]
        rim = np.clip(a - sh_, 0, 1)
        rim = cv2.GaussianBlur(rim, (0, 0), 0.7) * a
        rgb = rgb + 0.28 * rim[..., None] * RIM * a[..., None]
    return np.concatenate([np.minimum(rgb, a[..., None]), a[..., None]], -1)


def to_screen(fr, x, Y):
    return X_C + SH * (x - cam_x(fr)), Y_F - SH * (Y - (1536 - 1484))


yy = np.arange(OH, dtype=np.float32)[:, None]
Y_M = Y_F - 0.5 * 28 * SH          # mirror line between the near and far floor lines
fade = np.clip(1 - (yy - Y_M) / 230.0, 0, 1) ** 1.5 * (yy > Y_M)

for fr in PLAN["frames"]:
    f = fr["f"]
    c = room(fr)
    h = hero(f)
    # contact shadows: soft dark ellipse under each foot, fading as the foot lifts
    core = np.zeros((OH, OW), np.float32); soft = np.zeros((OH, OW), np.float32)
    for s in ("near", "far"):
        heel, toe = fr[s]["heel"], fr[s]["toe"]
        floorY = 1536 - (1484 if s == "near" else 1456)
        lift = max(min(heel[1], toe[1]) - floorY, 0)
        k = max(0.0, 1 - lift / 90.0)
        if k <= 0:
            continue
        x0, y0 = to_screen(fr, heel[0] - 15, floorY)
        x1, _ = to_screen(fr, max(heel[0], toe[0]) + 25, floorY)
        cx, w = (x0 + x1) / 2, abs(x1 - x0) / 2
        cv2.ellipse(core, (int(cx), int(y0 + 1)), (int(w * (0.85 + 0.25 * (1 - k)) + 2), 4), 0, 0, 360, 0.42 * k ** 2, -1)
        cv2.ellipse(soft, (int(cx), int(y0 + 2)), (int(w * 1.35 + 10), 11), 0, 0, 360, 0.20 * k, -1)
    sh = cv2.GaussianBlur(core, (0, 0), 2.5) + cv2.GaussianBlur(soft, (0, 0), 9)
    c = c * (1 - np.clip(sh, 0, 0.6)[..., None])
    # floor reflection: hero mirrored about the near floor line, faint, blurred, fading down
    rf = h[::-1].copy()
    rf = np.roll(rf, int(round(2 * Y_M - OH + 1)), axis=0)
    rf = cv2.GaussianBlur(rf, (0, 0), 1.5) * (0.38 * fade)[..., None]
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
