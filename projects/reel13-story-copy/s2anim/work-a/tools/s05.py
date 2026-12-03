"""Shot 05: head locked (05a's head); the piece comes up to the mouth (low, mid), the bite (05a), closed chew (Codex
mouth over one lower-face zone, alternating with the plate mouth), the hand sets the piece back in the tin (dn1, dn2),
both hands bring the lid over (reach, carry, over), it seats (seat2) and is pressed (press2); the eyes stay half open,
then close slowly (e1, e2, 05b's closed eyes). Body patches = Codex in-place edits, kept only where they changed,
the face always the plate's. The tin and food are the plate's outside the hand matte. python s05.py check|build"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
O = WA / "out05"
P5 = plate("S2-05a"); P5b = plate("S2-05b")
CB = (390, 800, 670, 1080)
HEAD = ell(535, 880, 175, 178) & ~box(380, 940, 525, 1140)       # the head stays the plate (the hand box is free)
EYEZ = ell(455, 890, 54, 22) | ell(607, 890, 54, 22)
PIECE5 = (P5.max(2) < 70) & box(420, 940, 520, 1100)
MZ = ell(535, 972, 27, 15) & ~ndi.binary_dilation(PIECE5, iterations=3)
RING = box(420, 900, 650, 1060) & ~ndi.binary_dilation(MZ | EYEZ, iterations=5) & ~box(380, 940, 525, 1140)
TIN = box(285, 1292, 870, 1450)                                   # the open tin with the food
LEFT = box(0, 1250, 290, 1460)
TIN2 = box(280, 1255, 880, 1500)                                  # the closed tin incl. its bottom edge                                    # where the open lid lay
RINGF = box(0, 150, 941, 560) | box(0, 1520, 941, 1640)

def ed(n):
    E, info = align_full(P5, load(O / f"{n}.png"), RINGF, 12); print(n, info); return E

def skin(A):
    h = np.asarray(Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert("HSV")).astype(float)
    Hh, S, V = h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255
    return (Hh > 12) & (Hh < 40) & (S > 0.35) & (V > 0.35)

def body(E, base=P5, tin_lock=True, left_free=False, tin_free=False, extra=None, ymax=1560):
    zone = ~HEAD & box(0, 700, 941, 1560)
    if ymax < 1560:                                   # the cloth below ymax stays the base's, except hands and the tin
        sk = ndi.binary_fill_holes(ndi.binary_closing(skin(E) | skin(base), iterations=4))   # new and old arms
        lab, n = ndi.label(sk)
        if n:
            sz = ndi.sum(sk, lab, range(1, n + 1)); sk = np.isin(lab, 1 + np.where(sz > 4000)[0])   # hands/arms only
        sk = ndi.binary_dilation(sk, iterations=8)
        zone &= box(0, 0, 941, ymax) | sk | (TIN2 if tin_free else np.zeros_like(sk))
    m = diff_mask(base, E, zone, thr=20, grow=6, minsz=150, close=9)
    if tin_lock and not tin_free:                     # inside the tin: only the hands/arms (+ a margin) change
        hand = ndi.binary_dilation(ndi.binary_fill_holes(ndi.binary_closing(skin(E) | skin(base), iterations=4)), iterations=10)
        keep = TIN & ~hand
        if extra is not None:
            keep &= ~extra
        m &= ~keep
    if tin_free:                                      # the closed tin: Codex's whole tin, never a mix of two tins
        m |= TIN2 & ~ndi.binary_dilation(skin(base) & ~skin(E), iterations=2)
    return blend(base, E, m, 1.5)

D = {}
low, mid = ed("low"), ed("mid")
D["05-low"] = body(low); D["05-mid"] = body(mid); D["05-bite"] = P5.copy()
dn1, dn2 = ed("dn1"), ed("dn2")
D["05-dn1"] = body(dn1); D["05-dn2"] = body(dn2)
reach = ed("reach")
# the piece set back in the tin (reach's tin, where it differs from the plate near the food's left end)
PIECE = diff_mask(P5, reach, box(300, 1270, 560, 1420), thr=30, grow=3, minsz=200) & ~ndi.binary_dilation(skin(reach), iterations=6)
D["05-reach"] = body(reach, extra=PIECE)
base_p = blend(P5, reach, PIECE, 1.5)                 # plate + piece in the tin
LC = ed("leftclean")
base_p = blend(base_p, LC, box(0, 1225, 292, 1480), 3.0)   # the lid gone from the cloth
for n in ("carry", "over"):
    E = ed(n)
    D["05-" + n] = body(E, base=base_p, ymax=1350 if n == "carry" else 1305)
for n in ("seat2", "press2"):
    if (O / f"{n}.png").exists():
        E = ed(n); D["05-" + n[:-1]] = body(E, base=base_p, tin_free=True, ymax=1290)
# mouths and eyes (face crops pasted in fixed zones)
chew, i1 = crop_edit(P5, O / "m-chew.png", CB, RING, 8); print("chew", i1)
E1, i2 = crop_edit(P5, O / "e1.png", CB, RING, 8); E2, i3 = crop_edit(P5, O / "e2.png", CB, RING, 8); print("eyes", i2, i3)
def mouth(A): return blend(A, chew, MZ, 1.5)
def eyes(A, E): return blend(A, E, EYEZ, 1.5)
D["05-bite-chew"] = mouth(P5); D["05-dn1-chew"] = mouth(D["05-dn1"]); D["05-dn2-chew"] = mouth(D["05-dn2"])
if "05-press" in D:
    pr = D["05-press"]
    D["05-e1"] = eyes(pr, E1); D["05-e2"] = eyes(pr, E2); D["05-ec"] = eyes(pr, P5b)
TL = [("05-low", 15.27), ("05-mid", 15.467), ("05-bite", 15.667), ("05-bite-chew", 15.8), ("05-bite", 16.033),
      ("05-bite-chew", 16.267), ("05-bite", 16.5), ("05-bite-chew", 16.733), ("05-dn1", 16.9), ("05-dn1-chew", 17.0),
      ("05-dn2-chew", 17.133), ("05-dn2", 17.267), ("05-reach", 17.45), ("05-carry", 17.633), ("05-over", 17.867),
      ("05-seat", 18.067), ("05-press", 18.2), ("05-e1", 18.7), ("05-e2", 18.9), ("05-ec", 19.1)]
if __name__ == "__main__":
    if sys.argv[1] == "check":
        for k in D: save(WA / "c05" / f"{k}.png", D[k]) if (WA / "c05").exists() or (WA / "c05").mkdir() is None else None
    else:
        TL = [t for t in TL if t[0] in D]
        seq = write_shot("05", D, TL); print(len(seq), "entries")
