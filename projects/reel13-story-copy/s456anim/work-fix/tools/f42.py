"""42: bare forearms (short beige sleeves, off frame) on a0, i1, i2, b; only the arm zone changes."""
import shutil, sys
from fx import *
sys.path.insert(0, str(S4 / "work-b/tools"))
SH = S4 / "shots/42"; ORIG = S4 / "work-fix/orig42"
ARMS = {   # the arm polygons of work-b/tools/s42.py POLY (sleeves + hands), plate px
    "a0": [[(0, 0), (105, 0), (140, 230), (190, 330), (195, 700), (0, 730)],
           [(785, 0), (941, 0), (941, 770), (770, 770), (760, 330), (780, 200)]],
    "i1": [[(0, 0), (100, 0), (140, 180), (182, 320), (182, 652), (0, 682)],
           [(780, 0), (941, 0), (941, 652), (820, 642), (768, 452), (758, 300), (785, 150)]],
    "i2": [[(0, 0), (200, 0), (240, 120), (330, 128), (347, 232), (300, 312), (170, 302), (100, 272), (0, 282)],
           [(768, 0), (941, 0), (941, 242), (830, 262), (768, 182), (758, 80)]],
    "b": [[(0, 0), (452, 0), (455, 140), (385, 205), (358, 250), (290, 250), (170, 212), (110, 162), (0, 172)]],
}
if __name__ == "__main__":
    ORIG.mkdir(exist_ok=True)
    outs = []
    for n in ARMS:
        if not (ORIG / f"{n}.png").exists():
            shutil.copy2(SH / f"{n}.png", ORIG / f"{n}.png")
        A = load(ORIG / f"{n}.png"); H, W = A.shape[:2]
        zone = np.zeros((H, W), bool)
        for p in ARMS[n]:
            zone |= poly(H, W, p)
        zone = ndi.binary_dilation(zone, iterations=14)
        E, info = reg(A, RAW / f"42-{n}.png", ~ndi.binary_dilation(zone, iterations=30) & (np.arange(H)[:, None] > 200))
        m = changed(A, E, zone, thr=26, grow=6, close=8, minsz=400)
        grey = ((A.max(2) - A.min(2)) < 45) & (A.mean(2) > 50) & zone & (np.arange(H)[:, None] < 330)
        m |= ndi.binary_dilation(grey, iterations=4) & zone   # every leftover bit of grey sleeve (frays)
        if n == "b":
            m |= box(H, W, 50, 150, 150, 225)                 # the last fray tuft under the wrist
        D = blend(A, E, m, 2.5)
        far = ~ndi.binary_dilation(m, iterations=12)
        assert np.abs(D - A)[far].max() <= 1
        save(SH / f"{n}.png", D)
        print(n, info, "matte", int(m.sum()))
        outs += [A, D]
    sheet(outs, (0, 0, 941, 800), CHK / "f42.jpg", 0.3)
