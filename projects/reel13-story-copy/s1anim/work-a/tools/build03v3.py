#!/usr/bin/env python3
"""Shot 03 v3 (fix round 2). Base 03/v3/base.png (straps removed, folded parathas with one torn corner).
Mouths: Codex in-place edits of the face crop (03/v3/m-<shape>.png from face-crop.png = crop 330,650-590,910 of the
hand-down drawing), aligned on eyes/nose/cheek and pasted over ONE fixed mouth zone (an ellipse that holds the whole
plate mouth, lips and chin edge), so the old mouth never shows through. Bite notch on the piece from 6.5 (Codex
notch-up/d1/d2), the hand lifts a bit of paratha and sets it down in the silence (lift-mid/hi).
  python build03v3.py patches   -> 03/v3/p-m-*.png, p-notch-*.png, p-lift-*.png, mouth-check.png
  python build03v3.py build     -> shots/03/*.png + seq.json"""
import json, sys, shutil, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import comp
W = Path(__file__).resolve().parents[1]; V3 = W / "03/v3"; V2 = W / "03/v2"; PP = W / "03/p"; OUT = W.parent / "shots/03"
BASE = comp.load(V3 / "base.png"); H, Wd = BASE.shape[:2]; yy, xx = np.mgrid[:H, :Wd]
CB = (330, 650, 590, 910)
MZ = (((xx - 455) / 34.0) ** 2 + ((yy - 810) / 26.0) ** 2) <= 1          # the mouth zone (fixed for every shape)
LZ = ((((xx - 455) / 52.0) ** 2 + ((yy - 823) / 45.0) ** 2) <= 1) | ((((xx - 420) / 30.0) ** 2 + ((yy - 795) / 22.0) ** 2) <= 1)          # lower face zone: the closed edit's smooth face edge
MZ2 = (((xx - 461) / 33.0) ** 2 + ((yy - 821) / 26.0) ** 2) <= 1          # each shape's lips over the closed lower face
SHAPES = ["closed", "slight", "aa", "o", "ee", "chew"]

def save(name, img, m):
    Image.fromarray(np.dstack([np.clip(img, 0, 255), np.clip(m, 0, 1) * 255]).astype(np.uint8), "RGBA").save(V3 / name)

def mouth_patch(shape, ref, zone=None, name=None):
    zone = MZ if zone is None else zone
    E = Image.open(V3 / f"m-{shape}.png").convert("RGB").resize((CB[2] - CB[0], CB[3] - CB[1]), Image.LANCZOS)
    F = ref.copy(); F[CB[1]:CB[3], CB[0]:CB[2]] = np.asarray(E).astype(np.float32)
    ring = np.zeros((H, Wd), bool); ring[680:790, 360:580] = True; ring &= ~ndi.binary_dilation(LZ, iterations=6)
    ring[::2] = False
    d, dx, dy = comp.best_shift(ref, F, ring, 8)
    F = comp.shift(F, dx, dy)
    near = ndi.binary_dilation(LZ, iterations=14) & ~ndi.binary_dilation(LZ, iterations=4) & (yy < 800)
    F = F + (ref[near] - F[near]).mean(0)
    m = ndi.gaussian_filter(zone.astype(np.float32), 2.0 if zone is LZ else 3.0)
    save(name or f"p-m-{shape}.png", F, m)
    print("mouth", shape, "shift", dx, dy, "err", round(float(d), 1))

def diff_patch(name, edit, ref, zone, thr=28, grow=4):
    E = comp.load(edit)
    ring = ndi.binary_dilation(zone, iterations=30) & ~ndi.binary_dilation(zone, iterations=4); ring[::2] = False
    d, dx, dy = comp.best_shift(ref, E, ring, 8); E = comp.shift(E, dx, dy)
    E = E + (ref[ring] - E[ring]).mean(0)
    df = (np.abs(E - ref).max(2) > thr) & zone
    df = ndi.binary_opening(df, iterations=1); df = ndi.binary_closing(df, iterations=4); df = ndi.binary_fill_holes(df)
    lab, n = ndi.label(df)
    if n:
        sz = ndi.sum(df, lab, range(1, n + 1)); df = np.isin(lab, 1 + np.where(sz > 60)[0])
    df = ndi.binary_dilation(df, iterations=grow) & zone
    save(name, E, ndi.gaussian_filter(df.astype(np.float32), 1.5))
    print(name, "shift", dx, dy, "err", round(float(d), 1), "px", int(df.sum()))

FACE = (yy < np.interp(xx, [300, 410, 430, 445, 449, 460, 472, 484, 560, 700], [700, 771, 789, 801, 810, 817, 823, 832, 880, 960]) - 2) & (xx > 300)

_cache = {}
TIN = (yy > 990) & (yy < 1160) & (xx > 100) & (xx < 570)
LIMIT = {"p-down1", "p-down2", "p-down3", "p-lift-resta", "p-lift-mida", "p-lift-hia"}

def layer(p):
    """RGBA patch; hand patches keep, inside the tin, only the hand and 26 px around it (the bit in the fingers),
    so the food stays the base's in every drawing"""
    p = Path(p)
    if p not in _cache:
        P = comp.load(p, "RGBA")
        if p.stem in LIMIT:
            h = np.asarray(Image.fromarray(P[..., :3].astype(np.uint8)).convert("HSV")).astype(float)
            skin = ((h[..., 0] * 360 / 255 > 10) & (h[..., 0] * 360 / 255 < 34) & (h[..., 1] > 60) & (h[..., 1] < 165) & (h[..., 2] > 70)
                    & (P[..., 3] > 128))
            skin = ndi.binary_opening(skin, iterations=2)
            skin = ndi.binary_fill_holes(ndi.binary_closing(skin, iterations=8))
            lab, n = ndi.label(skin)
            if n:
                sz = ndi.sum(skin, lab, range(1, n + 1)); skin = np.isin(lab, 1 + np.where(sz > 1500)[0])
            near = ndi.gaussian_filter(ndi.binary_dilation(skin, iterations=26).astype(np.float32), 3)
            tf = ndi.gaussian_filter(TIN.astype(np.float32), 3)
            if p.stem.startswith("p-lift"):           # Codex hand: the whole hand + bit inside the tin, the edit's own pixels
                P[..., 3] = P[..., 3] * (1 - tf) + 255 * near * tf
            else:
                P[..., 3] *= np.clip(1 - tf + near * tf, 0, 1)
        _cache[p] = P
    return _cache[p]

def comp_of(layers, base=None):
    A = (BASE if base is None else base).copy()
    for p in layers:
        P = layer(p); m = P[..., 3:4] / 255; A = A * (1 - m) + P[..., :3] * m
    return A

if __name__ == "__main__" and sys.argv[1] == "patches":
    d3 = comp.load(V3 / "d3-base.png")
    mouth_patch("closed", d3, LZ, "p-lowface.png")
    for s in SHAPES:
        mouth_patch(s, d3, MZ2 if s != "closed" else LZ)
    for n in ("up", "d1", "d2"):
        ref = comp.load(V3 / f"{n}-nomouth.png")
        z = np.zeros((H, Wd), bool); z[700:1120, 150:620] = True; z &= ~FACE & ~ndi.binary_dilation(MZ, iterations=3)
        diff_patch(f"p-notch-{n}.png", V3 / f"notch-{n}.png", ref, z)
    for st in ("mida", "hia", "resta", "restb"):
        f = V3 / (f"lift-{st}.png" if not st.startswith("rest") else f"{st}.png")
        if f.exists():
            z = np.zeros((H, Wd), bool); z[880:1160, 120:560] = True; z &= ~FACE
            diff_patch(f"p-lift-{st}.png", f, d3, z, thr=26, grow=5)
    # check sheet: every mouth at 3x and at phone size (0.36x of 1080 wide)
    tiles = []
    for s in SHAPES:
        A = comp_of([V3 / "p-lowface.png", V3 / f"p-m-{s}.png"], d3)
        im = Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8))
        tiles.append((im.crop((395, 740, 515, 860)).resize((360, 360), Image.LANCZOS),
                      im.resize((int(Wd * 0.413), int(H * 0.413)), Image.LANCZOS)
                        .crop((150, 290, 250, 390))))
    c = Image.new("RGB", (6 * 370, 470), "red")
    for i, (a, b) in enumerate(tiles):
        c.paste(a, (i * 370, 0)); c.paste(b, (i * 370, 365))
    c.save(V3 / "mouth-check.png")

# ---------------- build ----------------
PST = (comp.load(V3 / "p-straps.png", "RGBA")[..., 3] / 255 > 0.3) & (xx > 480)   # the two straps only (not the dark wall left of his face)

def strap_clean(A):
    h = np.asarray(Image.fromarray(np.clip(A, 0, 255).astype(np.uint8)).convert("HSV")).astype(float)
    Hh, S, V = h[..., 0] * 360 / 255, h[..., 1] / 255, h[..., 2] / 255
    nv = (Hh > 195) & (Hh < 255) & (S > 0.22) & (V < 0.6) & PST & (np.abs(A - BASE).max(2) > 20)
    nv = ndi.binary_dilation(nv, iterations=3)
    m = ndi.gaussian_filter(nv.astype(np.float32), 1.2)[..., None]
    return A * (1 - m) + BASE * m, int(nv.sum())

L3 = lambda n: V3 / f"{n}.png"; LP = lambda n: PP / f"{n}.png"; L2 = lambda n: V2 / f"{n}.png"
HAND = {"plate": [], "b1": [LP("b1")], "b2": [LP("b2")],
        "up": [LP("hand-bit")], "d1": [LP("hand-bit"), L2("p-down1")], "d2": [LP("hand-bit"), L2("p-down2")],
        "rest": [LP("hand-bit"), L3("p-down3-out"), L3("p-lift-resta")],
        "mid": [LP("hand-bit"), L3("p-down3-out"), L3("p-lift-mida")],
        "hi": [LP("hand-bit"), L3("p-down3-out"), L3("p-lift-hia")]}
NOTCH = {"up": [L3("p-notch-up")], "d1": [L3("p-notch-d1")], "d2": [L3("p-notch-d2")]}
EYES = {"": [], "eh": [LP("e-half")], "blink": [LP("e-closed")]}

def drawing(name):
    """name = hand-mouth[-eyes]; mouth in closed, slight, aa, ee, chew or 'plate' (the plate's own mouth)"""
    parts = name.split("-"); hand, mouth = parts[0], parts[1]; eyes = parts[2] if len(parts) > 2 else ""
    A = comp_of(HAND[hand])
    if mouth != "plate":
        A = comp_of([L3("p-lowface"), L3(f"p-m-{mouth}")], A)
    if hand == "up":                                   # the raised hand and piece stay in front of the mouth zone
        A = comp_of([LP("hand-bit")], A)
    A = comp_of(NOTCH.get(hand, []) + EYES[eyes], A)
    A, n = strap_clean(A)
    return A, n

# (drawing, from): stem chart in NOTES.md
T = [("plate-plate", 5.53), ("b1-plate", 6.1), ("b2-plate", 6.3),
     ("up-chew", 6.5), ("up-closed", 6.667), ("up-chew", 6.833), ("d1-closed", 7.0), ("d2-chew", 7.133),
     ("rest-closed", 7.267), ("rest-chew", 7.4), ("rest-closed", 7.567),
     # "Mum-my ne ba-na-ya hai" (loud from 8.067; m 8.20; b 8.60; dip 9.07; fades 9.23-9.37)
     ("rest-slight", 8.033), ("rest-closed", 8.2), ("rest-aa", 8.267), ("rest-ee", 8.433), ("rest-closed", 8.567),
     ("rest-aa", 8.667), ("rest-slight", 8.833), ("rest-aa", 8.933), ("rest-slight", 9.067), ("rest-aa", 9.133),
     ("rest-slight", 9.233), ("rest-closed", 9.367),
     # the silence: he lifts the bit a little, slow blink, sets it down
     ("mid-closed", 9.467), ("hi-closed", 9.6), ("hi-closed-eh", 9.667), ("hi-closed-blink", 9.733),
     ("hi-closed-eh", 9.867), ("hi-closed", 9.933), ("mid-closed", 10.067), ("rest-closed", 10.2),
     # "Sach mein ach-chha hai" (s 10.37; m 10.70; loud 10.93; stop 11.13; hai 11.33-11.50; fades to 11.6)
     ("rest-slight", 10.367), ("rest-aa", 10.433), ("rest-ee", 10.6), ("rest-closed", 10.7), ("rest-ee", 10.767),
     ("rest-aa", 10.9), ("rest-slight", 11.033), ("rest-closed", 11.133), ("rest-aa", 11.2), ("rest-ee", 11.433),
     ("rest-slight", 11.533), ("rest-closed", 11.6)]

if __name__ == "__main__" and sys.argv[1] == "build":
    P3 = comp.load(V2 / "p-down3.png", "RGBA")        # the v2 resting hand, kept only outside the tin (its arm)
    tf = ndi.gaussian_filter(TIN.astype(np.float32), 3)
    P3[..., 3] *= 1 - tf
    Image.fromarray(np.clip(P3, 0, 255).astype(np.uint8), "RGBA").save(V3 / "p-down3-out.png")
    for f in OUT.glob("03-*.png"):
        f.unlink()
    done = {}
    for n, _ in T:
        if n in done:
            continue
        A, nv = drawing(n)
        Image.fromarray(np.clip(A + .5, 0, 255).astype(np.uint8)).save(OUT / f"03-{n}.png"); done[n] = nv
    print("strap px cleaned:", {k: v for k, v in done.items() if v})
    seq = []
    for (a, ta), (b, tb) in zip(T, T[1:]):
        assert round((tb - ta) * 30) >= 2, (a, ta, b, tb)
    json.dump([{"img": f"03-{n}.png", "from": round(t, 3)} for n, t in T], open(OUT / "seq.json", "w"), indent=1)
    print(len(T), "entries,", len(done), "drawings")
