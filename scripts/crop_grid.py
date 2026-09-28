#!/usr/bin/env python3
"""Cut a ChatGPT 2x2 (or NxM) grid image into its panels.

Finds the white gutters (rows and columns that are almost all near-white), then saves each
panel, trimmed of any gutter edge, as <out-prefix><name>.png in reading order.

Usage:
    python3 scripts/crop_grid.py <grid.png> <out-dir> <name> [<name> ...]
    e.g. crop_grid.py media/art/grid2.png media/art s05 s06 s07 s08
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image


def runs(mask):
    """[start, end) spans where mask is False (content), dropping tiny slivers."""
    out, start = [], None
    for i, m in enumerate(list(mask) + [True]):
        if not m and start is None:
            start = i
        elif m and start is not None:
            if i - start > 40:
                out.append((start, i))
            start = None
    return out


def main():
    src, outdir, names = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    im = Image.open(src).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    white = (a.min(axis=2) > 225)
    cols = runs(white.mean(axis=0) > 0.9)
    rows = runs(white.mean(axis=1) > 0.9)
    panels = [(x0, y0, x1, y1) for (y0, y1) in rows for (x0, x1) in cols]
    if len(panels) != len(names):
        sys.exit(f"found {len(rows)}x{len(cols)} = {len(panels)} panels, got {len(names)} names")
    for (x0, y0, x1, y1), n in zip(panels, names):
        p = outdir / f"{n}.png"
        im.crop((x0, y0, x1, y1)).save(p)
        print(f"  {p.name}: {x1 - x0}x{y1 - y0}")


if __name__ == "__main__":
    main()
