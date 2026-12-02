#!/usr/bin/env python3
"""Shot 06 v3 (fix round 2): new base (06/v3/base.png: no lid behind the box, the lid flat at the top-left edge, no hand) and TWO pushes only (push 1 on 20.11 to the middle, held; push 2 on 21.78 on to the wall); the scraped strip only grows.
From v2: Base = plate with the top roti TORN (p-torn) and the area under the hand from the clean
crop (clean-crop1). Each drawing: base, roti locked except a narrow scraped strip behind the fingertips (pixels from the
old aligned Codex scrape 06/06-s2.png, its hand excluded) and the crumb heap at the box's left wall (from the same
image, revealed in steps), a soft hand shadow, then the PLATE's own hand slid rigidly along the roti (no redrawn hand).
Writes shots/06/06-v*.png and 06/v2/timeline.json."""
import json, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp
W = Path(__file__).resolve().parents[1]; V2 = W / "06/v2"; V3 = W / "06/v3"; OUT = W.parent / "shots/06"
L = lambda p, m="RGB": np.asarray(Image.open(p).convert(m)).astype(np.float32)
PLATE = L(W.parents[1] / "board/frames/S1-06a.png")
TORN = L(V2 / "torn-base.png")
H, Wd = PLATE.shape[:2]; yy, xx = np.mgrid[:H, :Wd]
HAND = np.load(V2 / "hand.npy")
BASE = L(V3 / "base.png")                              # no hand, lid flat top-left (v3prep06)
# scrape source: old Codex s2 (in place), aligned to the plate, its hand removed from use
S2 = np.asarray(Image.open(W / "06/06-s2.png").convert("RGB").resize((Wd, H), Image.LANCZOS)).astype(np.float32)
ring = np.zeros((H, Wd), bool); ring[1000:1400:2, 100:800] = True
_, dx, dy = comp.best_shift(PLATE, S2, ring, 8); S2 = comp.shift(S2, dx, dy)
hs = np.asarray(Image.fromarray(S2.astype(np.uint8)).convert("HSV")).astype(float)
S2SKIN = ndi.binary_dilation((hs[..., 0] * 360 / 255 > 8) & (hs[..., 0] * 360 / 255 < 35) & (hs[..., 1] > 70)
                             & (hs[..., 2] > 100), iterations=6)
S2SKIN = ndi.binary_opening(S2SKIN, iterations=3)
HEAP = (xx >= 72) & (xx <= 165) & (yy >= 818) & (yy <= 968) & ~S2SKIN
HEAP &= (np.abs(S2 - TORN).max(2) > 30)
HEAP = ndi.binary_fill_holes(ndi.binary_closing(HEAP, iterations=3))
F = [np.array([205.0, 843.0]), np.array([246.0, 768.0])]   # fingertip contact points on the plate

def capsule(p0, p1, r):
    v = p1 - p0; n = max(np.dot(v, v), 1e-6)
    t = np.clip(((xx - p0[0]) * v[0] + (yy - p0[1]) * v[1]) / n, 0, 1)
    return (xx - p0[0] - t * v[0]) ** 2 + (yy - p0[1] - t * v[1]) ** 2 <= r * r

def lighten(img):
    lum = img.mean(2, keepdims=True) / 255
    gold = np.array([176, 116, 60], np.float32) * (0.8 + 0.5 * lum)
    return img * 0.42 + gold * 0.58

def shift(arr, d):
    return comp.shift(arr, -int(d[0]), -int(d[1]))

RNG = np.random.default_rng(6)
NOISE = ndi.gaussian_filter(RNG.random((H, Wd)), 2.2); NOISE = (NOISE - NOISE.min()) / (NOISE.max() - NOISE.min())
DIST = ndi.distance_transform_edt(HEAP)
SPR = S2 * HEAP[..., None]

def heap_mask(amount):
    hm = HEAP & (DIST >= (1 - amount) * DIST.max() * 0.95)
    return ndi.gaussian_filter(hm.astype(np.float32), 1.3)

def draw(d, strokes, pile):
    """d: hand offset; strokes: scraped (start, end) offsets; pile: list of (offset of the crumb pile from its final place,
    amount 0..1): the crumbs pushed ahead of the fingertips, ending as the heap at the wall"""
    img = BASE.copy()
    strip = np.zeros((H, Wd), bool)
    for a, b in strokes:
        for f, r in zip(F, (15, 11)):
            strip |= capsule(f + a, f + b, r)
    edge = ndi.binary_dilation(strip, iterations=4) & ~ndi.binary_erosion(strip, iterations=4)
    strip = (strip & ~edge) | (edge & (NOISE > 0.45))
    sm = ndi.gaussian_filter(strip.astype(np.float32), 1.6)[..., None]
    img = img * (1 - sm) + lighten(BASE) * sm
    for off, amount in pile:
        hm = comp.shift(heap_mask(amount), -int(off[0]), -int(off[1]))[..., None]
        img = img * (1 - hm) + comp.shift(S2, -int(off[0]), -int(off[1])) * hm
    hand = shift(HAND.astype(np.float32), d) > 0.5
    sh = ndi.gaussian_filter(shift(HAND.astype(np.float32), (d[0] - 7, d[1] + 12)), 7) * 0.38
    sh *= ~hand
    img = img * (1 - sh[..., None])
    hf = ndi.gaussian_filter(shift(HAND.astype(np.float32), d), 1.0)[..., None]
    img = img * (1 - hf) + shift(PLATE, d) * hf
    return img

# hand path: one line P0 -> P1 (to the box's left wall); push 1 covers the first half, push 2 the second half
P0, P1 = np.array([0, 0]), np.array([-80, 35])
lerp = lambda a, b, u: a + (b - a) * u
at = lambda u: np.round(lerp(P0, P1, u))
def pile(u):
    return [((at(u) - P1), 0.3 + 0.5 * u)] if u > 0 else []
def K(t, u, extra=(0, 0)):
    return (t, at(u) + np.array(extra), [(P0, at(u))] if u > 0 else [], pile(u))
KEYS = [K(19.930, 0), K(20.067, 0, (0, 3)),                                 # rest, fingertips press
        K(20.200, .1), K(20.333, .2), K(20.467, .3), K(20.600, .4), K(20.733, .5),   # push 1 (sound 20.13-20.80)
        K(21.633, .5, (4, -9)),                                              # fingertips lift a little, in place
        K(21.767, .5, (0, 3)),                                               # press again
        K(21.900, .63), K(22.033, .77), K(22.167, .9), K(22.300, 1.0)]       # push 2 (sound 21.80-22.28), to the wall

if __name__ == "__main__":
    for f in OUT.glob("06-*.png"):
        f.unlink()
    seq = []
    for i, (t, d, st, hp) in enumerate(KEYS):
        name = f"06-v{i:02d}.png"
        Image.fromarray(np.clip(draw(np.asarray(d, float), st, hp) + 0.5, 0, 255).astype(np.uint8)).save(OUT / name)
        seq.append((name, t))
    json.dump(seq, open(V3 / "timeline.json", "w"))
    print(len(seq), "drawings, s2 shift", dx, dy, "heap px", int(HEAP.sum()))
