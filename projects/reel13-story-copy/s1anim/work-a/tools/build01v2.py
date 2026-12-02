#!/usr/bin/env python3
"""Shot 01 v2 drawings (fix round 1): the plate's own lid+hands+sleeves group (tools/lid.py matte) shifted up rigidly
over the open box (shots/01/01-open.png, written by build01.py). No redrawn lid, so no texture boil and no rim hop.
Latch pops = the lid rising 7 px per click with a dark gap; lift 0.60 to 1.53 (slow unstick, then up and out of the
top over 3 drawings). Writes shots/01/01-v*.png and returns the timeline."""
import json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
import lid
W = Path(__file__).resolve().parents[1]
OUT = W.parent / "shots/01"
L = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
A = lid.A
H, Wd = A.shape[:2]
BASE = L(OUT / "01-open.png")
G = lid.group_mask()
Gf = ndi.gaussian_filter(G.astype(np.float32), 1.2)
# where the lid shades the box inside: the lid footprint below its top third, inside the box walls
from PIL import ImageDraw
im = Image.new("L", (Wd, H), 0); ImageDraw.Draw(im).polygon(lid.LID, fill=255)
LIDM = np.asarray(im) > 0
inside = np.zeros((H, Wd), bool); inside[600:1100, 55:890] = True

def up(arr, dy):
    out = np.zeros_like(arr)
    if dy < arr.shape[0]:
        out[: arr.shape[0] - dy] = arr[dy:]
    return out

def draw(dy):
    s = max(0.0, 1 - dy / 160)                      # shadow fades as the lid rises
    sh = ndi.gaussian_filter((up(LIDM, dy) & inside).astype(np.float32), 4 + dy / 6) * 0.62 * s
    img = BASE * (1 - sh[..., None])
    m = up(Gf, dy)[..., None]
    img = img * (1 - m) + up(A, dy) * m
    return img

# (time, dy): clicks, slow unstick from 0.60, the lift on the lid_lift sound (0.95 to 1.05), out of frame by 1.53
KEYS = [(0.0, 0), (0.167, 7), (0.533, 14), (0.600, 20), (0.667, 27), (0.733, 35), (0.800, 44), (0.867, 56),
        (0.933, 72), (1.000, 96), (1.067, 132), (1.133, 182), (1.200, 248), (1.267, 330), (1.333, 430),
        (1.400, 545), (1.467, 680), (1.533, 820), (1.600, 960)]

if __name__ == "__main__":
    for old in OUT.glob("01-v*.png"):
        old.unlink()
    seq = []
    for i, (t, dy) in enumerate(KEYS):
        name = f"01-v{i:02d}.png"
        Image.fromarray(np.clip(draw(dy) + 0.5, 0, 255).astype(np.uint8)).save(OUT / name)
        seq.append((name, t))
    json.dump(seq, open(W / "01/v2/timeline.json", "w"))
    print(len(seq), "drawings")
