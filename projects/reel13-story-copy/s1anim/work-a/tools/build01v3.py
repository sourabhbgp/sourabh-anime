#!/usr/bin/env python3
"""Shot 01 v3 (fix round 2): child arms (bare forearms, short beige sleeves) from Codex key K0a; fingertips press each
side clip (0.10 / 0.47) and the clip flicks open (0.167 / 0.533); then the lid + hands + arms (one rigid group from
K0a) rise and leave the frame top-left, the fingers on the lid until it is gone. Base under everything: the clean open
box (shots/01/01-open.png) with the clip zones from openclips.png once a clip is open. Box body = that base in every
drawing (pixel-locked).
  step "mask"  -> 01/v3/group.npy, C0.png (the start drawing), mask-check.png
  step "build" -> shots/01/01-v*.png + 01/v3/timeline.json"""
import json, sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp, lid
W = Path(__file__).resolve().parents[1]; V3 = W / "01/v3"; OUT = W.parent / "shots/01"
L = lambda p, m="RGB": np.asarray(Image.open(p).convert(m)).astype(np.float32)
OPEN = L(OUT / "01-open.png"); K0 = L(V3 / "K0a.png")
H, Wd = OPEN.shape[:2]; yy, xx = np.mgrid[:H, :Wd]
im = Image.new("L", (Wd, H), 0); ImageDraw.Draw(im).polygon(lid.LID, fill=255); LIDM = np.asarray(im) > 0

def hsv(a):
    h = np.asarray(Image.fromarray(a.astype(np.uint8)).convert("HSV")).astype(float)
    return h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255

def group_mask():
    Hh, S, V = hsv(K0)
    # the lid: its outline traced on K0a (rounded rectangle in perspective)
    poly = [(200, 420), (700, 400), (800, 402), (845, 415), (870, 440), (882, 480), (885, 520), (884, 800), (880, 860),
            (868, 880), (845, 890), (640, 900), (300, 920), (110, 935), (75, 930), (58, 910), (52, 880), (55, 850),
            (90, 600), (112, 490), (125, 450), (140, 432), (165, 424)]
    im = Image.new("L", (Wd, H), 0); ImageDraw.Draw(im).polygon(poly, fill=255); lidm = np.asarray(im) > 0
    # the arms: skin + the sleeve ends, only components that come in from the top edge
    skin = (Hh > 13) & (Hh < 36) & (S > 0.3) & (V > 0.33)
    sleeve = (S < 0.35) & (V > 0.55) & (yy < 70)
    arms = (skin | sleeve) & ((xx < 330) | (xx > 610)) & (yy < 960)
    arms = ndi.binary_closing(arms, iterations=2); arms = ndi.binary_fill_holes(arms)
    arms = ndi.binary_opening(arms, iterations=2)
    lab, n = ndi.label(arms)
    top = set(np.unique(lab[:8])) - {0}
    arms = np.isin(lab, list(top))
    return ndi.binary_dilation(lidm | arms, iterations=1), arms, lidm

if __name__ == "__main__" and sys.argv[1] == "mask":
    G, arms, lidm = group_mask(); np.save(V3 / 'lid.npy', lidm)
    np.save(V3 / "group.npy", G); np.save(V3 / "arms.npy", arms)
    Gf = ndi.gaussian_filter(G.astype(np.float32), 1.0)[..., None]
    C0 = OPEN * (1 - Gf) + K0 * Gf
    Image.fromarray(np.clip(C0 + .5, 0, 255).astype(np.uint8)).save(V3 / "C0.png")
    ov = K0.copy(); ov[G] = ov[G] * .5 + np.array([0, 255, 0]) * .5
    s = Image.new("RGB", (1890, 1100))
    s.paste(Image.fromarray(ov.astype(np.uint8)).crop((0, 0, 941, 1100)), (0, 0))
    s.paste(Image.open(V3 / "C0.png").crop((0, 0, 941, 1100)), (949, 0)); s.save(V3 / "mask-check.png")
    print("group px", int(G.sum()))

# ---------------- build ----------------
EXT = 320                                            # the group is extended this far past the right frame edge

def skinof(a):
    Hh, S, V = hsv(a)
    return (Hh > 13) & (Hh < 36) & (S > 0.3) & (V > 0.33)

def zone_patch(E, ref, zone, thr=26, grow=4, hand=False):
    E = comp.load(E) if isinstance(E, (str, Path)) else E
    ring = ndi.binary_dilation(zone, iterations=30) & ~ndi.binary_dilation(zone, iterations=4); ring[::2] = False
    _, dx, dy = comp.best_shift(ref, E, ring, 6); E = comp.shift(E, dx, dy)
    E = E + (ref[ring] - E[ring]).mean(0)
    df = (np.abs(E - ref).max(2) > thr) & zone
    if hand:                                         # the whole old and new hand + arm, never a mix of the two
        df |= ndi.binary_dilation(skinof(E) | skinof(ref), iterations=6) & zone
    df = ndi.binary_opening(df, iterations=1); df = ndi.binary_closing(df, iterations=4); df = ndi.binary_fill_holes(df)
    lab, n = ndi.label(df)
    if n:
        sz = ndi.sum(df, lab, range(1, n + 1)); df = np.isin(lab, 1 + np.where(sz > 80)[0])
    df = ndi.binary_dilation(df, iterations=grow) & zone
    m = ndi.gaussian_filter(df.astype(np.float32), 1.5)[..., None]
    return ref * (1 - m) + E * m

def box(x0, y0, x1, y1):
    z = np.zeros((H, Wd), bool); z[y0:y1, x0:x1] = True; return z

def build():
    G = np.load(V3 / "group.npy")
    OC = comp.load(V3 / "openclips.png")
    LZ, RZ = box(0, 850, 110, 1100), box(830, 850, 941, 1100)
    OPEN_L = zone_patch(OC, OPEN, LZ); OPEN_LR = zone_patch(OC, OPEN_L, RZ)
    Gf = ndi.gaussian_filter(G.astype(np.float32), 1.0)[..., None]
    grp = lambda base: base * (1 - Gf) + K0 * Gf
    C0 = grp(OPEN)
    L1 = zone_patch(V3 / "L1b.png", C0, box(0, 0, 300, 1100), hand=True)
    L2 = grp(OPEN_L)
    R1 = zone_patch(V3 / "R1a.png", L2, box(640, 0, 941, 1100) & ~LZ, hand=True)
    R2 = grp(OPEN_LR)
    # group extended past the right edge (edge-clamped), so a left shift never shows a cut through the right arm
    Kx = np.concatenate([K0, np.repeat(K0[:, -1:], EXT, 1)], 1)
    Gx = np.concatenate([Gf[..., 0], np.repeat(Gf[:, -1:, 0], EXT, 1)], 1)
    LIDM2 = np.load(V3 / "lid.npy")
    inside = np.zeros((H, Wd), bool); inside[560:1220, 50:900] = True

    def place(arr, dx, dy):                          # content moves by (dx, dy); dy > 0 = up, dx < 0 = left
        out = np.zeros((H, Wd) + arr.shape[2:], arr.dtype)
        src = arr[dy:dy + H] if dy >= 0 else arr
        h = src.shape[0]
        xs = np.arange(Wd) - dx                       # source column for each output column
        ok = (xs >= 0) & (xs < arr.shape[1])
        out[:h, ok] = src[:, xs[ok]]
        return out

    def lift(dx, dy):
        s = max(0.0, 1 - dy / 170)
        lidp = np.pad(LIDM2, ((0, 0), (0, EXT)))
        sh = ndi.gaussian_filter((place(lidp, dx, dy) & inside).astype(np.float32), 4 + dy / 6) * 0.6 * s
        img = OPEN_LR * (1 - sh[..., None])
        m = place(Gx, dx, dy)[..., None]
        return img * (1 - m) + place(Kx, dx, dy) * m

    def dxof(dy):                                    # straight up while the right arm's cut edge is in frame, then left
        return -int(round(0.15 * min(dy, 790) + 0.85 * max(0, dy - 790)))

    D = [("01-v00", 0.0, C0), ("01-v01", 0.1, L1), ("01-v02", 0.167, L2), ("01-v03", 0.467, R1), ("01-v04", 0.533, R2)]
    LIFT = [(0.600, 5), (0.667, 11), (0.733, 19), (0.800, 29), (0.867, 42), (0.933, 58), (1.000, 80), (1.067, 110),
            (1.133, 150), (1.200, 202), (1.267, 268), (1.333, 350), (1.400, 448), (1.467, 560), (1.533, 685),
            (1.600, 820), (1.667, 1000)]
    for i, (t, dy) in enumerate(LIFT):
        D.append((f"01-v{i + 5:02d}", t, lift(dxof(dy), dy)))
    for old in OUT.glob("01-v*.png"):
        old.unlink()
    for n, t, img in D:
        Image.fromarray(np.clip(img + .5, 0, 255).astype(np.uint8)).save(OUT / f"{n}.png")
    json.dump([[f"{n}.png", t] for n, t, _ in D], open(V3 / "timeline.json", "w"))
    print(len(D), "drawings; exit dx", dxof(820), dxof(1000))

if __name__ == "__main__" and sys.argv[1] == "build":
    build()
