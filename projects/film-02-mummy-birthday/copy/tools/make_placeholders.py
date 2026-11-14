#!/usr/bin/env python3
"""Placeholder 16:9 panels: the old vertical panel (as the old stage showed it: object-fit cover into 1080x1920)
centred at full height on a blurred, darkened wide copy of itself. Cut-out layers (alpha) get a clear background.

Usage (from copy/):  python3 tools/make_placeholders.py s1 [--point]
  writes new/placeholder/<name>.png (1920x1080); with --point, that scene's panels are pointed at them
  (src + the exact placement [0.5625, 0.5625, 656.25, 0]) in panel-map.d/00-<sid>-placeholder.json (never the base map;
  the 00- prefix sorts it first, so any builder file overrides it).
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance

COPY = Path(__file__).resolve().parent.parent
VIDEO, OUT = COPY / "video", COPY / "new" / "placeholder"
OW, OH, NW, NH = 1080, 1920, 1920, 1080
S, DX = NH / OH, (NW - OW * NH / OH) / 2  # 0.5625, 656.25


def cover(im, w, h):
    k = max(w / im.width, h / im.height)
    r = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (r.width - w) // 2, (r.height - h) // 2
    return r.crop((x, y, x + w, y + h))


def make(src, dst):
    im = Image.open(src).convert("RGBA")
    alpha = im.getchannel("A").getextrema()[0] < 250
    old = cover(im, OW, OH)  # what the old 1080x1920 stage showed
    if alpha:
        canvas = Image.new("RGBA", (NW, NH), (0, 0, 0, 0))
    else:
        bg = cover(old.convert("RGB"), NW, NH).filter(ImageFilter.GaussianBlur(38))
        canvas = ImageEnhance.Brightness(bg).enhance(0.8).convert("RGBA")
    # exact sub-pixel placement: new = S*old + (DX, 0)
    fg = old.transform((NW, NH), Image.AFFINE, (1 / S, 0, -DX / S, 0, 1 / S, 0), resample=Image.BICUBIC)
    canvas.alpha_composite(fg)
    canvas.save(dst)
    return alpha


def main(argv):
    sid, point = argv[0], "--point" in argv
    todo = json.loads((COPY / "todo" / f"{sid}.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    M = {"panels": {}}
    for p in todo["panels"]:
        old = p["old"]
        dst = OUT / Path(old).name
        a = make(VIDEO / old, dst)
        print(old, "->", dst.relative_to(COPY), "(cut-out)" if a else "")
        if point:
            M["panels"][old] = ({"src": "assets/new/placeholder/" + dst.name, "place": [S, S, DX, 0.0],
                                     "measured": True, "note": "placeholder: placement exact by construction"})
    if point:
        d = COPY / "panel-map.d"; d.mkdir(exist_ok=True)
        (d / f"00-{sid}-placeholder.json").write_text(json.dumps(M, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
