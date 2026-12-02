#!/usr/bin/env python3
"""Shot 01 drawings: base0 = plate S1-01a with the lid/hands/sleeves zone and the box inside taken from the clean
open box (01-clean); each lift drawing = base0 + the lid/hands matte of its Codex edit (diff vs the clean plate)."""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from pathlib import Path
W = Path(__file__).resolve().parents[1]
OUT = W.parent / "shots/01"
L = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
A = L(W.parents[1] / "board/frames/S1-01a.png")
C = L(W / "01/01-clean.png")
H, Wd = A.shape[:2]

def clean_mask(m, close=4, open_=2):
    m = ndi.binary_opening(m, iterations=open_)
    m = ndi.binary_closing(m, iterations=close)
    m = ndi.binary_fill_holes(m)
    lab, n = ndi.label(m)
    if n:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sizes > 1500)[0])
    return m

# R0: where the plate has lid, hands, sleeves (differs from the clean plate) + the whole box inside
d0 = np.abs(A - C).max(2) > 45
d0[1130:] = False                      # below the box front wall: keep the plate
R0 = clean_mask(d0, close=8)
poly = Image.new("L", (Wd, H), 0)
dr = ImageDraw.Draw(poly)
dr.rectangle((30, 390, 912, 1110), fill=1)          # the lid and the box inside
dr.rectangle((0, 0, 200, 790), fill=1)              # left sleeve + hand
dr.rectangle((760, 0, 941, 760), fill=1)            # right sleeve + hand
R0 |= np.asarray(poly).astype(bool)
R0 = ndi.binary_dilation(R0, iterations=6)
m0 = ndi.gaussian_filter(R0.astype(np.float32), 2.5)[..., None]
base0 = A * (1 - m0) + C * m0
OUT.mkdir(parents=True, exist_ok=True)
save = lambda arr, name: Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8)).save(OUT / name)
save(base0, "01-open.png")
Image.fromarray((m0[..., 0] * 255).astype(np.uint8)).save(W / "01/mask-R0.png")

ENV = {  # per drawing: lid box (x0, y0, x1, y1) read off the edit; the side strips hold the hands and sleeves
 "01-l0": (25, 400, 920, 890),
 "01-l1": (30, 340, 915, 830), "01-l2": (30, 180, 915, 700), "01-l3": (35, 90, 905, 580), "01-l4": (5, 0, 936, 325)}

def lift(name):
    E = L(W / f"01/{name}.png")
    off = (C[1200:1600] - E[1200:1600]).reshape(-1, 3).mean(0)
    E = np.clip(E + off, 0, 255)
    x0, y0, x1, y1 = ENV[name]
    im = Image.new("L", (Wd, H), 0); dr = ImageDraw.Draw(im)
    dr.rectangle((x0 - 15, y0 - 15, x1 + 15, y1 + 20), fill=1)
    dr.rectangle((0, 0, 210, y1), fill=1); dr.rectangle((730, 0, 941, y1), fill=1)
    m = np.asarray(im).astype(bool)
    mf = ndi.gaussian_filter(m.astype(np.float32), 6)[..., None]
    out = base0 * (1 - mf) + E * mf
    save(out, f"{name}.png")
    print(name, "env px", int(m.sum()))

for n in ENV:
    lift(n)
