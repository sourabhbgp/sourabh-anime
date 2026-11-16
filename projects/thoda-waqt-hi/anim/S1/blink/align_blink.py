"""Align the Codex blink edits to their plate face crop and cut feathered eye patches (RGBA, face crop size).
python align_blink.py  -> <plate>-<state>.png (RGBA patch, face-crop px), fits.json, diff-<plate>.png"""
import json
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
B = json.load(open('boxes.json'))
S = 320
UP = 4  # search at 4x to get sub-pixel shifts in plate px


def g(a):
    return a[..., 0] * .3 + a[..., 1] * .59 + a[..., 2] * .11


fits = {}
for n in B:
    face = np.asarray(Image.open(f'{n}-face.png').convert('RGB'), np.float32)
    faceU = np.asarray(Image.open(f'{n}-face.png').convert('RGB').resize((S * UP, S * UP), Image.BICUBIC), np.float32)
    for st in ['half', 'closed']:
        raw = Image.open(f'raw/{n}-{st}.png').convert('RGB')
        best = None
        for sc in np.arange(0.97, 1.031, 0.005):
            w = round(S * UP * sc)
            r = np.asarray(raw.resize((w, w), Image.BICUBIC), np.float32)
            for dx in range(-24, 25, 2):
                for dy in range(-24, 25, 2):
                    # canvas position of r's top-left: centre + shift
                    ox, oy = (S * UP - w) // 2 + dx, (S * UP - w) // 2 + dy
                    # compare on rows outside the eye band: forehead/brow top and nose/mouth (lower half)
                    ys = list(range(int(S * UP * .55), int(S * UP * .92), 6)) + list(range(int(S * UP * .05), int(S * UP * .22), 6))
                    xs = np.arange(int(S * UP * .15), int(S * UP * .85), 6)
                    rr = []
                    ok = True
                    for y in ys:
                        yy = y - oy
                        if not (0 <= yy < w):
                            ok = False; break
                    if not ok:
                        continue
                    xx = xs - ox
                    if xx.min() < 0 or xx.max() >= w:
                        continue
                    a = g(r[np.ix_(np.array(ys) - oy, xx)])
                    b = g(faceU[np.ix_(np.array(ys), xs)])
                    e = np.abs(a - b).mean()
                    if best is None or e < best[0]:
                        best = (e, sc, dx, dy)
        e, sc, dx, dy = best
        w = round(S * UP * sc)
        canvas = Image.new('RGB', (S * UP, S * UP))
        canvas.paste(raw.resize((w, w), Image.LANCZOS), ((S * UP - w) // 2 + dx, (S * UP - w) // 2 + dy))
        al = np.asarray(canvas.resize((S, S), Image.LANCZOS), np.float32)
        Image.fromarray(al.astype(np.uint8)).save(f'work-{n}-{st}-aligned.png')
        fits[f'{n}-{st}'] = dict(err=round(float(e), 2), scale=round(float(sc), 3), shift_plate_px=[dx / UP, dy / UP])
        print(n, st, fits[f'{n}-{st}'])
json.dump(fits, open('fits.json', 'w'), indent=1)
