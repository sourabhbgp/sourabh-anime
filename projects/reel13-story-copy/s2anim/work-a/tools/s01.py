"""Shot 01: clips flick open, the lid + hands + bare forearms (one rigid group from Codex key K0) rise and leave the
frame top-left, over the open-tin base (Codex 'open', pixel-locked to S2-01a outside the tin's inside and under the
group).  python s01.py mask | build"""
import sys, json, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
O = WA / "out01"
A0 = plate("S2-01a")
LIDPOLY = [(165, 403), (780, 398), (822, 418), (850, 468), (872, 600), (892, 750), (907, 850), (893, 878), (855, 893),
           (470, 918), (100, 899), (52, 886), (32, 862), (42, 760), (68, 600), (108, 462), (130, 424)]

def hsv(a):
    h = np.asarray(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("HSV")).astype(float)
    return h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255

def masks():
    K0 = load(O / "K0.png")
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon(LIDPOLY, fill=255); lid = np.asarray(im) > 0
    Hh, S, V = hsv(K0)
    skin = (Hh > 15) & (Hh < 40) & (S > 0.3) & (V > 0.3) & ((XX < 285) | (XX > 755)) & (YY < 1000)
    skin = ndi.binary_fill_holes(ndi.binary_closing(skin, iterations=3)); skin = ndi.binary_opening(skin, iterations=2)
    lab, n = ndi.label(skin); top = set(np.unique(lab[:6])) - {0}; arms = np.isin(lab, list(top))
    arms = ndi.binary_fill_holes(ndi.binary_closing(arms, iterations=4))
    return K0, lid, arms

if __name__ == "__main__" and sys.argv[1] == "mask":
    K0, lid, arms = masks()
    G = ndi.binary_dilation(lid | arms, iterations=2)
    np.save(O / "G.npy", G); np.save(O / "arms.npy", arms); np.save(O / "lid.npy", lid)
    ov = K0.copy(); ov[G] = ov[G] * .5 + np.array([0, 255, 0]) * .5
    save(O / "mask-check.png", ov)

def clip_patch(src, base, side):
    E, info = align_full(A0, load(O / src), box(0, 1150, 941, 1500), 10)
    z = box(0, 820, 95, 1130) if side == "L" else box(846, 820, 941, 1130)
    m = diff_mask(A0, E, z, thr=24, grow=3, minsz=30)
    print(src, side, info, int(m.sum()))
    return blend(base, E, m, 1.2), m, E

def place(arr, dx, dy):                  # content moved by dx (left < 0) and up by dy (> 0); edges clamped
    h, w = arr.shape[:2]
    ys = np.clip(np.arange(H) + dy, 0, h - 1); xs = np.clip(np.arange(W) - dx, 0, w - 1)
    return arr[ys][:, xs]

if __name__ == "__main__" and sys.argv[1] == "build":
    K0, lid, arms = load(O / "K0.png"), np.load(O / "lid.npy"), np.load(O / "arms.npy")
    G = np.load(O / "G.npy")
    OP, info = align_full(A0, load(O / "open.png"), box(0, 1150, 941, 1500), 14); print("open", info)
    im = Image.new("L", (W, H), 0)
    ImageDraw.Draw(im).polygon(LIDPOLY[:9] + [(880, 1090), (470, 1100), (60, 1090)] + LIDPOLY[11:], fill=255)
    tin = np.asarray(im) > 0
    M = ndi.binary_dilation(G, iterations=10) | (diff_mask(A0, OP, box(0, 0, 941, 1130), thr=22, grow=3) & tin)
    sl = diff_mask(A0, K0, box(0, 0, 330, 700) | box(640, 0, 941, 700), thr=30, grow=6)   # the plate's grey sleeves
    M |= sl
    base = blend(A0, OP, M, 2.0)
    # clips: half then open, left (0.22) then right (0.55); once open they stay open in the base
    bLh, _, _ = clip_patch("clipshalf.png", base, "L"); bLo, mL, EL = clip_patch("clipsopen.png", base, "L")
    bRh, _, _ = clip_patch("clipshalf.png", bLo, "R"); bLR, mR, ER = clip_patch("clipsopen.png", bLo, "R")
    Gf = ndi.gaussian_filter(G.astype(np.float32), 1.0)
    def grp(b, dx=0, dy=0):
        m = place(Gf, dx, dy)[..., None]
        return b * (1 - m) + place(K0, dx, dy) * m
    D = [("01-c0", 0.0, grp(base)), ("01-cLh", 0.2, grp(bLh)), ("01-cLo", 0.267, grp(bLo)),
         ("01-cRh", 0.533, grp(bRh)), ("01-cRo", 0.6, grp(bLR))]
    path = [(0.967, 0, 6), (1.033, 0, 22), (1.1, -2, 55), (1.167, -4, 105), (1.233, -6, 175), (1.3, -8, 250),
            (1.367, -10, 320), (1.433, -12, 362), (1.5, -14, 385), (1.567, -17, 400), (1.633, -24, 425),
            (1.7, -50, 480), (1.767, -100, 570), (1.833, -170, 690), (1.9, -255, 830), (1.967, -350, 990)]
    for i, (t, dx, dy) in enumerate(path):
        D.append((f"01-l{i:02d}", t, grp(bLR, dx, dy)))
    D.append(("01-open", 2.033, bLR))
    save(O / "base.png", base); save(O / "baseLR.png", bLR)
    seq = write_shot("01", {n: a for n, _, a in D}, [(n, t) for n, t, _ in D])
    print(len(seq), "drawings")
