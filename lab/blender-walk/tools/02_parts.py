"""Step 2: cut the cutout parts from src/hero_side.png + the See-through layers (st/hero_side/*.png).

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/02_parts.py   (from lab/blender-walk/)
Out: parts/<name>.png (RGBA, cropped to bbox) + parts/parts.json (bbox, draw order, pivots).

Rule (from the back-view cutout): every pixel you SEE at rest is the original drawing's pixel, owned by the
front-most part whose alpha covers it. See-through only decides ownership and supplies the hidden pixels
(under the shorts, under the sleeves, under the hair). See-through dropped both sleeves, so the sleeves are cut
from the original with hand polygons and glued to the arms.
"""
import json, os
import numpy as np, cv2
from PIL import Image

W, H = 1024, 1536
os.makedirs("parts", exist_ok=True)
src = np.array(Image.open("src/hero_side.png").convert("RGB")).astype(np.float32) / 255.0


def st(name):
    """See-through layer (1280 canvas, source scaled 0.8333 at x offset 213.3) -> source coords, float RGBA."""
    im = Image.open(f"st/hero_side/{name}.png").convert("RGBA").resize((1536, 1536), Image.LANCZOS).crop((256, 0, 1280, 1536))
    return np.array(im).astype(np.float32) / 255.0


def comp(rgba, keep):
    """Keep connected pieces of rgba whose centroid satisfies keep(cx, cy)."""
    a = (rgba[..., 3] > 0.02).astype(np.uint8)
    k, lab, stt, cen = cv2.connectedComponentsWithStats(a)
    m = np.zeros(a.shape, bool)
    for i in range(1, k):
        if stt[i][4] > 50 and keep(*cen[i]):
            m |= lab == i
    out = rgba.copy(); out[~m] = 0
    return out


def over(top, bot):
    a = top[..., 3:4]
    rgb = top[..., :3] * a + bot[..., :3] * bot[..., 3:4] * (1 - a)
    al = a + bot[..., 3:4] * (1 - a)
    return np.concatenate([np.where(al > 0, rgb / np.maximum(al, 1e-6), 0), al], -1)


def poly_mask(pts):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    return m.astype(bool)


# original-drawing alpha (white background): dark or saturated = opaque
orig_a = np.clip((1.0 - src.min(-1)) / 0.22, 0, 1)

hair = over(st("front hair"), st("back hair"))
head = st("head")
neck = st("neck")
torso = st("topwear")
shorts = st("bottomwear")
hand = st("handwear")
legs = st("legwear")
feet = st("footwear")

# ---- sleeves (not in See-through): polygons on the original ----
NEAR_SLEEVE = [(398, 470), (400, 420), (418, 365), (460, 338), (508, 346), (538, 372), (555, 420), (563, 480),
               (566, 530), (530, 540), (500, 550), (470, 559), (446, 561), (436, 552), (434, 530), (418, 512), (405, 495)]
FAR_SLEEVE = [(395, 405), (372, 450), (356, 498), (350, 518), (366, 534), (404, 547), (430, 545), (430, 405)]
ns_m = poly_mask(NEAR_SLEEVE)
fs_m = poly_mask(FAR_SLEEVE)
near_sleeve = np.zeros((H, W, 4), np.float32)
near_sleeve[..., :3] = src
near_sleeve[..., 3] = orig_a * ns_m
far_sleeve = np.zeros((H, W, 4), np.float32)
navy = np.median(src[ns_m & (src.max(-1) < 0.3)], 0)
far_sleeve[..., :3] = navy  # hidden part under the torso: plain sleeve navy
# hidden body: larger than the visible cuff, tucked behind the torso, so a forward swing never opens a gap
FAR_SLEEVE_BODY = [(408, 355), (390, 405), (374, 450), (358, 498), (352, 516), (366, 534), (404, 547), (485, 545), (485, 355)]
fb_m = poly_mask(FAR_SLEEVE_BODY) & (torso[..., 3] > 0.5) | fs_m
far_sleeve[..., 3] = fb_m.astype(np.float32)
vis_fs = fs_m & ~(torso[..., 3] > 0.5) | (fs_m & (np.arange(W)[None, :] < 404))
far_sleeve[vis_fs, :3] = src[vis_fs]
far_sleeve[vis_fs, 3] = orig_a[vis_fs]
# the torso must not own the far cuff left of the drawn back line (x 404)
torso[fs_m & (np.arange(W)[None, :] < 404), 3] = 0

near_arm = over(near_sleeve, comp(hand, lambda x, y: x > 450))
far_arm = over(comp(hand, lambda x, y: x < 450), far_sleeve)

near_leg = over(comp(feet, lambda x, y: x < 500), comp(legs, lambda x, y: x < 460))
far_leg = over(comp(feet, lambda x, y: x > 500), comp(legs, lambda x, y: x > 460))

# ---- shorts: near tube (with stripe, front) + far tube (behind the near leg) ----
yy, xx = np.mgrid[0:H, 0:W]
seam = 485 + (yy - 900) * (15.0 / 150.0)          # fold between the two tubes
far_vis = (shorts[..., 3] > 0.3) & (yy > 880) & (xx > seam)
dark = np.median(src[far_vis & (src.max(-1) < 0.25)], 0)
# hidden body of the far tube = the near tube's own drawing (back contour + hem, stripe painted out),
# shifted 40 px forward so its back edge hides behind the near tube at rest; extended 30 px up under the
# near shorts so the cut row never shows the paper through
near_tube = (shorts[..., 3] > 0.02) & (yy > 850) & (xx <= seam)
SH = 40
body = np.zeros((H, W, 4), np.float32)
nt_rgba = np.concatenate([src, shorts[..., 3:4]], -1) * near_tube[..., None]
body[:, SH:] = nt_rgba[:, :-SH]
grey = (body[..., :3].max(-1) - body[..., :3].min(-1) < 0.06) & (body[..., :3].mean(-1) > 0.28) & (body[..., 3] > 0.5)
grey = cv2.dilate(grey.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool) & (body[..., 3] > 0.5)
body[grey, :3] = dark
far_tube = body
far_tube[far_vis] = shorts[far_vis]
far_tube[far_vis, :3] = src[far_vis]
top = (shorts[..., 3] > 0.5) & (yy > 850) & (yy <= 880) & (xx > seam - 60)
far_tube[top, :3] = dark; far_tube[top, 3] = 1.0
shorts_near = shorts.copy()
shorts_near[far_vis] = 0

# draw order, back to front
ORDER = ["far_arm", "far_leg", "far_tube", "near_leg", "shorts_near", "neck", "torso", "head", "hair", "near_arm"]
P = dict(far_arm=far_arm, far_leg=far_leg, far_tube=far_tube, near_leg=near_leg, shorts_near=shorts_near,
         neck=neck, torso=torso, head=head, hair=hair, near_arm=near_arm)

# ---- ownership: visible pixels take the original colour (un-premultiplied off the white paper) ----
covered = np.zeros((H, W), bool)
meta = {"order": ORDER, "parts": {}}
for n in reversed(ORDER):  # front first
    p = P[n]
    a = p[..., 3]
    # drop See-through's faint stray pixels: soft alpha is kept only within 3 px of solid alpha (true AA edge)
    solid = cv2.dilate((a > 0.5).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    a = np.where(solid, a, 0.0)
    a[a < 0.03] = 0
    own = (a > 0.5) & ~covered
    edge = own & (a < 0.999)
    rgb = p[..., :3].copy()
    rgb[own] = src[own]
    ae = np.maximum(a[edge], 0.05)[:, None]
    rgb[edge] = np.clip((src[edge] - (1 - ae)) / ae, 0, 1)  # remove the white paper from edge pixels
    covered |= a > 0.5
    out = np.concatenate([rgb, a[..., None]], -1)
    ys, xs = np.nonzero(a > 0.004)
    x0, y0, x1, y1 = max(xs.min() - 4, 0), max(ys.min() - 4, 0), min(xs.max() + 5, W), min(ys.max() + 5, H)
    Image.fromarray((out[y0:y1, x0:x1] * 255).round().astype(np.uint8), "RGBA").save(f"parts/{n}.png")
    meta["parts"][n] = {"bbox": [int(x0), int(y0), int(x1), int(y1)]}

# ---- pivots (source px, measured on the drawing and on the See-through limb centrelines) ----
meta["pivots"] = {
    "hip": [468, 850], "far_hip": [468, 822], "spine": [478, 700], "chest": [480, 560], "neck": [500, 300], "head": [515, 255],
    "near_knee": [385, 1178], "near_ankle": [330, 1395], "near_heel": [276, 1484], "near_ball": [425, 1484],
    "near_toe": [487, 1484],
    "far_knee": [544, 1180], "far_ankle": [592, 1392], "far_heel": [540, 1456], "far_ball": [690, 1456],
    "far_toe": [752, 1456],
    "near_shoulder": [485, 405], "near_elbow": [575, 680], "near_wrist": [650, 815], "near_hand": [668, 880],
    "far_shoulder": [437, 405], "far_elbow": [352, 685], "far_wrist": [330, 800], "far_hand": [312, 885],
    "hair_back": [440, 120], "hair_top": [480, 60], "hair_front": [560, 100],
    "head_centre": [500, 150],
}
meta["floor"] = {"near": 1484, "far": 1456}
meta["height_px"] = 1475
json.dump(meta, open("parts/parts.json", "w"), indent=1)

# rest check: recomposite all parts in order over white vs the original
canvas = np.ones((H, W, 3), np.float32)
for n in ORDER:
    x0, y0, x1, y1 = meta["parts"][n]["bbox"]
    p = np.array(Image.open(f"parts/{n}.png")).astype(np.float32) / 255
    a = p[..., 3:4]
    canvas[y0:y1, x0:x1] = p[..., :3] * a + canvas[y0:y1, x0:x1] * (1 - a)
d = np.abs(canvas - src).max(-1) * 255
print("rest recomposite vs original: mean %.2f, max %.0f, px>24: %d" % (d.mean(), d.max(), (d > 24).sum()))
Image.fromarray((canvas * 255).round().astype(np.uint8)).save("check/rest_recomposite.png")
Image.fromarray(np.clip(d * 4, 0, 255).astype(np.uint8)).save("check/rest_diff.png")
