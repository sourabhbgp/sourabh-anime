#!/usr/bin/env python3
"""Fix 2 for shot 12: the snort changes the face only. Its features (brows, squeezed open eyes, puffed cheeks, pressed
lips) are pasted inside the face outline onto 12_face-press; hair, dupatta and dress stay plate pixels."""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
EP = sys.argv[1]; D = f"{EP}/step2/shots/12/"
L = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
press = L(D + "12_face-press.png"); snort = L(f"{EP}/step2/day-work/12/v1/12_face-snort.png")
H, W = press.shape[:2]
poly = [(268,472),(400,455),(520,468),(600,500),(618,560),(626,640),(626,720),(602,782),(540,815),(450,826),(360,812),(292,772),(264,700),(262,560)]
im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).polygon(poly, fill=255)
m = ndi.gaussian_filter(np.asarray(im).astype(np.float32) / 255, 4)[..., None]
out = press * (1 - m) + snort * m
Image.fromarray(np.clip(out + .5, 0, 255).astype(np.uint8)).save(D + "12_face-snort.png")
print("changed vs press px", int((np.abs(out - press).max(2) > 15).sum()))
