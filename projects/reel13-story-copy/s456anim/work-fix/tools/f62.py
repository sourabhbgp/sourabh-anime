"""62: the boy's dabba OPEN (parathas partly eaten, lid flat on the cloth to its left, hands either side), as in 61.
Only the boy's desk top, forearms and hands change (Codex edit of S6-02a, registered, diff matte); his face and the
blink drawings are untouched. Optional second patch: the classmate between the two heads looks down (not at us)."""
import shutil
from fx import *
SH = S4 / "shots/62"; ORIG = S4 / "work-fix/orig62"
NAMES = ["boy-open-bully-open", "boy-half-bully-open", "boy-closed-bully-open", "boy-open-bully-half",
         "boy-open-bully-closed"]
if __name__ == "__main__":
    ORIG.mkdir(exist_ok=True)
    for n in NAMES:
        if not (ORIG / f"{n}.png").exists():
            shutil.copy2(SH / f"{n}.png", ORIG / f"{n}.png")
    P = load(PRJ / "board/frames/S6-02a.png"); H, W = P.shape[:2]
    zone = box(H, W, 0, 860, 470, 1120)
    E, info = reg(P, RAW / "62a-open.png", ~ndi.binary_dilation(zone, iterations=40) & ~box(H, W, 0, 500, 470, 860))
    m = changed(P, E, zone, thr=22, grow=8, close=10, minsz=300)
    print("62a", info, "matte", int(m.sum()))
    cm = None
    if (RAW / "62-class.png").exists():                    # classmate crop edit (box CB), registered on its ring
        from PIL import Image
        CB = (380, 600, 600, 820)
        Ec = P.copy()
        Ec[CB[1]:CB[3], CB[0]:CB[2]] = np.asarray(Image.open(RAW / "62-class.png").convert("RGB").resize(
            (CB[2] - CB[0], CB[3] - CB[1]), Image.LANCZOS)).astype(np.float32)
        ring = box(H, W, CB[0] + 6, CB[1] + 6, CB[2] - 6, CB[3] - 6) & ~box(H, W, CB[0] + 40, CB[1] + 40, CB[2] - 40, CB[3] - 40)
        d, dx, dy = comp.best_shift(P, Ec, ring, 8); Ec = comp.shift(Ec, dx, dy); Ec += (P[ring] - Ec[ring]).mean(0)
        czone = box(H, W, CB[0] + 20, CB[1] + 20, CB[2] - 20, CB[3] - 20)
        cm = changed(P, Ec, czone, thr=18, grow=4, close=4, minsz=60)
        print("class", (dx, dy, round(float(d), 1)), int(cm.sum()))
    outs = []
    for n in NAMES:
        A = load(ORIG / f"{n}.png")
        D = blend(A, E, m, 2.5)
        if cm is not None:
            D = blend(D, Ec, cm, 2.0)
        save(SH / f"{n}.png", D)
        outs += [A, D]
    sheet(outs[:2], (0, 560, 941, 1200), CHK / "f62.jpg", 0.6)
