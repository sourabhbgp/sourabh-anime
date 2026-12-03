"""Shot 03: KID2 rises (03a, rise), swings the arm (armA, armB) into 03b and holds the point; lip sync on 03b's locked
head (Codex face-crop mouths over one lower-face zone), one blink. The boy and the two kids behind are 03b's
pixels in every drawing (KID2 matted over the Codex clean plate for the 03a-pose drawings).
python s03.py check | build"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
O = WA / "out03"
B3 = plate("S2-03b"); A3 = plate("S2-03a")
CB = (530, 520, 790, 780); CA = (590, 640, 850, 900)
LZ = ell(650, 713, 50, 47)                                  # lower face: the whole plate mouth + chin, to the collar
EZ = ell(612, 663, 31, 27) | ell(667, 644, 33, 28)        # the two lenses (rims included)
RING = box(560, 600, 740, 700) & ~ndi.binary_dilation(LZ | EZ, iterations=4)

def face(edit, zone, ref=B3, cb=CB, ring=RING):
    F, info = crop_edit(ref, O / edit, cb, ring, 8)
    print(edit, info)
    return F, zone

def lay(base, *patches):
    out = base.copy()
    for F, z in patches:
        out = blend(out, F, z, 2.0)
    return out

if __name__ == "__main__":
    M = {s: face(f"m-{s}.png", LZ) for s in ("closed", "slight", "o", "ee")}
    M["aa"] = (B3, LZ)
    EY = {s: face(f"e-{s}.png", EZ) for s in ("half", "closed")}
    if sys.argv[1] == "check":
        tiles = []
        for s in ("closed", "slight", "o", "ee", "aa"):
            im = Image.fromarray(np.clip(lay(B3, M[s]), 0, 255).astype(np.uint8))
            tiles.append(im.crop((585, 600, 725, 780)).resize((420, 540), Image.LANCZOS))
            tiles.append(im.resize((int(W * .383), int(H * .383)), Image.LANCZOS).crop((200, 200, 300, 330)).resize((200, 260)))
        for s in ("half", "closed"):
            im = Image.fromarray(np.clip(lay(B3, EY[s]), 0, 255).astype(np.uint8))
            tiles.append(im.crop((585, 600, 725, 780)).resize((420, 540), Image.LANCZOS))
        c = Image.new("RGB", (sum(t.size[0] + 6 for t in tiles), 540), "red"); x = 0
        for t in tiles:
            c.paste(t, (x, 0)); x += t.size[0] + 6
        c.save(WA / "c03-mouths.png")
    CL, i1 = align_full(B3, load(O / "clean.png"), box(0, 0, 941, 500) | box(0, 1100, 941, 1672), 10); print("clean", i1)
    def kidm(src, zone, thr=18, grow=2):
        d = (np.abs(src - CL).max(2) > thr) & zone
        d = ndi.binary_opening(d, iterations=2); d = ndi.binary_closing(d, iterations=8); d = ndi.binary_fill_holes(d)
        lab, n = ndi.label(d)
        if n:
            sz = ndi.sum(d, lab, range(1, n + 1)); d = lab == (1 + int(np.argmax(sz)))
        return ndi.binary_dilation(d, iterations=grow) & zone
    K2b = kidm(B3, box(470, 480, 900, 1030), grow=5)
    K2b |= ndi.binary_dilation(K2b, iterations=16) & (YY < 700) & box(470, 480, 900, 1030)   # the thin curl tips on the board
    BC = blend(B3, CL, K2b, 1.5)                               # 03b without KID2 (the boy and the two kids are 03b's)
    ZA = box(480, 560, 840, 1012) & ~box(806, 760, 941, 1100)
    LZA = ell(722, 836, 48, 45)
    RA = box(640, 720, 810, 800) & ~ndi.binary_dilation(LZA, iterations=4)
    a_cl = blend(A3, crop_edit(A3, O / "a-m-closed.png", CA, RA, 8)[0], LZA, 2.0)
    RI, i2 = align_full(A3, load(O / "rise.png"), box(0, 0, 941, 450) | box(0, 1150, 941, 1672), 10); print("rise", i2)
    def kid(src):
        m = kidm(src, ZA)
        blue = (src[..., 2] > src[..., 0] + 8) & (XX > 778) & (YY > 860)          # 03a's girl's shoulder next to his hand
        m &= ~ndi.binary_dilation(blue, iterations=2)
        return blend(BC, src, m, 1.2), m
    D = {}
    D["03-a-closed"], mA = kid(a_cl)
    D["03-a-open"], _ = kid(A3)
    D["03-rise"], _ = kid(RI)
    ZB = box(400, 700, 760, 1000)                              # the pointing arm's sweep
    for n in ("armA", "armB"):
        E, info = align_full(B3, load(O / f"{n}.png"), box(0, 0, 941, 480) | box(0, 1150, 941, 1672), 10); print(n, info)
        m = diff_mask(B3, E, ZB, thr=28, grow=4, minsz=200, close=5)
        # where the plate's arm was and the new arm is not: show the clean background
        old = K2b & ZB & ~kidm(E, box(400, 480, 900, 1030) & ~box(800, 760, 941, 1100), grow=0)
        D["03-" + n] = blend(blend(B3, BC, old, 1.2), E, m, 1.2)
    def b3(mouth, eye=None):
        out = lay(B3, M[mouth]) if mouth != "aa" else B3.copy()
        return lay(out, EY[eye]) if eye else out
    for s in ("closed", "slight", "o", "ee", "aa"):
        D["03-b-" + s] = b3(s)
    D["03-b-closed-eh"] = b3("closed", "half"); D["03-b-closed-ec"] = b3("closed", "closed")
    TL = [("03-a-closed", 4.93), ("03-a-open", 5.033), ("03-rise", 5.167), ("03-armA", 5.267), ("03-armB", 5.367),
          ("03-b-slight", 5.467), ("03-b-closed", 5.533),
          ("03-b-aa", 5.7), ("03-b-slight", 5.8), ("03-b-closed", 5.867), ("03-b-ee", 5.933), ("03-b-slight", 6.033),
          ("03-b-o", 6.1), ("03-b-slight", 6.3), ("03-b-closed", 6.367),
          ("03-b-closed-eh", 6.433), ("03-b-closed-ec", 6.5), ("03-b-closed-eh", 6.6), ("03-b-closed", 6.667),
          ("03-b-ee", 6.733), ("03-b-slight", 6.833), ("03-b-aa", 6.933), ("03-b-slight", 7.067), ("03-b-aa", 7.133)]
    if sys.argv[1] == "build":
        seq = write_shot("03", D, TL); print(len(seq), "entries", len(D), "drawings")
        np.save(O / "mA.npy", mA)
