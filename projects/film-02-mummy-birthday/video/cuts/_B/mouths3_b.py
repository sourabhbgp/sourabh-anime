#!/usr/bin/env python3
"""Mouths from the FINAL fix-mouths sheets (drawn off the same plate face): crop the face square from the plate, align
each cell with scripts/align_patch.py on everything outside the mouth ellipse (scale + shift search, ring skin match),
write cuts/<CUT>/mouths/m0..m3.png at plate size. Cells 0..3 = closed, slightly open, open, wide."""
import os, subprocess, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..')); REPO = os.path.abspath(os.path.join(FILM, '..', '..'))
FB = os.path.join(FILM, 'frames', 'B-s3-s5')
FA = os.path.join(FILM, 'frames', 'A-hook-s1-s2')
def src(n): return os.path.join(FA, n[2:] + '.png') if n.startswith('A/') else os.path.join(FB, n + '.png')
# cut: plate, sheet, crop x0, y0, size, mouth ellipse in crop px
SPEC = {'S3-03': ('S3-03', 'S3-03-mouths', 660, 20, 450, (211, 316, 32, 24)),  # sheet drawn off ref/S3-03-facecrop.png = plate (660, 20, 450)
        'S5-04': ('S5-04-fix-n' if os.path.exists(os.path.join(FB, 'S5-04-fix-n.png')) else 'S5-04-fix', 'S5-04-fix-mouths', 372, 0, 560, (312, 392, 50, 38)),
        'S5-02': ('A/H1', 'A/H1-mouths', 752, 33, 364, (145, 229, 32, 22)),
        'S5-16': ('S5-16-v2-nb', 'S5-16-v2-mouths', 130, 150, 200, (99, 105, 13, 10)),  # sheet drawn off ref/S5-16-v2-nb-face.png = plate (130,150,200)
        'S3-02': ('S3-02-v2', 'S3-02-v2-mouths', 740, 130, 220, (150, 116, 16, 12))}  # sheet drawn off ref/S3-02-v2-face.png = plate (740,130,220)
for cid in sys.argv[1:]:
    f, sh, x0, y0, s, (cx, cy, rx, ry) = SPEC[cid]
    if len(sys.argv) > 1 and os.environ.get(cid.replace('-', '_')):
        x0, y0, s, cx, cy, rx, ry = map(int, os.environ[cid.replace('-', '_')].split(','))
    d = os.path.join(FILM, 'video', 'cuts', cid, 'mouths'); os.makedirs(d, exist_ok=True)
    plate = Image.open(src(f)).convert('RGB')
    plate.crop((x0, y0, x0 + s, y0 + s)).save(os.path.join(d, 'face.png'))
    sheet = Image.open(src(sh)).convert('RGB'); cw, ch = sheet.width // 3, sheet.height // 2
    for k in range(4):
        cp = os.path.join(d, 'cell%d.png' % k); sheet.crop(((k % 3) * cw, (k // 3) * ch, (k % 3 + 1) * cw, (k // 3 + 1) * ch)).save(cp)
        out = os.path.join(d, 'patch%d.png' % k)
        r = subprocess.run([sys.executable, os.path.join(REPO, 'scripts', 'align_patch.py'), os.path.join(d, 'face.png'), cp, out, '0', '0', '0', '0', str(cx), str(cy), str(rx), str(ry)], capture_output=True, text=True)
        print(cid, k, r.stdout.strip(), r.stderr.strip()[-200:], flush=True)
        full = Image.new('RGBA', plate.size, (0, 0, 0, 0)); full.paste(Image.open(out).convert('RGBA'), (x0, y0)); full.save(os.path.join(d, 'm%d.png' % k))
