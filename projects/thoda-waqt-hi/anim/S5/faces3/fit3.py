"""Fit each Codex edit in raw/ (<face>-<state>.png) onto its plate crop (../faces2/crops/<face>.png) with faces2/fit.py.
Out: work/fit/<name>.png (crop size, aligned), fits.json. Run: .venv-parler/bin/python fit3.py [names...]"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "faces2"))
from fit import fit, place  # noqa: E402
fits = json.loads((HERE / "fits.json").read_text()) if (HERE / "fits.json").exists() else {}
only = sys.argv[1:]
for p in sorted((HERE / "raw").glob("*.png")):
    if only and p.stem not in only:
        continue
    face = p.stem.split("-")[0]
    crop = np.asarray(Image.open(HERE.parent / "faces2/crops" / f"{face}.png").convert("RGB"), np.float32)
    raw = Image.open(p).convert("RGB")
    e, sc, dx, dy = fit(crop, raw)
    al = place(raw, crop.shape[0], sc, dx, dy)
    Image.fromarray(al.clip(0, 255).astype(np.uint8)).save(HERE / "work/fit" / p.name)
    fits[p.stem] = dict(err=round(e, 2), scale=round(sc, 3), shift=[dx, dy])
    print(p.stem, fits[p.stem], flush=True)
(HERE / "fits.json").write_text(json.dumps(fits, indent=1))
