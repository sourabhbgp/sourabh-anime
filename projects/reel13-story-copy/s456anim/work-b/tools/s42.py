"""Shot 42 (S4-02 top view, 8.2-10.3): the lid lifts off. ONE background for every drawing: CL = S4-02b with its lid
and hand removed (Codex clean, used only where they were). Each drawing = CL + that drawing's lid, hands and sleeves
(segmented by difference from CL), so the box, food, cloth and desk never change. Start = S4-02a's lid, hands and
sleeves (their pixels) on CL; end = S4-02b exactly. python s42.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa

import os
O = Path(os.environ.get("B_OUT42", WB / "out42"))
A2, B2 = plate("S4-02a"), plate("S4-02b")
TOP = YY < 940                                                  # the lid and hands never go below the box front
CLr, info = align_full(B2, O / "clean.png", box(0, 1000, W, H), 10)
print("clean", info)


from PIL import ImageDraw
POLY = {   # lid + hands + sleeves per drawing, measured on gridded views (chk/g42*.png), about 10 px outside the edges
    "a0": [[(20, 395), (910, 395), (910, 948), (20, 948)],
           [(0, 0), (105, 0), (140, 230), (190, 330), (195, 700), (0, 730)],
           [(785, 0), (941, 0), (941, 770), (770, 770), (760, 330), (780, 200)]],
    "i1": [[(40, 420), (165, 362), (790, 348), (897, 410), (902, 722), (862, 808), (80, 818), (35, 722)],
           [(0, 0), (100, 0), (140, 180), (182, 320), (182, 652), (0, 682)],
           [(780, 0), (941, 0), (941, 652), (820, 642), (768, 452), (758, 300), (785, 150)]],
    "i2": [[(78, 250), (128, 198), (742, 178), (852, 228), (862, 522), (812, 592), (180, 688), (93, 652), (73, 330)],
           [(0, 0), (200, 0), (240, 120), (330, 128), (347, 232), (300, 312), (170, 302), (100, 272), (0, 282)],
           [(768, 0), (941, 0), (941, 242), (830, 262), (768, 182), (758, 80)]],
}


POLY["b"] = [[(70, 230), (125, 168), (765, 100), (868, 155), (885, 525), (835, 585), (170, 672), (92, 650), (70, 560)],
             [(0, 0), (452, 0), (455, 140), (385, 205), (358, 250), (290, 250), (170, 212), (110, 162), (0, 172)]]


def objects(A, name):
    im = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(im)
    for poly in POLY[name]:
        d.polygon(poly, fill=255)
    m = np.asarray(im) > 0
    print(f"  {name}: matte {int(m.sum())}")
    return m


def drawing(A, m):
    return blend(CL, A, m, 3.0)


def edit(name):
    E, info = align_full(B2, O / name, box(0, 1150, W, H), 12)
    print(f"  {name}: {info}")
    return E


OBJ_B = objects(B2, "b")                                       # 02b's lid + hand
CL = blend(B2, CLr, ndi.binary_dilation(OBJ_B, iterations=6), 4.0)   # 02b everywhere except under its lid/hand
MA = objects(A2, "a0")
D = {"a0": drawing(A2, MA)}
for k in ("i0", "i1", "i2"):
    if (O / f"{k}.png").exists():
        E = edit(f"{k}.png")
        if k in POLY:
            D[k] = drawing(E, objects(E, k))
D["b"] = B2
sh = shot("42"); T0 = sh["start"]
ORDER = [("a0", T0, "02a: both hands on the lid, a crack open"), ("i0", 8.333, "the far edge rises"),
         ("i1", 8.467, "lid a third up, tilting"), ("i2", 8.633, "lid two thirds up, his left hand (picture right) lets go"),
         ("b", 8.8, "02b: lid held up at the top, held")]
TL = [x for x in ORDER if x[0] in D]
for n, A in D.items():
    assert np.abs(A[960:] - B2[960:]).max() <= 1, n             # below the box front: always the plate

if __name__ == "__main__":
    if sys.argv[1] == "check":
        cv = Image.new("RGB", (len(TL) * 314, 558))
        for i, (n, t, b) in enumerate(TL):
            cv.paste(Image.fromarray(np.clip(D[n] + .5, 0, 255).astype(np.uint8)).resize((314, 558)), (i * 314, 0))
        cv.save(WB / "chk/c42.png")
        for x in TL:
            print(x)
    else:
        seq = write_shot("42", D, TL); print(len(seq), "entries", len(D), "drawings")
