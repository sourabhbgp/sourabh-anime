#!/usr/bin/env python3
"""Mouth stickers (replaces the align_patch try, whose hair-based fit put the mouth on the cheek): the cell's mouth region,
scaled by the face scale found by align_patch, centred on the plate's own mouth, ring skin-matched, feathered ellipse.
Writes cuts/<CUT>/mouths/m0..m3.png (plate-size RGBA)."""
import os, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
FB = os.path.join(FILM, 'frames', 'B-s3-s5')
FA = os.path.join(FILM, 'frames', 'A-hook-s1-s2')
def src(n): return os.path.join(FA, n[2:] + '.png') if n.startswith('A/') else os.path.join(FB, n + '.png')
# plate file, plate mouth centre, cell mouth centre (512 cell), scale cell->plate, ellipse rx, ry (plate px)
SPEC = {  # S5-04 tried twice (old and fix sheets): patch tone/jaw edge visible, dropped -> MISSING-MOUTHS
'S3-02': ('S3-02-fix2-w', (511, 247), (360, 318), 0.335, 21, 14),
        'S3-03': ('S3-03-fix', (1143, 272), (308, 288), 0.370, 13, 10),
        'S5-04': ('S5-04-fix', (684, 392), (314, 360), 1.10, 44, 32)}
SPEC['S3-02'] = ('S3-02-v2', (880, 277), (344, 276), 0.41, 15, 10)  # v5: QA redraw
SPEC['S5-16'] = ('S5-16-v2-nb', (253, 273), (288, 276), 0.33, 12, 8)
SPEC['S5-02'] = ('A/H1', (893, 267), (280, 298), 0.81, 28, 19)
SHEET = {'S5-02': 'A/H1-mouths', 'S3-02': 'S3-02-v2-mouths', 'S5-16': 'S5-16-v2-mouths', 'S3-03': 'S3-03-mouths', 'S5-04': 'S5-04-fix-mouths'}
for cid in sys.argv[1:] or SPEC:
    f, (px, py), (mx, my), s, rx, ry = SPEC[cid]
    d = os.path.join(FILM, 'video', 'cuts', cid, 'mouths'); os.makedirs(d, exist_ok=True)
    plate = np.asarray(Image.open(src(f)).convert('RGB'), np.float32); PH, PW = plate.shape[:2]
    sheet = Image.open(src(SHEET[cid])).convert('RGB'); cw, ch = sheet.width // 3, sheet.height // 2
    yy, xx = np.mgrid[0:PH, 0:PW]; dd = ((xx - px) / rx) ** 2 + ((yy - py) / ry) ** 2
    ring = (dd > 1.1) & (dd < 1.8); alpha = np.clip((1.0 - dd) / 0.35, 0, 1)
    for k in range(4):
        c = sheet.crop(((k % 3) * cw, (k // 3) * ch, (k % 3 + 1) * cw, (k // 3 + 1) * ch))
        c = np.asarray(c.resize((round(cw * s), round(ch * s)), Image.LANCZOS), np.float32)
        A = np.zeros_like(plate); ox, oy = round(px - mx * s), round(py - my * s)
        x0, y0 = max(ox, 0), max(oy, 0); x1, y1 = min(ox + c.shape[1], PW), min(oy + c.shape[0], PH)
        A[y0:y1, x0:x1] = c[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
        A = A + (plate[ring].mean(0) - A[ring].mean(0))
        if False:  # low-frequency tone match from the ring (the blue rim light varies across the face)
            from PIL import ImageFilter
            wgt = ((dd > 0.85) & (dd < 2.2)).astype(np.float32); sg = rx * 0.6
            def blur(x):
                im = Image.fromarray(x.astype(np.float32), 'F'); k = max(2, int(sg / 2))
                return np.asarray(im.resize((PW // k, PH // k), Image.BOX).resize((PW, PH), Image.BICUBIC), np.float32)
            wb = blur(wgt) + 1e-4
            corr = np.dstack([blur((plate[..., c] - A[..., c]) * wgt) / wb for c in range(3)])
            A = A + corr * (wb[..., None] > 0.02)
        Image.fromarray(np.dstack([np.clip(A, 0, 255), alpha * 255]).astype(np.uint8), 'RGBA').save(os.path.join(d, 'm%d.png' % k))
    print(cid, 'ok')
