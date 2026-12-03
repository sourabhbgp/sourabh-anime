"""Shot 62 (S6-02a two-shot, 42.57-44.7): nearly still. The boy (small smile, eyes still wet, not red) blinks once
43.3; the bully (sulking, arms crossed) blinks once, slower, 43.9. Eyes only, the plate everywhere else.
python s62.py check|build"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lib import *  # noqa

import os
O = Path(os.environ.get("B_OUT62", WB / "out62"))
P = plate("S6-02a")
BOY, BUL = (170, 640, 410, 880), (580, 680, 800, 900)
EB = ell(253, 749, 27, 22) | ell(322, 748, 27, 22)
_lum = P.mean(2)
HAIR = (_lum < 80) & (((YY < 739) | ((XX > 271) & (XX < 285)) | (XX < 232)) & (XX < 290) | (YY < 731) & (XX >= 290))
HAIR = ndi.binary_dilation(HAIR, iterations=1)                 # the plate's hair strands over his eyes stay the plate
EB = EB & ~HAIR
EU = ell(662, 778, 32, 15) | ell(740, 763, 28, 15)
RB = box(200, 690, 380, 800) & ~ndi.binary_dilation(EB, iterations=5)
RU = box(610, 720, 790, 830) & ~ndi.binary_dilation(EU, iterations=5)
sh = shot("62"); T0, T1 = sh["start"], sh["end"]


def e(name, cb, zone, ring):
    F, info = crop_edit(P, O / name, cb, ring, 8)
    print(f"  {name}: {info}")
    return F, zone


BD = {s: e(f"boy-{s}.png", BOY, EB, RB) for s in ("half", "closed")}
UD = {s: e(f"bully-{s}.png", BUL, EU, RU) for s in ("half", "closed")}
BOYT = [(T0, "open"), (43.3, "half"), (43.367, "closed"), (43.467, "half"), (43.533, "open")]
BULT = [(T0, "open"), (43.9, "half"), (43.967, "closed"), (44.1, "half"), (44.2, "open")]   # slower, sulky
D, TL = {}, []
for t in sorted({t for tr in (BOYT, BULT) for t, _ in tr}):
    b, u = at(BOYT, t), at(BULT, t)
    name = f"boy-{b}-bully-{u}"
    if name not in D:
        A = P.copy()
        if b != "open":
            A = blend(A, BD[b][0], EB, 1.5)
        if u != "open":
            A = blend(A, UD[u][0], EU, 1.5)
        D[name] = A
    beat = "start" if t == T0 else (f"boy {b}" if any(abs(t - x) < 1e-3 for x, _ in BOYT) else f"bully {u}")
    TL.append((name, t, beat))
for n, A in D.items():
    assert_local(P, A, EB | EU, n)

if __name__ == "__main__":
    if sys.argv[1] == "check":
        for x in TL:
            print(x)
        strip([D[n] for n in ("boy-open-bully-open", "boy-half-bully-open", "boy-closed-bully-open")], (200, 700, 380, 820), 4, WB / "chk/c62-boy.png")
        strip([D[n] for n in ("boy-open-bully-open", "boy-open-bully-half", "boy-open-bully-closed")], (610, 720, 790, 840), 4, WB / "chk/c62-bully.png")
    else:
        seq = write_shot("62", D, TL); print(len(seq), "entries", len(D), "drawings")
