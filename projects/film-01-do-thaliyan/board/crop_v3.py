#!/usr/bin/env python3
"""Cut the v3 images of one jobs file into their panels (16:9) and put them where the board reads them.

    python3 projects/film-01-do-thaliyan/board/crop_v3.py chatgpt/jobs-v3-wave1.json [job-id ...]

Each job lists its panels in order ("S1-03-P1" -> frames-ek/S1-03-P1.png, "set/night-wide" -> set/night-wide.png).
Panels are found by the white gutters (same idea as scripts/crop_grid.py), then centre-cropped to 16:9.
A job whose image is missing, or whose panel count differs from the plan, is reported and skipped.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

BOARD = Path(__file__).resolve().parent
REPO = BOARD.parents[2]


def runs(mask, least):
    out, start = [], None
    for i, m in enumerate(list(mask) + [True]):
        if not m and start is None:
            start = i
        elif m and start is not None:
            if i - start > least:
                out.append((start, i))
            start = None
    return out


def boxes(im):
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    white = a.min(axis=2) > 225
    rows = runs(white.mean(axis=1) > 0.9, 60)
    out = []
    for y0, y1 in rows:
        for x0, x1 in runs(white[y0:y1].mean(axis=0) > 0.9, 60):
            out.append((x0, y0, x1, y1))
    return out


def to_169(im):
    w, h = im.size
    if w * 9 > h * 16:
        nw = round(h * 16 / 9)
        x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w * 9 / 16)
    y = (h - nh) // 2
    return im.crop((0, y, w, y + nh))


def target(name):
    if name.startswith("set/"):
        return BOARD / f"{name}.png"
    return BOARD / "frames-ek" / f"{name}.png"


def main():
    spec = json.loads((BOARD / sys.argv[1]).read_text())
    only = set(sys.argv[2:])
    bad = 0
    for j in spec["jobs"]:
        if only and j["id"] not in only:
            continue
        src = REPO / j["out"]
        if not src.is_file():
            print(f"MISSING {j['id']}")
            bad += 1
            continue
        im = Image.open(src).convert("RGB")
        names = j["panels"]
        bs = [(0, 0, *im.size)] if len(names) == 1 else boxes(im)
        if len(bs) != len(names):
            print(f"COUNT {j['id']}: found {len(bs)} panels, plan has {len(names)} ({im.size[0]}x{im.size[1]})")
            bad += 1
            continue
        for b, n in zip(bs, names):
            out = target(n)
            out.parent.mkdir(parents=True, exist_ok=True)
            p = to_169(im.crop(b))
            p.save(out)
        print(f"ok {j['id']}: {len(names)} panels, {p.size[0]}x{p.size[1]}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
