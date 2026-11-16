"""Overlay his hair layer (green alpha, red weight, cyan features) per plate + calm/peak drawings."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
HERE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
sys.argv = [sys.argv[0]] + sys.argv[1:]
_a = sys.argv; sys.argv = [sys.argv[0]]
import build_slideshow_vA as vA
sys.argv = _a
for _n in ('S1-08b4q', 'S1-08c4q'): vA.PLATE_PATHS[_n] = vA.RECUT / f'{_n}.png'
import layers as L, shots_v2 as S2
L.WIND = -1; L.HOLD = 2; L.TEMPO = 1.3
OUT = HERE / "work" / "v2"
names = sys.argv[1:] or [n for n in S2.HIS_HAIR]
for n in names:
    im = np.asarray(vA.plate(n)[0])
    c = S2.build_v2(n, im)
    a = c.get("hair_mask")
    f = [x for x in c["flutters"]][-1]
    w = np.zeros(a.shape, np.float32); y0, y1, x0, x1 = f.box; w[y0:y1, x0:x1] = f.weight[y0:y1, x0:x1]
    ov = im.astype(np.float32) * 0.6
    ov[..., 1] += 100 * a; ov[..., 0] += 160 * w
    o = Image.fromarray(np.clip(ov, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(o)
    for b in S2.FEATURES.get(n, []): d.rectangle(b, outline=(0, 255, 255), width=2)
    pf = im.astype(np.float32)
    def draw(t):
        out = pf.copy()
        for lv, fill in c["leaves"]: lv.apply(out, pf, fill, t)
        for fl in c["flutters"]: fl.apply(out, pf, c["fills"], t)
        return np.clip(out + .5, 0, 255).astype(np.uint8)
    ts = np.arange(0, 6, 1 / 12)
    pk = max(ts, key=lambda t: L.hair_gust(t) * 1.0 + 0.3 * np.sin(2 * np.pi * t * 1.3 / 2.6))
    lo = min(ts, key=lambda t: L.hair_gust(t))
    A, B = draw(lo), draw(pk)
    ys, xs = np.nonzero(a > 0.3)
    bx = (max(xs.min() - 60, 0), max(ys.min() - 60, 0), min(xs.max() + 60, 941), min(ys.max() + 60, 1672))
    tiles = [o.crop(bx), Image.fromarray(A).crop(bx), Image.fromarray(B).crop(bx)]
    diff = (np.abs(A.astype(int) - B.astype(int)).max(-1) > 12)
    dm = Image.fromarray((diff * 255).astype(np.uint8)).convert("RGB").crop(bx)
    tiles.append(dm)
    s = 420 / max(tiles[0].size)
    tiles = [t.resize((int(t.width * s), int(t.height * s))) for t in tiles]
    sh = Image.new("RGB", (sum(t.width for t in tiles), tiles[0].height))
    x = 0
    for t in tiles: sh.paste(t, (x, 0)); x += t.width
    sh.save(OUT / f"hair_{n}.png")
    print(n, "hair px", int((a > 0.3).sum()), "changed calm->peak", int(diff.sum()), "lo", round(lo, 2), "pk", round(pk, 2))
