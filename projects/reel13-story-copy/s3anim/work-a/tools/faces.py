"""Scene 3 Agent A: Maa's face sets on the locked heads of 02a, 03a, 03b. Codex face-crop edits pasted back
registered + colour matched, each inside ONE fixed zone per feature (lower face for mouths, the two eyes for lids).
python faces.py check <02|03a|03b>  -> chk-<id>.png (each state at 300% + at phone size)"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); from a import *
O = WA / "out"
CB = {"02": (550, 470, 810, 730), "03a": (200, 520, 600, 920), "03b": (200, 520, 600, 920)}
PL = {"02": "S3-02a", "03a": "S3-03a", "03b": "S3-03b"}
# zones (plate px). Lower face = whole plate mouth + a margin of skin, above the chin line.
LZ = {"02": ell(671, 697, 34, 22), "03a": ell(407, 818, 66, 44), "03b": ell(407, 818, 66, 44)}
EZ = {"02": ell(640, 613, 34, 20) | ell(733, 632, 36, 21),
      "03a": ell(295, 668, 70, 42) | ell(492, 652, 70, 42), "03b": ell(295, 668, 70, 42) | ell(492, 652, 70, 42)}
VIEW = {"02": (600, 570, 780, 740), "03a": (210, 590, 590, 890), "03b": (210, 590, 590, 890)}


def ring(fid):
    x0, y0, x1, y1 = CB[fid]
    return box(x0 + 20, y0 + 20, x1 - 20, y1 - 20) & ~ndi.binary_dilation(LZ[fid] | EZ[fid], iterations=8)


_cache = {}
def edit(fid, name):
    """the Codex crop edit registered into a full frame (cached)"""
    k = (fid, name)
    if k not in _cache:
        F, info = crop_edit(plate(PL[fid]), O / f"{name}.png", CB[fid], ring(fid), 10)
        print(name, info)
        _cache[k] = F
    return _cache[k]


def face(fid, mouth=None, eyes=None, base=None):
    """mouth / eyes: Codex edit names (None = the plate's own)"""
    out = plate(PL[fid]).copy() if base is None else base.copy()
    if mouth:
        out = blend(out, edit(fid, mouth), LZ[fid], 2.0)
    if eyes:
        out = blend(out, edit(fid, eyes), EZ[fid], 2.0)
    return out


def sheet(fid, states, path):
    x0, y0, x1, y1 = VIEW[fid]
    tiles = []
    for m, e in states:
        A = face(fid, m, e)
        im = Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8))
        tiles.append(im.crop(VIEW[fid]).resize(((x1 - x0) * 3 // 2, (y1 - y0) * 3 // 2), Image.LANCZOS))
        ph = im.resize((W // 4, H // 4), Image.LANCZOS).crop((x0 // 4 - 10, y0 // 4 - 10, x1 // 4 + 10, y1 // 4 + 10))
        tiles.append(ph)
    hh = max(t.size[1] for t in tiles)
    c = Image.new("RGB", (sum(t.size[0] + 6 for t in tiles), hh), "red"); x = 0
    for t in tiles:
        c.paste(t, (x, 0)); x += t.size[0] + 6
    c.save(path)


if __name__ == "__main__" and sys.argv[1] == "check":
    fid = sys.argv[2]
    names = sorted(p.stem for p in O.glob(f"{fid[:3] if fid != '02' else '02'}-*.png") if "-m-" in p.stem or "-e-" in p.stem)
    st = [(None, None)] + [(n, None) for n in names if "-m-" in n] + [(None, n) for n in names if "-e-" in n]
    sheet(fid, st, WA / f"chk-{fid}.png"); print([s for s in st])
