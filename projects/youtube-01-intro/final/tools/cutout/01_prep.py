"""Step 1: cut S1-02i's hero into rig parts and build the still background plate.

Run: ~/Desktop/blender-experiments/.venv/bin/python tools/cutout/01_prep.py   (from final/)
Out: art/wip/cutout/parts/*.png (cropped RGBA parts), parts.json (bbox + anchors),
     plate.png (1920x1080 background with the hero filled), owned.png (hero pixel mask).

Rule: every pixel the viewer sees at rest is the ORIGINAL S1-02i pixel. The see-through
layers only decide which part owns a pixel and supply the hidden pixels under other parts.
"""
import json, os
import numpy as np, cv2
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CUT = os.path.join(ROOT, "art/wip/cutout")
ST = os.path.join(CUT, "st/S1-02i-hero-white")
OUT = os.path.join(CUT, "parts")
os.makedirs(OUT, exist_ok=True)

SRC = np.array(Image.open(os.path.join(ROOT, "art/graded3/S1-02i.png")).convert("RGB")).astype(np.float32)
H, W = SRC.shape[:2]
MATTE = np.array(Image.open(os.path.join(CUT, "matte.png"))) > 127
X0, SC = 410, 1080  # see-through canvas 1280 -> 1080, pasted at x=410 (crop x 740, pad 391.1)


def layer(name):
    im = Image.open(os.path.join(ST, name + ".png")).convert("RGBA").resize((SC, SC), Image.LANCZOS)
    a = np.array(im).astype(np.float32)
    full = np.zeros((H, W, 4), np.float32)
    full[:, X0:X0 + SC] = a[:, : W - X0]
    return full


def split_lr(full):
    """Split a two-blob layer into screen-left and screen-right: each connected piece goes to the
    nearest of the two biggest blobs (an x midline gave a strap of the left sole to the right foot, v1)."""
    m = (full[..., 3] > 2).astype(np.uint8)
    n, lab, stats, cent = cv2.connectedComponentsWithStats(m)
    big = sorted(range(1, n), key=lambda i: -stats[i, cv2.CC_STAT_AREA])[:2]
    big = sorted(big, key=lambda i: cent[i][0])
    dist = [cv2.distanceTransform((lab != b).astype(np.uint8), cv2.DIST_L2, 3) for b in big]
    left_mask = np.zeros(m.shape, bool)
    for i in range(1, n):
        comp = lab == i
        left_mask |= comp if dist[0][comp].min() <= dist[1][comp].min() else False
    left, right = full.copy(), full.copy()
    left[~left_mask] = 0
    right[left_mask] = 0
    return left, right


hair = layer("back hair")
for n in ["front hair", "face", "ears", "head", "eyewhite"]:
    l = layer(n)
    a = l[..., 3:4] / 255
    hair[..., :3] = hair[..., :3] * (1 - a) + l[..., :3] * a
    hair[..., 3] = np.maximum(hair[..., 3], l[..., 3])
neck = layer("neck")
shirt = layer("topwear")
armL, armR = split_lr(layer("handwear"))
shorts = layer("bottomwear")
legL, legR = split_lr(layer("legwear"))
footL, footR = split_lr(layer("footwear"))

# back -> front draw order (screen L = his left, seen from behind)
ORDER = [("legR", legR), ("legL", legL), ("footR", footR), ("footL", footL), ("shorts", shorts),
         ("neck", neck), ("shirt", shirt), ("armL", armL), ("armR", armR), ("hair", hair)]
names = [n for n, _ in ORDER]
alphas = np.stack([p[..., 3] for _, p in ORDER])  # (P,H,W)

hero = MATTE | (alphas.max(0) > 128)
# the art has a grey ghost outline beside his right leg and arm: matte pixels that no layer claims and
# that are grey (unsaturated, not dark hair) are background, not hero
_mx, _mn = SRC.max(2), SRC.min(2)
_grey = ((_mx - _mn) / np.maximum(_mx, 1) < 0.18) & (SRC.mean(2) > 70)
hero &= ~((alphas.max(0) <= 128) & _grey)
owner = np.full((H, W), -1, np.int32)
for i in range(len(ORDER)):  # later (front) overwrites
    owner[alphas[i] > 128] = i
owner[~hero] = -1
# hero pixels no layer claims (matte fringe): give them to the nearest claimed part
for _ in range(60):
    rest = hero & (owner < 0)
    if not rest.any():
        break
    grown = owner.copy()
    for i in range(len(ORDER)):
        d = cv2.dilate((owner == i).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
        grown[rest & d & (grown < 0)] = i
    owner = grown
hero &= owner >= 0
# the art also has a skin-coloured ghost outline beside his right leg: unclaimed pixels next to the legs
# and feet are that ghost, not him
claimed = alphas.max(0) > 128
near = cv2.dilate(claimed.astype(np.uint8), np.ones((7, 7), np.uint8)) > 0
low = np.zeros_like(hero); low[560:] = True
ghost = hero & ~claimed & ((owner <= 3) | (low & ~near))
hero &= ~ghost
owner[ghost] = -1
# the collar belongs to the shirt even where the hair layer overlaps it (hair lag tore the collar, v1)
_ys = np.arange(H)[:, None].repeat(W, 1)
_hi, _si = names.index("hair"), names.index("shirt")
_col = (owner == _hi) & (alphas[_si] > 128) & (_ys >= 150) & (SRC.mean(2) > 60)
owner[_col] = _si
Image.fromarray((hero * 255).astype(np.uint8)).save(os.path.join(CUT, "owned.png"))

meta = {"order": names, "parts": {}}
for i, (n, p) in enumerate(ORDER):
    own = owner == i
    rgb = p[..., :3].copy()
    a = p[..., 3].copy()
    # colour-correct hidden see-through pixels to the original (per-channel gain/offset on owned pixels)
    fit = own & (a > 200)
    if fit.sum() > 200:
        for c in range(3):
            A = np.stack([rgb[..., c][fit], np.ones(fit.sum())], 1)
            g, o = np.linalg.lstsq(A, SRC[..., c][fit], rcond=None)[0]
            rgb[..., c] = rgb[..., c] * g + o
    rgb[own] = SRC[own]
    a[own] = 255
    a[(owner >= 0) & (owner < i)] = 0  # never cover a pixel a part behind owns: rest pose stays the original
    # a part only keeps soft see-through alpha where it is hidden (inside the hero) or owned
    a[~hero & ~own] = np.minimum(a[~hero & ~own], 0)
    if n != "hair":  # drop stray disconnected bits (a strap curl split off the other foot, v1)
        k, lab, st, _ = cv2.connectedComponentsWithStats((a > 40).astype(np.uint8))
        if k > 2:
            jb = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
            near_main = cv2.dilate((lab == jb).astype(np.uint8), np.ones((13, 13), np.uint8)) > 0
            for j in range(1, k):
                if j != jb and not (near_main & (lab == j)).any():  # more than 6 px from the main body
                    a[cv2.dilate((lab == j).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0] = 0
    ys, xs = np.nonzero(a > 2)
    x0, x1, y0, y1 = xs.min() - 4, xs.max() + 5, ys.min() - 4, ys.max() + 5
    x0, y0 = max(x0, 0), max(y0, 0)
    out = np.dstack([np.clip(rgb, 0, 255), a])[y0:y1, x0:x1].astype(np.uint8)
    Image.fromarray(out, "RGBA").save(os.path.join(OUT, n + ".png"))
    meta["parts"][n] = {"bbox": [int(x0), int(y0), int(x1), int(y1)]}


def bottom_center(a, rows=12):
    ys, xs = np.nonzero(a > 128)
    yb = ys.max()
    sel = ys > yb - rows
    return float(xs[sel].mean()), float(yb)


def top_center(a, rows=12):
    ys, xs = np.nonzero(a > 128)
    yt = ys.min()
    sel = ys < yt + rows
    return float(xs[sel].mean()), float(yt)


# anchors (pixel coords): ankle = bottom of each leg layer; foot top; shoulders; hips
for side, leg, foot in [("L", legL, footL), ("R", legR, footR)]:
    meta["parts"]["leg" + side]["ankle"] = bottom_center(leg[..., 3])
    meta["parts"]["foot" + side]["top"] = top_center(foot[..., 3])
    ys, xs = np.nonzero(foot[..., 3] > 128)
    meta["parts"]["foot" + side]["floor"] = float(ys.max())

# limb drawing swap: the left limb is drawn pushing off (heel up, sole showing), the right limb planted.
# Each side gets the other limb's drawing (leg + foot as one unit) mirrored about the body centre line,
# so a planted left limb has a real ankle and a pushing-off right limb shows a sole.
def centre_at(a, y0, y1):
    ys, xs = np.nonzero(a[y0:y1] > 128)
    return float(xs.mean())


C = (centre_at(legL[..., 3], 640, 690) + centre_at(legR[..., 3], 640, 690)) / 2
meta["mirror_x"] = C


def mirror_part(src_name, new_name):
    img = np.array(Image.open(os.path.join(OUT, src_name + ".png")))
    x0, y0, x1, y1 = meta["parts"][src_name]["bbox"]
    nx0 = int(round(2 * C - x1))  # x' = 2C - x (pixel edges)
    Image.fromarray(np.ascontiguousarray(img[:, ::-1]), "RGBA").save(os.path.join(OUT, new_name + ".png"))
    meta["parts"][new_name] = {"bbox": [nx0, y0, nx0 + (x1 - x0), y1], "mirrored_from": src_name}


mirror_part("legR", "legL_plant")
mirror_part("footR", "footL_flat")
mirror_part("legL", "legR_push")
mirror_part("footL", "footR_sole")

# ---------- background plate: original everywhere, hero (and his floor reflection) filled ----------
pr = cv2.resize(np.array(Image.open(os.path.join(CUT, "plate_raw.png")).convert("RGB")), (720, 1080),
                interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
plate_full = SRC.copy()
plate_full[:, 600:1320] = pr

# reflection of his legs on the floor below the feet: darker than the matched plate
fill = cv2.dilate((hero | MATTE).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (51, 51))) > 0
ring = cv2.dilate(fill.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))) > 0
ring &= ~fill
ring[:, :600] = False
ring[:, 1320:] = False
# tone match plate_raw to the original on the ring (per channel gain/offset, robust: drop outliers)
matched = plate_full.copy()
for c in range(3):
    x, y = plate_full[..., c][ring], SRC[..., c][ring]
    keep = np.abs(x - y) < np.percentile(np.abs(x - y), 80)
    g, o = np.polyfit(x[keep], y[keep], 1)
    matched[..., c] = plate_full[..., c] * g + o

refl = np.zeros((H, W), bool)
refl[930:, 840:1080] = True
d = np.abs(SRC - matched).mean(2)
refl &= cv2.GaussianBlur(d, (0, 0), 3) > 14
refl = cv2.dilate(refl.astype(np.uint8), np.ones((9, 9), np.uint8)) > 0

# keep the kid at the desk: in his box only a thin dilation of the hero itself
kid = np.zeros((H, W), bool)
kid[600:850, 1015:1160] = True
thin = cv2.dilate((hero | MATTE).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0
mask = (fill & ~kid) | (thin & kid) | refl
soft = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 4)
soft = np.maximum(soft, cv2.dilate(hero.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float32))
soft = np.clip(soft, 0, 1)[..., None]
plate = SRC * (1 - soft) + matched * soft
# in the kid's box plate_raw invents a plant leaf and blurs his chair: inpaint that hole from the
# surrounding pixels instead (the original kid and chair on the right, the plate on the left)
kmask = (thin & kid).astype(np.uint8) * 255
kmask = cv2.dilate(kmask, np.ones((3, 3), np.uint8))
inp = cv2.inpaint(np.clip(plate, 0, 255).astype(np.uint8), kmask, 6, cv2.INPAINT_TELEA).astype(np.float32)
plate[kmask > 0] = inp[kmask > 0]
Image.fromarray(np.clip(plate, 0, 255).astype(np.uint8)).save(os.path.join(CUT, "plate.png"))
Image.fromarray((refl * 255).astype(np.uint8)).save(os.path.join(CUT, "refl_mask.png"))
meta["plate_note"] = "original S1-02i; hero + reflection filled from plate_raw, tone matched on a ring"
json.dump(meta, open(os.path.join(CUT, "parts.json"), "w"), indent=1)
print(json.dumps(meta, indent=1)[:2500])
