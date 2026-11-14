#!/usr/bin/env python3
"""usage: mouths.py prep <name> <panel> <cx> <cy> <side> "<mood>"   (art px crop; writes face-1024 + jobs json)
          mouths.py cut <name> [size]        (grid.png -> mouth0..3.png, feathered)"""
import sys, json, pathlib
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
C = pathlib.Path(__file__).resolve().parent.parent
def prep(name, panel, cx, cy, side, mood):
    d = C/'new/mouths'/name; d.mkdir(parents=True, exist_ok=True)
    box = (int(cx-side/2), int(cy-side/2), int(cx+side/2), int(cy+side/2))
    im = Image.open(C/f'new/w/{panel}.png').convert('RGB').crop(box); im.save(d/'face.png')
    im.resize((1024, 1024), Image.LANCZOS).save(d/'face-1024.png')
    json.dump({"panel": panel+'.png', "box": [box[0], box[1], side]}, open(d/'box.json', 'w'))
    p = ("The reference image is a close crop of one face from our anime film. Draw a 2x2 grid of FOUR square panels separated by thin white gutters. "
         "Every panel is EXACTLY the reference crop: same head position, same size, same hair, eyes, eyebrows, nose, skin colour, lighting, line weight, painting style and background, aligned panel to panel. "
         "ONLY the mouth changes. Top-left: mouth closed, exactly as in the reference. Top-right: lips slightly parted, a small gap. Bottom-left: mouth open as when speaking, lips apart, a little teeth. "
         "Bottom-right: mouth wide open saying 'aa'. Keep the mood: " + mood + " Same lip colour and same line style in all four. No text, no numbers, no extra marks.")
    rel = f'projects/film-02-mummy-birthday/copy/new/mouths/{name}/'
    json.dump({"defaults": {"aspect": "1:1"}, "jobs": [{"id": 'm-'+name, "refs": [rel+'face-1024.png'], "out": rel+'grid.png', "aspect": "1:1", "prompt": p}]},
              open(d/'jobs.json', 'w'), indent=1)
def cut(name, size=320, ell=(0.5, 0.68, 0.30, 0.17)):
    d = C/'new/mouths'/name; g = Image.open(d/'grid.png').convert('RGB'); W, H = g.size
    # find the gutters: use the central cross; panels = quadrants minus a small margin
    hw, hh = W//2, H//2; m = int(W*0.012)
    quads = [(m, m, hw-m, hh-m), (hw+m, m, W-m, hh-m), (m, hh+m, hw-m, H-m), (hw+m, hh+m, W-m, H-m)]
    face = Image.open(d/'face.png').convert('RGB')
    yy, xx = np.mgrid[0:size, 0:size]; r = np.hypot((xx/size-ell[0])/ell[2], (yy/size-ell[1])/ell[3])
    alpha = np.clip((1.0-r)/0.35, 0, 1)                    # soft edge: full inside 75%, feather to the rim
    for k, q in enumerate(quads):
        t = (face if k == 0 else g.crop(q)).resize((size, size), Image.LANCZOS)
        out = t.convert('RGBA'); out.putalpha(Image.fromarray((alpha*255).astype(np.uint8))); out.save(d/f'mouth{k}.png')
if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'prep': prep(a[2], a[3], float(a[4]), float(a[5]), float(a[6]), a[7])
    else: cut(a[2], int(a[3]) if len(a) > 3 else 320, tuple(float(v) for v in a[4:8]) if len(a) > 7 else (0.5, 0.68, 0.30, 0.17))
