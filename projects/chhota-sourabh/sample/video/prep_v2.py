"""v2 art prep: register the new kid poses and build mouth-flap sets by pasting only the mouth.

The new kid drawings are redrawn per pose (legs drift up to 16 px between "closed" and "open"), so swapping whole
drawings at flap speed would jitter. Instead each talking set keeps ONE base drawing and pastes the other drawing's
mouth into a feathered ellipse (aligned on the face). A "half" mouth is the open mouth squashed to 55 % height.
Only mouth pixels are touched (connected non-skin parts near the mouth), so the nose and lines never double.

Run: ../../../../.venv-parler/bin/python prep_v2.py   (from video/; originals in ../art2, ../art untouched)
"""
from PIL import Image, ImageFilter
import numpy as np
import scipy.ndimage as ndi

ART2, ART, OUT = "../art2/", "../art/", "assets/"


def load(p):
    return Image.open(p).convert("RGBA")


def shift(im, dx, dy):
    out = Image.new("RGBA", im.size, (0, 0, 0, 0))
    out.paste(im, (dx, dy))
    return out


def skin_of(im, box):
    a = np.asarray(im.crop(box), np.int32)[..., :3]
    lum = a.mean(2)
    return np.median(a[lum > 150], 0)


def mouth_mask(im, box, core, thr=60):
    """Bool mask (full size) of the mouth: non-skin connected parts in `box` whose centroid lies in `core`."""
    a = np.asarray(im, np.int32)
    x0, y0, x1, y1 = box
    skin = skin_of(im, box)
    reg = a[y0:y1, x0:x1, :3]
    d = np.abs(reg - skin).sum(2)
    lab, n = ndi.label(d > thr)
    keep = np.zeros_like(lab, bool)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        cx, cy = xs.mean() + x0, ys.mean() + y0
        if core[0] <= cx <= core[2] and core[1] <= cy <= core[3] and len(xs) > 30:
            keep |= lab == i
    full = np.zeros(a.shape[:2], bool)
    full[y0:y1, x0:x1] = ndi.binary_fill_holes(keep)
    return full, skin


def mouth_set(base, src, off, box, core, squash=0.55):
    """(open, half) on `base` with the mouth of `src` moved by `off` (head registration src->base)."""
    bm, skin = mouth_mask(base, box, core)
    sbox = (box[0] - off[0], box[1] - off[1], box[2] - off[0], box[3] - off[1])
    score = (core[0] - off[0], core[1] - off[1], core[2] - off[0], core[3] - off[1])
    sm, _ = mouth_mask(src, sbox, score)
    # erase base mouth with flat skin (dilated so the anti-aliased edge goes too)
    er = ndi.binary_dilation(bm, iterations=4)
    clean = base.copy()
    fill = Image.new("RGBA", base.size, tuple(int(v) for v in skin) + (255,))
    clean.paste(fill, (0, 0), Image.fromarray((er * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)))
    # src mouth layer (dilated 2 px to keep its soft outline edge), moved onto base
    smd = ndi.binary_dilation(sm, iterations=2)
    m = Image.fromarray((smd * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    layer = src.copy(); layer.putalpha(m)
    layer = shift(layer, *off)
    opn = clean.copy(); opn.alpha_composite(layer)
    # half: the same mouth squashed vertically, top lip fixed
    ys, xs = np.where(smd)
    bb = (xs.min() + off[0], ys.min() + off[1], xs.max() + 1 + off[0], ys.max() + 1 + off[1])
    patch = layer.crop(bb)
    nh = max(3, int(round(patch.size[1] * squash)))
    patch = patch.resize((patch.size[0], nh), Image.LANCZOS)
    half = clean.copy(); half.alpha_composite(patch, (bb[0], bb[1] + int(round((bb[3] - bb[1]) * 0.12))))
    for im in (opn, half):
        im.putalpha(base.getchannel("A"))
    print(f"  base mouth px {bm.sum()}, src mouth px {sm.sum()}")
    return opn, half


def kid(name):
    return load(ART2 + name + ".png")


# pose registration to kid-scold-closed (head + feet bboxes measured; compromise so neither jumps much)
REG = {"down": (3, 0), "caught": (9, 2), "grin": (4, 3)}
# head offsets (alpha-mask match) src -> base for each flap pair
print("scold")
closed = kid("kid-scold-closed")
o, h = mouth_set(closed, kid("kid-scold-open"), (-2, 1), box=(440, 646, 580, 770), core=(470, 655, 550, 740))
closed.save(OUT + "k2-scold-0.png"); h.save(OUT + "k2-scold-1.png"); o.save(OUT + "k2-scold-2.png")
kid("kid-scold-blink").save(OUT + "k2-scold-blink.png")

print("down")
dc = kid("kid-scold-down-closed")
o, h = mouth_set(dc, kid("kid-scold-down"), (-3, 0), box=(430, 680, 580, 810), core=(450, 695, 560, 790))
for im, k in ((dc, 0), (h, 1), (o, 2)):
    shift(im, *REG["down"]).save(OUT + f"k2-down-{k}.png")

print("caught")
shift(kid("kid-caught"), *REG["caught"]).save(OUT + "k2-caught.png")

print("grin")
g = kid("kid-grin")
o, h = mouth_set(g, kid("kid-grin-talk"), (-1, -1), box=(440, 642, 600, 760), core=(480, 660, 570, 720))
for im, k in ((g, 0), (h, 1), (o, 2)):
    shift(im, *REG["grin"]).save(OUT + f"k2-grin-{k}.png")

print("mummy")
ms = load(ART + "mummy-smile.png")
o, h = mouth_set(ms, load(ART + "mummy-smile-talk.png"), (1, 1), box=(395, 395, 520, 510), core=(435, 425, 500, 500))
ms.save(OUT + "mum-smile-0.png"); h.save(OUT + "mum-smile-1.png"); o.save(OUT + "mum-smile-2.png")
print("done")
