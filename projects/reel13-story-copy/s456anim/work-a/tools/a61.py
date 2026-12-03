"""Shot 61 helpers (plates 940x1672): Codex crop edits registered + colour matched, pasted in fixed feathered zones."""
import sys, json, numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as ndi
WA = Path(__file__).resolve().parents[1]; S456 = WA.parent; PRJ = S456.parent; ROOT = PRJ.parents[1]
sys.path.insert(0, str(PRJ / "s2anim/work-a/tools"))
import comp  # noqa
BOARD = PRJ / "board/frames"
H, W = 1672, 940
YY, XX = np.mgrid[:H, :W]
FB = (260, 640, 660, 1040)          # face crop box (in/f-*.png)
HB = (0, 760, 600, 1360)            # hand crop box (in/h-d.png)


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)


def plate(c):
    return load(BOARD / f"S6-01{c}.png")


def save(p, A):
    Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8)).save(p)


def ell(cx, cy, rx, ry):
    return (((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2) <= 1


def box(x0, y0, x1, y1):
    z = np.zeros((H, W), bool); z[y0:y1, x0:x1] = True; return z


def crop_edit(ref, edit, cb, ring, search=10):
    E = Image.open(edit).convert("RGB").resize((cb[2] - cb[0], cb[3] - cb[1]), Image.LANCZOS)
    F = ref.copy(); F[cb[1]:cb[3], cb[0]:cb[2]] = np.asarray(E).astype(np.float32)
    rz = ring.copy(); rz[::2] = False
    d, dx, dy = comp.best_shift(ref, F, rz, search)
    F2 = comp.shift(F, dx, dy)
    F2 = F2 + (ref[ring] - F2[ring]).mean(0)
    return F2, (dx, dy, round(float(d), 1))


def blend(base, top, mask, feather=2.0):
    m = ndi.gaussian_filter(mask.astype(np.float32), feather)[..., None] if feather else mask[..., None].astype(np.float32)
    return base * (1 - m) + top * m


def assert_local(base, A, zone, name, grow=8):
    outside = ~ndi.binary_dilation(zone, iterations=grow)
    d = np.abs(np.clip(A + .5, 0, 255).astype(int) - np.clip(base + .5, 0, 255).astype(int)).max(2)
    m = d[outside].max()
    assert m <= 1, f"{name}: max diff outside zone {m}"
