#!/usr/bin/env python3
"""Tighten mouth patches to the mouth itself: keep a patch pixel only where it differs clearly from the plate (the
drawn mouth of either), dilated and feathered, so plain skin is never replaced (no lighter halo at night).
Usage: tighten_b.py CUT PLATE [thr]"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FILM = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
cid, plate = sys.argv[1], sys.argv[2]; thr = float(sys.argv[3]) if len(sys.argv) > 3 else 38
P = np.asarray(Image.open(os.path.join(FILM, 'frames', 'A-hook-s1-s2', plate[2:] + '.png') if plate.startswith('A/') else os.path.join(FILM, 'frames', 'B-s3-s5', plate + '.png')).convert('RGB'), np.float32)
d = os.path.join(FILM, 'video', 'cuts', cid, 'mouths')
for k in range(4):
    p = os.path.join(d, 'm%d.png' % k); A = np.asarray(Image.open(p).convert('RGBA'), np.float32)
    diff = np.abs(A[..., :3] - P).max(-1) * (A[..., 3] > 10)
    m = Image.fromarray(((diff > thr) * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
    a = A[..., 3] * np.asarray(m, np.float32) / 255
    Image.fromarray(np.dstack([A[..., :3], a]).astype(np.uint8), 'RGBA').save(p)
print(cid, 'tightened')
