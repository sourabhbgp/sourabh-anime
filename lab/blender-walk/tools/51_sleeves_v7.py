"""side_v7 step 2c: parts7 = parts6 with fitted sleeves (copies parts6/ -> parts7/, then edits in place).
1. Near sleeve opening narrowed to the arm: each row of the lower sleeve is squeezed toward the arm's axis, back
   and front separately, so the opening = the arm width + 18 px each side (lining + ease) (was about twice the arm). The
   squeeze ramps in from y 430 (shoulder untouched) to full by y 520.
2. A soft cast shadow on each upper arm just under its cuff: skin shadow tone, 12 px, fading from 0.65, crisp at
   the hem, drawn on the sleeve piece (moves with the sleeve) and clipped to the arm.
0. The upper arm under each sleeve is rebuilt from the first clean drawn row below the old cuff (no step).
3. Torso pixels hidden under the near arm and sleeve at rest (See-through painted a dark block there, and the
   narrower sleeve now uncovers some of it) are inpainted from the visible shirt around them.
4. Sleeve cloth limits are recomputed for the new opening.
Run: ~/Desktop/blender-experiments/.venv/bin/python tools/51_sleeves_v7.py"""
import json, os, shutil
import numpy as np, cv2
from PIL import Image

if os.path.exists("parts7"):
    shutil.rmtree("parts7")
shutil.copytree("parts6", "parts7")
M = json.load(open("parts7/parts.json"))
H, W = 1536, 1024
yy, xx = np.mgrid[0:H, 0:W]


def load(n):
    x0, y0, x1, y1 = M["parts"][n]["bbox"]
    a = np.zeros((H, W, 4), np.float32)
    a[y0:y1, x0:x1] = np.array(Image.open(f"parts7/{n}.png")).astype(np.float32) / 255
    return a


def save(n, a):
    al = a[..., 3]
    ys, xs = np.nonzero(al > 0.004)
    x0, y0, x1, y1 = max(xs.min() - 4, 0), max(ys.min() - 4, 0), min(xs.max() + 5, W), min(ys.max() + 5, H)
    Image.fromarray((np.clip(a[y0:y1, x0:x1], 0, 1) * 255).round().astype(np.uint8), "RGBA").save(f"parts7/{n}.png")
    M["parts"][n]["bbox"] = [int(x0), int(y0), int(x1), int(y1)]


def edges(alpha, y):
    xs = np.nonzero(alpha[y] > 0.5)[0]
    return (xs.min(), xs.max()) if len(xs) else None


# ---- 0. the upper arm under each sleeve: See-through's hidden arm is thinner than the drawn arm and carries the
# drawing's old cuff shadow; with a fitted, tilting cuff that showed as a step. Rebuild it from the first clean
# drawn row below the old cuff, smeared up the arm axis (the new cast shadow below adds the shading). ----
def rebuild_upper(n, y_v, sh, el):
    a = load(n)
    slope = (el[0] - sh[0]) / (el[1] - sh[1])
    tmpl = a[y_v].copy()
    # smooth the row's interior (keep ~5 px at each edge with the outline) so drawn creases do not smear into streaks
    xs = np.nonzero(tmpl[:, 3] > 0.9)[0]
    x0_, x1_ = xs.min() + 5, xs.max() - 5
    seg = tmpl[x0_:x1_ + 1, :3]
    tmpl[x0_:x1_ + 1, :3] = cv2.GaussianBlur(seg[None], (0, 0), sigmaX=7, sigmaY=0.1)[0]
    for y in range(y_v - 1, 395, -1):
        row = np.roll(tmpl, int(round((y - y_v) * slope)), axis=0)
        a[y] = row
    save(n, a)


PV_ = M["pivots"]
rebuild_upper("near_arm", 566, PV_["near_shoulder"], PV_["near_elbow"])
rebuild_upper("far_arm", 552, PV_["far_shoulder"], PV_["far_elbow"])

EASE = 18.0  # outer cuff edge to arm edge: the yellow lining (8 to 15 px) + a small ease, so the arm never bulges below the ring
# ---- 1. near sleeve squeeze ----
sl = load("near_sleeve"); arm = load("near_arm")
ref = range(500, 526)
ab = np.mean([edges(arm[..., 3], y)[0] for y in ref]); af = np.mean([edges(arm[..., 3], y)[1] for y in ref])
sb_ = np.mean([edges(sl[..., 3], y)[0] for y in ref]); sf_ = np.mean([edges(sl[..., 3], y)[1] for y in ref])
c = 0.5 * (ab + af)
kb = (c - (ab - EASE)) / (c - sb_); kf = ((af + EASE) - c) / (sf_ - c)
kb, kf = min(kb, 1.0), min(kf, 1.0)
print("near opening: arm %.0f..%.0f, sleeve %.0f..%.0f -> scale back %.2f front %.2f" % (ab, af, sb_, sf_, kb, kf))
# the arm axis drifts forward down the arm; follow it per row
P0 = np.array(M["pivots"]["near_shoulder"], float); P1 = np.array(M["pivots"]["near_elbow"], float)
cx_row = lambda y: c + (y - 512.5) * (P1[0] - P0[0]) / (P1[1] - P0[1])
ramp = np.clip((yy - 430) / 90.0, 0, 1); ramp = ramp * ramp * (3 - 2 * ramp)
cr = cx_row(yy.astype(np.float32))
kB = 1 + (kb - 1) * ramp; kF = 1 + (kf - 1) * ramp
X = xx.astype(np.float32)
src_x = np.where(X < cr, cr - (cr - X) / kB, cr + (X - cr) / kF).astype(np.float32)
sl2 = cv2.remap(sl, src_x, yy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
print("near sleeve at y 520 now", edges(sl2[..., 3], 520), "arm", edges(arm[..., 3], 520))

# ---- 2. cast shadow under each cuff, on the sleeve piece, clipped to the arm ----
def add_shadow(sleeve, arm_a, x_lo, x_hi):
    a = sleeve[..., 3] > 0.5
    skin = np.median(arm_a[(arm_a[..., 3] > 0.9) & (yy > 560) & (yy < 640), :3], 0)
    tone = skin * np.array([0.62, 0.55, 0.55], np.float32)
    arm_in = cv2.erode((arm_a[..., 3] > 0.5).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    n = 0
    for x in range(x_lo, x_hi):
        col = np.nonzero(a[:, x])[0]
        if not len(col):
            continue
        yb = col.max()
        for d in range(1, 13):
            y = yb + d
            if arm_in[y, x] and sleeve[y, x, 3] < 0.5:
                al = 0.65 * (1 - (d - 1) / 12.0) ** 0.8
                sleeve[y, x, :3] = tone; sleeve[y, x, 3] = al; n += 1
    return n


# the drawing's piece of arm seen inside the cuff belonged to the sleeve part (skin pixels inside the sleeve
# polygon): remove it, so the real arm piece shows through. The darker inner lining of the cuff goes to its own
# part BEHIND the arm (near_sleeve_in), so the arm passes in front of the cuff's inside, behind its front lip.
rgb = sl2[..., :3] * 255
skin = (rgb[..., 0] > 140) & (rgb[..., 2] > 80) & (rgb[..., 0] - rgb[..., 2] > 70) & (sl2[..., 3] > 0.05)
skin = cv2.dilate(skin.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (rgb[..., 0] > rgb[..., 2])
lining = (rgb[..., 0] > 100) & (rgb[..., 2] < 45) & (rgb[..., 0] < 215) & (rgb[..., 1] < 0.78 * rgb[..., 0]) & ~skin & (yy > 480)
inner = sl2.copy(); inner[~lining, 3] = 0
sl2[skin | lining, 3] = 0
# whatever else is left inside the opening (half-transparent skin edges, the drawn arm outline) goes too: inside
# the hull of the removed skin, keep only the bright front face of the cuff and the outline touching it
hull = np.zeros((H, W), np.uint8)
pts = np.column_stack(np.nonzero(skin)[::-1]).astype(np.int32)
cv2.fillPoly(hull, [cv2.convexHull(pts)], 1)
hull = cv2.dilate(hull, np.ones((5, 5), np.uint8)).astype(bool)
bright = (rgb[..., 0] > 200) & (rgb[..., 1] > 140) & (rgb[..., 2] < 110) & (sl2[..., 3] > 0.5)
near_bright = cv2.dilate(bright.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
navy = (rgb[..., 2] > rgb[..., 0]) & (sl2[..., 3] > 0.5)
drop = hull & ~bright & ~(near_bright & (rgb.max(-1) < 90)) & ~navy
sl2[drop, 3] = 0
print("opening leftovers removed", int(drop.sum()))
print("near sleeve: skin px removed", int(skin.sum()), "lining px moved behind the arm", int(lining.sum()))
M["parts"]["near_sleeve_in"] = {"bbox": [0, 0, 1, 1]}
save("near_sleeve_in", inner)
if "near_sleeve_in" not in M["order"]:
    M["order"].insert(M["order"].index("near_hand"), "near_sleeve_in")
print("near shadow px", add_shadow(sl2, arm, 380, 600))
save("near_sleeve", sl2)
fsl = load("far_sleeve"); farm = load("far_arm")
print("far shadow px", add_shadow(fsl, farm, 330, 420))
save("far_sleeve", fsl)

# ---- 3. torso under the near arm: inpaint the hidden block from the visible shirt ----
tor = load("torso")
front = np.zeros((H, W), bool)
for n in ("head", "hair", "near_hand", "near_fore", "near_arm"):
    front |= load(n)[..., 3] > 0.5
front |= sl[..., 3] > 0.5                      # the ORIGINAL sleeve covered it at rest
hidden = front & (tor[..., 3] > 0.5) & (yy > 420)
hidden = cv2.dilate(hidden.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool) & (tor[..., 3] > 0.5)
img = (tor[..., :3] * 255).astype(np.uint8)
fix = cv2.inpaint(img, hidden.astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA)
tor[hidden, :3] = fix[hidden].astype(np.float32) / 255
save("torso", tor)
print("torso hidden px inpainted", int(hidden.sum()))


# ---- 4. sleeve limits for the new opening ----
def limits(limb, cover, cloth, piv, margin=4, rng=25.0):
    cov = cv2.erode(cover.astype(np.uint8), np.ones((2 * margin + 1,) * 2, np.uint8)).astype(bool)
    cols = np.nonzero(cloth.any(0))[0]
    bottom = np.full(W, -1)
    for x in cols:
        bottom[x] = np.nonzero(cloth[:, x])[0].max()
    bottom[:cols.min()] = bottom[cols.min()]; bottom[cols.max() + 1:] = bottom[cols.max()]
    above = yy < (bottom[None, :] - margin)
    ok = {}
    for d in np.arange(-rng, rng + 0.01, 0.25):
        Mx = cv2.getRotationMatrix2D((float(piv[0]), float(piv[1])), d, 1.0)
        lm = cv2.warpAffine(limb.astype(np.uint8), Mx, (W, H), flags=cv2.INTER_NEAREST) > 0
        ok[round(d, 2)] = int((lm & above & ~cov).sum())
    b0 = ok[0.0]; lo = hi = 0.0
    while ok.get(round(lo - 0.25, 2), 1e9) <= b0 + 25:
        lo -= 0.25
    while ok.get(round(hi + 0.25, 2), 1e9) <= b0 + 25:
        hi += 0.25
    return [lo, hi]


A = sl2[..., 3] > 0.5
M["cloth_limits"]["near_sleeve"] = limits((arm[..., 3] > 0.5) & (yy < 600), A, A, M["pivots"]["near_shoulder"])
print("near sleeve limits", M["cloth_limits"]["near_sleeve"])
json.dump(M, open("parts7/parts.json", "w"), indent=1)
