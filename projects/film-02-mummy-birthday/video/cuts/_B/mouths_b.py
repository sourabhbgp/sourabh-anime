#!/usr/bin/env python3
"""Mouth patches for the talking cuts: crop the face square from the plate, align each mouth-sheet cell (closed, slightly
open, open, wide = cells 0..3 of the 3x2 sheet) on everything outside the mouth ellipse with scripts/align_patch.py,
write cuts/<CUT>/mouths/m0..m3.png at plate size (RGBA). Mouth only: the sheets' eyes are not used."""
import os, subprocess, sys
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..')); REPO = os.path.abspath(os.path.join(FILM, '..', '..'))
FB = os.path.join(FILM, 'frames', 'B-s3-s5')
# cut: plate file, crop x0, y0, size (plate px), mouth ellipse in crop px (cx, cy, rx, ry)
SPEC = {'S3-02': ('S3-02-fix', 415, 140, 140, (100, 87, 17, 12)),
        'S3-03': ('S3-03-fix', 1038, 160, 157, (94, 88, 15, 12)),
        'S5-04': ('S5-04-fix', 420, 0, 480, (258, 384, 48, 36))}
for cid in sys.argv[1:] or SPEC:
    f, x0, y0, s, (cx, cy, rx, ry) = SPEC[cid]
    d = os.path.join(FILM, 'video', 'cuts', cid, 'mouths'); os.makedirs(d, exist_ok=True)
    plate = Image.open(os.path.join(FB, f + '.png')).convert('RGB')
    face = plate.crop((x0, y0, x0 + s, y0 + s)); face.save(os.path.join(d, 'face.png'))
    sheet = Image.open(os.path.join(FB, cid + '-mouths.png')).convert('RGB'); cw, ch = sheet.width // 3, sheet.height // 2
    for k in range(4):
        c = sheet.crop(((k % 3) * cw, (k // 3) * ch, (k % 3 + 1) * cw, (k // 3 + 1) * ch)); cp = os.path.join(d, 'cell%d.png' % k); c.save(cp)
        out = os.path.join(d, 'patch%d.png' % k)
        r = subprocess.run([sys.executable, os.path.join(REPO, 'scripts', 'align_patch.py'), os.path.join(d, 'face.png'), cp, out, '0', '0', '0', '0',
                            str(cx), str(cy), str(rx), str(ry)], capture_output=True, text=True)
        print(cid, k, r.stdout.strip(), r.stderr.strip()[-200:])
        full = Image.new('RGBA', plate.size, (0, 0, 0, 0)); full.paste(Image.open(out).convert('RGBA'), (x0, y0)); full.save(os.path.join(d, 'm%d.png' % k))
