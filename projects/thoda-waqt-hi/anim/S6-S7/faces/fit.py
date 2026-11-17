"""Fit each Codex edit (raw/<face>-<state>.png, 1254 px) back onto its crop (crops/<face>.png, plate px):
best scale + shift on the pixels that should not change (median error), then resample to crop size.
Out: work/fit/<face>-<state>.png (crop size, aligned), fits.json, work/look-<face>.png (crop | states at 3x).
Run: .venv-parler/bin/python fit.py"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
BOX = json.loads((HERE / "boxes.json").read_text())
(HERE / "work/fit").mkdir(parents=True, exist_ok=True)


def gray(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


def place(raw, s, sc, dx, dy, up=4):
    w = s * sc * up
    big = Image.new("RGB", (s * up, s * up))
    big.paste(raw.resize((round(w), round(w)), Image.LANCZOS), (round((s * up - w) / 2 + dx * up), round((s * up - w) / 2 + dy * up)))
    return np.asarray(big.resize((s, s), Image.LANCZOS), np.float32)


def fit(crop, raw):
    s = crop.shape[0]
    gf = gray(crop)
    best = None
    rng = np.random.default_rng(0)
    ys = rng.integers(int(.05 * s), int(.95 * s), 6000)
    xs = rng.integers(int(.05 * s), int(.95 * s), 6000)
    for sc in np.arange(0.97, 1.0301, 0.005):
        w = s * sc
        r = gray(np.asarray(raw.resize((round(w * 2), round(w * 2)), Image.BICUBIC), np.float32))
        for dx in np.arange(-5, 5.01, 0.5):
            for dy in np.arange(-5, 5.01, 0.5):
                ox, oy = (s - w) / 2 + dx, (s - w) / 2 + dy
                rx = np.round((xs - ox) * 2).astype(int)
                ry = np.round((ys - oy) * 2).astype(int)
                ok = (rx >= 0) & (ry >= 0) & (rx < r.shape[1]) & (ry < r.shape[0])
                e = np.median(np.abs(r[ry[ok], rx[ok]] - gf[ys[ok], xs[ok]]))
                if best is None or e < best[0]:
                    best = (float(e), float(sc), float(dx), float(dy))
    return best


if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    fits = json.loads((HERE / "fits.json").read_text()) if (HERE / "fits.json").exists() else {}
    for face in BOX:
        crop = np.asarray(Image.open(HERE / "crops" / f"{face}.png").convert("RGB"), np.float32)
        s = crop.shape[0]
        tiles = [crop]
        for p in sorted((HERE / "raw").glob(f"{face}-*.png")):
            st = p.stem[len(face) + 1:]
            if only and p.stem not in only and face not in only and (HERE / "work/fit" / p.name).exists():
                tiles.append(np.asarray(Image.open(HERE / "work/fit" / p.name), np.float32))
                continue
            raw = Image.open(p).convert("RGB")
            e, sc, dx, dy = fit(crop, raw)
            al = place(raw, s, sc, dx, dy)
            Image.fromarray(al.clip(0, 255).astype(np.uint8)).save(HERE / "work/fit" / p.name)
            fits[p.stem] = dict(err=round(e, 2), scale=round(sc, 3), shift=[dx, dy])
            print(p.stem, fits[p.stem], flush=True)
            tiles.append(al)
        if len(tiles) > 1:
            k = 3 if s < 300 else 2
            sheet = np.concatenate(tiles, 1)
            Image.fromarray(sheet.clip(0, 255).astype(np.uint8)).resize((sheet.shape[1] * k, sheet.shape[0] * k), Image.LANCZOS).save(HERE / "work" / f"look-{face}.png")
    (HERE / "fits.json").write_text(json.dumps(fits, indent=1))
