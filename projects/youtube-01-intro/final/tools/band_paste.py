"""Take only a small feathered box (eyes for a blink, a hand) from a redrawn frame and put it on the base frame, so
everything else stays pixel-identical across pose frames that swap on screen. Same drawing, same camera: no cut-out.
Usage: band_paste.py <base> <redrawn> <out> x0,y0,x1,y1 [feather]"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
b, n, out = sys.argv[1:4]; x0, y0, x1, y1 = map(int, sys.argv[4].split(",")); f = int(sys.argv[5]) if len(sys.argv) > 5 else 6
B = np.asarray(Image.open(b).convert("RGB")).astype(float); N = np.asarray(Image.open(n).convert("RGB")).astype(float)
m = Image.new("L", (B.shape[1], B.shape[0]), 0); ImageDraw.Draw(m).rounded_rectangle((x0, y0, x1, y1), radius=f * 2, fill=255)
m = np.asarray(m.filter(ImageFilter.GaussianBlur(f))).astype(float)[..., None] / 255
Image.fromarray((N * m + B * (1 - m)).round().astype(np.uint8)).save(out); print(out)
