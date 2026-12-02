#!/usr/bin/env python3
"""Shot 06 v2 (fix round 1). Base = plate with the top roti TORN (p-torn) and the area under the hand from the clean
crop (clean-crop1). Each drawing: base, roti locked except a narrow scraped strip behind the fingertips (pixels from the
old aligned Codex scrape 06/06-s2.png, its hand excluded) and the crumb heap at the box's left wall (from the same
image, revealed in steps), a soft hand shadow, then the PLATE's own hand slid rigidly along the roti (no redrawn hand).
Writes shots/06/06-v*.png and 06/v2/timeline.json."""
import json, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp
W = Path(__file__).resolve().parents[1]; V2 = W / "06/v2"; OUT = W.parent / "shots/06"
L = lambda p, m="RGB": np.asarray(Image.open(p).convert(m)).astype(np.float32)
PLATE = L(W.parents[1] / "board/frames/S1-06a.png")
TORN = L(V2 / "torn-base.png")
H, Wd = PLATE.shape[:2]; yy, xx = np.mgrid[:H, :Wd]
HAND = np.load(V2 / "hand.npy")
CL = L(V2 / "p-clean1.png", "RGBA")[..., :3]
CLOTH = ((xx < 120) & (yy < 575)) | ((xx < 40) & (yy < 1100))
_vis = CLOTH & ~ndi.binary_dilation(HAND, iterations=16) & (yy > 240)
CLB = np.stack([ndi.gaussian_filter(CL[..., c], 2.6) for c in range(3)], -1)
CLB += (TORN[_vis] - CLB[_vis]).mean(0)
_cm = ndi.gaussian_filter(CLOTH.astype(np.float32), 3)[..., None]
CL = CL * (1 - _cm) + CLB * _cm
mb = ndi.gaussian_filter(ndi.binary_dilation(HAND, iterations=14).astype(np.float32), 3)[..., None]
BASE = TORN * (1 - mb) + CL * mb                         # no hand, no hand shadow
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

# hand offsets: push 1 to the wall, lift and back, push 2 (sound 20.11-20.81 and 21.78-22.28)
P0, P1 = np.array([0, 0]), np.array([-80, 35])
B0, B1 = np.array([-22, 8]), np.array([-78, 32])
lerp = lambda a, b, u: a + (b - a) * u
def pile1(u):
    return [((lerp(P0, P1, u) - P1), 0.35 + 0.45 * u)]
FINAL1 = [((0, 0), 0.8)]
def pile2(u):
    return FINAL1 + [((lerp(B0, B1, u) - B1) + [4, -10], 0.25 + 0.35 * u)]
KEYS = [  # (t, offset, strokes, pile)
    (19.930, P0, [], []),
    (20.067, P0 + [0, 3], [], []),                                   # fingertips press
    (20.200, lerp(P0, P1, 0.33), [(P0, lerp(P0, P1, 0.33))], pile1(0.33)),
    (20.333, lerp(P0, P1, 0.67), [(P0, lerp(P0, P1, 0.67))], pile1(0.67)),
    (20.467, P1, [(P0, P1)], pile1(1.0)),                             # at the wall
    (21.033, P1 + [6, -14], [(P0, P1)], FINAL1),                      # lift
    (21.167, lerp(P1, B0, 0.5) + [0, -16], [(P0, P1)], FINAL1),       # back in the air
    (21.300, B0 + [0, -8], [(P0, P1)], FINAL1),
    (21.433, B0, [(P0, P1)], FINAL1),                                 # set down
    (21.767, lerp(B0, B1, 0.33), [(P0, P1), (B0, lerp(B0, B1, 0.33))], pile2(0.33)),
    (21.900, lerp(B0, B1, 0.67), [(P0, P1), (B0, lerp(B0, B1, 0.67))], pile2(0.67)),
    (22.033, B1, [(P0, P1), (B0, B1)], pile2(1.0))]

if __name__ == "__main__":
    for f in OUT.glob("06-*.png"):
        f.unlink()
    seq = []
    for i, (t, d, st, hp) in enumerate(KEYS):
        name = f"06-v{i:02d}.png"
        Image.fromarray(np.clip(draw(np.asarray(d, float), st, hp) + 0.5, 0, 255).astype(np.uint8)).save(OUT / name)
        seq.append((name, t))
    json.dump(seq, open(V2 / "timeline.json", "w"))
    print(len(seq), "drawings, s2 shift", dx, dy, "heap px", int(HEAP.sum()))
