"""Shot 05 face parts on S3-05a (dry): mouths and blink as crop edits (imported by s05.py)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from b import *  # noqa
O5 = WB / "out05"
P5 = plate("S3-05a")
CB5 = (110, 680, 390, 960)
M5 = ell(262, 846, 30, 18)
E5 = ell(200, 784, 40, 30) | ell(292, 770, 32, 25)
R5 = box(120, 800, 390, 910) & ~ndi.binary_dilation(M5 | E5, iterations=6)


def take5(edit, zone):
    F, info = crop_edit(P5, O5 / edit, CB5, R5, 10)
    print(f"  {edit}: {info}")
    return F, zone


FACE5 = {s: take5(f"m-{s}.png", M5) for s in ("slight", "aa", "ee", "o")}
FACE5.update({"e" + s: take5(f"e-{s}.png", E5) for s in ("half", "closed")})
# fix round 1: bigger 'you' (o2) and 'ee' (ee2) for phone size, if drawn (work-b/fix1)
for s in ("o2", "ee2"):
    fx = WB / "fix1" / f"m05-{s}.png"
    if fx.exists():
        F, info = crop_edit(P5, fx, CB5, R5, 10); print(f"  m05-{s}: {info}"); FACE5[s] = (F, M5)


def put(base, *keys):
    out = base.copy()
    for k in keys:
        F, z = FACE5[k]
        out = blend(out, F, z, 1.5)
    return out
