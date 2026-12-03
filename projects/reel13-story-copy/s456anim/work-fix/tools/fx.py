"""Fix round 1 (Part DRAW) helpers: register a full-frame Codex edit onto a drawing (scale to the plate, integer shift
on the unchanged area, colour offset), keep only what really changed inside a zone, feathered (no paste box)."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
S4 = Path(__file__).resolve().parents[2]
PRJ = S4.parent
sys.path.insert(0, str(PRJ / "s3anim/work-a/tools"))
import comp  # noqa
RAW, CHK = S4 / "work-fix/raw", S4 / "work-fix/chk"


def load(p):
    return np.asarray(Image.open(p).convert("RGB")).astype(np.float32)


def save(p, A):
    Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8)).save(p)


def box(H, W, x0, y0, x1, y1):
    z = np.zeros((H, W), bool); z[max(y0, 0):y1, max(x0, 0):x1] = True; return z


def poly(H, W, pts):
    from PIL import ImageDraw
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon(pts, fill=255); return np.asarray(im) > 0


def reg(base, edit, ok, search=14):
    """edit (path) -> base size, best integer shift on ok (bool), colour offset on ok"""
    H, W = base.shape[:2]
    E = np.asarray(Image.open(edit).convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
    r = ok.copy(); r[::2] = False; r[:, ::2] = False
    d, dx, dy = comp.best_shift(base, E, r, search)
    E = comp.shift(E, dx, dy)
    E = E + (base[ok] - E[ok]).mean(0)
    return E, (dx, dy, round(float(d), 1))


def changed(A, E, zone, thr=24, grow=6, close=6, minsz=300, fill=True):
    df = (np.abs(A - E).max(2) > thr) & zone
    df = ndi.binary_opening(df, iterations=1)
    df = ndi.binary_closing(df, iterations=close)
    if fill:
        df = ndi.binary_fill_holes(df)
    lab, n = ndi.label(df)
    if n:
        sz = ndi.sum(df, lab, range(1, n + 1)); df = np.isin(lab, 1 + np.where(sz > minsz)[0])
    return ndi.binary_dilation(df, iterations=grow) & zone


def blend(A, E, m, feather=2.5):
    k = ndi.gaussian_filter(m.astype(np.float32), feather)[..., None]
    return A * (1 - k) + E * k


def sheet(arrs, box_, out, scale=1.0):
    x0, y0, x1, y1 = box_
    ims = [Image.fromarray(np.clip(a[y0:y1, x0:x1] + .5, 0, 255).astype(np.uint8)) for a in arrs]
    w, h = round((x1 - x0) * scale), round((y1 - y0) * scale)
    s = Image.new("RGB", (w * len(ims), h))
    for i, im in enumerate(ims):
        s.paste(im.resize((w, h), Image.LANCZOS), (i * w, 0))
    s.save(out)
