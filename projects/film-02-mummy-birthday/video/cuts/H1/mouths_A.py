#!/usr/bin/env python3
"""Lip flap patches for block A: fit a 6-face mouth sheet (3x2, 512 cells: 0 closed, 1 slightly open, 2 open,
3 wide) onto the face in the cut's frame (scale + shift search on eyes and nose, mouth masked out), then cut a soft
mouth ellipse from each fitted cell with the skin tone matched. Writes <cut>/mouths/m0..m3.png (RGBA, plate size)
and check.png. States per frame come from scripts/lipflap.py on audio/stems/voice.wav (the cut's own time range).
Usage: mouths_A.py <frame> <sheet> <mouth_x> <mouth_y> <cell_mouth_x> <cell_mouth_y> <rx> <ry> <out_dir> [scale_seed]
Measure the mouth (and eyes, for the scale seed) in the frame and in the sheet's first cell at 1:1 first."""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter

def gray(a): return a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11

frame, sheet, mx, my, cmx, cmy, rx, ry, out = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:9]), sys.argv[9]
SG = float(sys.argv[10]) if len(sys.argv) > 10 else None  # scale seed (eye spacing frame / cell): search +/- 0.06 around it
os.makedirs(out, exist_ok=True)
F = np.asarray(Image.open(frame).convert('RGB')).astype(np.float32); PH, PW = F.shape[:2]
S = Image.open(sheet).convert('RGB'); cells = [S.crop((c * 512, r * 512, c * 512 + 512, r * 512 + 512)) for r in range(2) for c in range(3)]
R = int(rx * 3.2)  # fit window: the face around the mouth, mouth itself masked out
x0, y0, x1, y1 = int(mx - R), int(my - R * 1.6), int(mx + R), int(my + R * 0.3)
G = gray(F[y0:y1, x0:x1]); yy, xx = np.mgrid[y0:y1, x0:x1]
keep = (((xx - mx) / (rx * 1.6)) ** 2 + ((yy - my) / (ry * 1.8)) ** 2) > 1

def fit(cell, s0=None):
    best = None
    if s0 is not None: scales = np.arange(s0 - 0.01, s0 + 0.011, 0.0025)
    elif SG is not None: scales = np.arange(SG - 0.06, SG + 0.061, 0.005)
    else: scales = np.arange(0.25, 1.30, 0.01)
    for s in scales:
        w = int(512 * s); C = gray(np.asarray(cell.resize((w, w), Image.LANCZOS)).astype(np.float32))
        ox0, oy0 = mx - cmx * s, my - cmy * s
        rng = range(-14, 15, 2) if s0 is None else range(-3, 4)
        for dx in rng:
            for dy in rng:
                ox, oy = int(round(ox0 + dx)), int(round(oy0 + dy))
                sx0, sy0 = x0 - ox, y0 - oy
                if sx0 < 0 or sy0 < 0 or sx0 + (x1 - x0) > w or sy0 + (y1 - y0) > w: continue
                P = C[sy0:sy0 + (y1 - y0), sx0:sx0 + (x1 - x0)]
                e = np.abs((P - P[keep].mean()) - (G - G[keep].mean()))[keep].mean()
                if best is None or e < best[0]: best = (e, s, ox, oy)
    return best

info = []
yy2, xx2 = np.mgrid[0:PH, 0:PW]
d = ((xx2 - mx) / rx) ** 2 + ((yy2 - my) / ry) ** 2
alpha = np.clip((1.0 - d) / 0.35, 0, 1); ring = (d > 1.0) & (d < 1.8)
checks = []
for k in range(4):
    b = fit(cells[k]); b = fit(cells[k], b[1]) if b else None
    e, s, ox, oy = b; w = int(512 * s)
    bgc = tuple(int(v) for v in np.asarray(cells[k])[4, 4])  # the sheet's flat background
    canvas = Image.new('RGB', (PW, PH), bgc); canvas.paste(cells[k].resize((w, w), Image.LANCZOS), (ox, oy))
    A = np.asarray(canvas).astype(np.float32)
    face = np.abs(A - np.array(bgc, np.float32)).max(2) > 20  # the cell's own face: never paste its background
    face = np.asarray(Image.fromarray((face * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    rr = ring & (face > 0.5)
    A = A + (F[rr].mean(0) - A[rr].mean(0))
    a_k = alpha * face
    rgba = np.dstack([np.clip(A, 0, 255), a_k * 255]).astype(np.uint8)
    Image.fromarray(rgba, 'RGBA').save(os.path.join(out, 'm%d.png' % k))
    comp = F * (1 - a_k[..., None]) + np.clip(A, 0, 255) * a_k[..., None]
    cy0, cy1, cx0, cx1 = max(0, int(my - 3 * R)), min(PH, int(my + 2 * R)), max(0, int(mx - 2.5 * R)), min(PW, int(mx + 2.5 * R))
    checks.append(Image.fromarray(comp[cy0:cy1, cx0:cx1].astype(np.uint8)))
    info.append({'mouth': k, 'scale': round(float(s), 4), 'at': [ox, oy], 'err': round(float(e), 2)}); print(info[-1])
w0, h0 = checks[0].size; sh = Image.new('RGB', (w0 * 5, h0))
sh.paste(Image.fromarray(F[cy0:cy1, cx0:cx1].astype(np.uint8)), (0, 0))
for i, c in enumerate(checks): sh.paste(c, (w0 * (i + 1), 0))
sh.resize((w0 * 5 * 3, h0 * 3), Image.LANCZOS).save(os.path.join(out, 'check.png'))
json.dump(info, open(os.path.join(out, 'fit.json'), 'w'), indent=1)
