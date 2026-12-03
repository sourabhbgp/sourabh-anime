"""Agent B, Scene 2 shot 04 (7.2-15.27): the class turns in three waves, KID2's mouth and laugh, the roar, the settle.
Base = S2-04a with the boy's food fixed (p/food.png: rectangular dabba, black food, lid flat left). Every kid has ONE
fixed feathered matte (union of all its states' differences inside its zone), so a kid never shows a ghost of another
state; outside the mattes every drawing is the base pixel for pixel. The boy at the back-left desk never moves.
Run from the repo root: .venv-parler/bin/python projects/reel13-story-copy/s2anim/tools-b/build04.py [states|seq]"""
import json
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(__file__))
from crops import FR, TB, BOX, crop  # noqa: E402
import lib  # noqa: E402

D = "projects/reel13-story-copy/s2anim/shots/04"
RAW, ST = f"{D}/raw", f"{TB}/st04"
BASE = f"{TB}/base04.png"
START, END = 7.2, 15.27
# kid zones (plate px). Order = paint order (front kids last).
Z = {
    "K1": [[588, 678, 662, 776]],              # curly boy, back right
    "K2": [[652, 698, 758, 812]],              # boy beside him
    "K3": [[512, 798, 672, 952]],              # girl, white bow (points in B)
    "KID2": [[768, 790, 872, 888]],            # KID2's head only (his body and point are the plate in every state)
    "K5": [[568, 958, 702, 1100]],             # boy, middle right desk
    "K6": [[600, 1086, 812, 1302]],            # turban boy
    "K7": [[198, 788, 322, 928]],              # boy, second desk left
    "K8": [[314, 818, 448, 1004]],             # girl, braid and glasses
    "K9": [[92, 893, 252, 1078]],              # girl, yellow hairband
    "K10": [[28, 1062, 212, 1278]],            # girl, red bow
    "BULLY": [[412, 648, 528, 774]],           # the bully's head and shoulders (the boy and his food stay out)
}
SIDE = {"K1": "R", "K2": "R", "K3": "R", "KID2": "R", "K5": "R", "K6": "R",
        "K7": "L", "K8": "L", "K9": "L", "K10": "L"}
ALLZ = [b for k in Z for b in Z[k]]


def match_sharp(img, ref, box):
    """blur or unsharp img inside box so its Laplacian variance matches ref's there (Codex redraws differ)."""
    def lv(a):
        return ndi.laplace(a.mean(2)).var()
    x0, y0, x1, y1 = box
    A = np.asarray(img, np.float32)
    r = lv(np.asarray(ref, np.float32)[y0:y1, x0:x1])
    sub = A[y0:y1, x0:x1].copy()
    best, bv = sub, abs(lv(sub) - r)
    for s in np.arange(0.3, 1.6, 0.1):
        cand = ndi.gaussian_filter(sub, (s, s, 0))
        if abs(lv(cand) - r) < bv:
            best, bv = cand, abs(lv(cand) - r)
    for amt in np.arange(0.2, 1.6, 0.2):
        cand = np.clip(sub + amt * (sub - ndi.gaussian_filter(sub, (1.0, 1.0, 0))), 0, 255)
        if abs(lv(cand) - r) < bv:
            best, bv = cand, abs(lv(cand) - r)
    A[y0:y1, x0:x1] = best
    return Image.fromarray(np.uint8(np.clip(A + .5, 0, 255)))


def colour_match(img, ref, box, zones):
    """per-channel gain/offset of img -> ref, fitted inside box outside the (dilated) kid zones."""
    A = np.asarray(img, np.float32)
    R = np.asarray(ref, np.float32)
    m = np.zeros(A.shape[:2], bool)
    m[box[1]:box[3], box[0]:box[2]] = True
    zm = np.zeros_like(m)
    for x0, y0, x1, y1 in zones:
        zm[y0:y1, x0:x1] = True
    m &= ~ndi.binary_dilation(zm, iterations=8)
    out = A.copy()
    for c in range(3):
        x, y = A[..., c][m], R[..., c][m]
        g = float(np.clip(np.cov(x, y)[0, 1] / (x.var() + 1e-6), 0.85, 1.15))
        o = y.mean() - g * x.mean()
        out[box[1]:box[3], box[0]:box[2], c] = A[box[1]:box[3], box[0]:box[2], c] * g + o
    return Image.fromarray(np.uint8(np.clip(out + .5, 0, 255)))


def states():
    os.makedirs(ST, exist_ok=True)
    b = Image.open(FR("04b")).convert("RGB")
    b.save(f"{ST}/B.png")
    crop(f"{ST}/B.png", "04L", f"{TB}/crops/04L-b.png")
    jobs = [("Lmid", "Lmid-a", "04L", BASE), ("Rmid", "Rmid-a", "04R", BASE),
            ("Lroar", "Lroar", "04L", f"{ST}/B.png"), ("Rroar", "Rroar", "04R", f"{ST}/B.png"),
            ("Lsettle", "Lsettle", "04L", f"{ST}/B.png"), ("Rsettle", "Rsettle", "04R", f"{ST}/B.png"),
            ("Bmid", "bully-mid", "04bully", BASE), ("Broar", "bully-roar", "04bully", f"{ST}/B.png"),
            ("Bsettle", "bully-settle", "04bully", f"{ST}/B.png"),
            ("Kclosed", "kid2-closed", "04kid2", BASE), ("Kslight", "kid2-slight", "04kid2", BASE)]
    for name, raw, key, base in jobs:
        out = f"{ST}/{name}.png"
        zr = [[448, 662, 500, 738]] if key == "04bully" else Z["KID2"] if key == "04kid2" else ALLZ
        lib.regcrop(base, f"{RAW}/{raw}.png", key, out, zone=zr, identity=key == "04bully")  # tight crop: no
        # background to register on; checked: identity beats every shift on the tiffin stack, wall and edge
        im = colour_match(Image.open(out).convert("RGB"), Image.open(base).convert("RGB"), BOX[key][0], zr)
        im = match_sharp(im, Image.open(base).convert("RGB"), BOX[key][0])
        im.save(out)


def mattes(state_of):
    """one matte per kid: union over its states of |state - base| > thr inside its zone, closed, filled, grown,
    feathered, hard zero outside the zone with a soft inner edge."""
    base = np.asarray(Image.open(BASE).convert("RGB"), np.float32)
    H, W = base.shape[:2]
    M = {}
    for k, zone in Z.items():
        zm = np.zeros((H, W), bool)
        for x0, y0, x1, y1 in zone:
            zm[y0:y1, x0:x1] = True
        m = np.zeros((H, W), bool)
        for s in state_of[k]:
            S = np.asarray(Image.open(f"{ST}/{s}.png").convert("RGB"), np.float32)
            d = ndi.gaussian_filter(np.abs(S - base).max(2), 1.2)
            m |= (d > 20) & zm
        m = ndi.binary_closing(m, iterations=3)
        m = ndi.binary_fill_holes(m)
        m = ndi.binary_opening(m, iterations=1)
        lab, n = ndi.label(m)
        if n:
            sz = ndi.sum(m, lab, range(1, n + 1))
            m = np.isin(lab, 1 + np.where(sz >= 40)[0])
        m = ndi.binary_dilation(m, iterations=3)
        a = ndi.gaussian_filter(m.astype(np.float32), 2)
        inner = ndi.gaussian_filter(ndi.binary_erosion(zm, iterations=3).astype(np.float32), 1.5)
        a = np.minimum(a, inner)
        a[~zm] = 0
        M[k] = a
        Image.fromarray(np.uint8(a * 255)).save(f"{ST}/matte-{k}.png")
    return M


def f(t):
    """snap to the 2-frame grid from the shot start (7.2 = frame 216), so every drawing holds 2+ frames"""
    return round(t * 15) / 15


def timeline():
    """per kid: [(t, state)], state None = base (04a + food)."""
    T = {}
    turn = {"K6": 7.60, "K5": 7.667, "K2": 7.767, "K1": 7.833, "K3": 8.00, "K8": 8.133, "K7": 8.30, "K9": 8.50,
            "K10": 8.733}
    for k, t in turn.items():
        s = SIDE[k]
        T[k] = [(START, None), (t, f"{s}mid"), (t + 0.133, "B")]
    # the roar 9.0-11.5: laughing kids shake (B and the roar drawing alternate every 4 or 5 frames, own phase)
    shake = {"K6": (9.0, 0.133), "K9": (9.067, 0.167), "K10": (9.133, 0.133), "K1": (9.033, 0.167),
             "K2": (9.10, 0.15)}
    for k, (t0, per) in shake.items():
        s, t, i = SIDE[k], t0, 0
        while t < 11.4:
            T[k].append((t, f"{s}roar" if i % 2 == 0 else "B"))
            t, i = t + per, i + 1
        T[k].append((max(t, 11.4), "B"))
    # KID2: "(kha)ana / phir jal gaya!" then his laugh; shapes lead the voice by 1-2 frames, each held 2+ frames
    T["KID2"] = [(START, None), (7.333, "Kslight"), (7.40, None), (7.50, "Kclosed"), (7.667, "Kslight"),
                 (7.733, None), (7.90, "Kslight"), (7.967, None), (8.133, "Kslight"), (8.20, None), (8.40, "Kclosed"),
                 (8.567, "B"), (8.70, "Kclosed"), (8.80, "B")]
    t, i = 9.10, 0
    while t < 11.4:
        T["KID2"].append((t, None if i % 2 == 0 else "B"))   # his plate shout and his laugh (Rroar moved his head)
        t, i = t + 0.133, i + 1
    T["KID2"].append((11.4, "B"))
    # the bully at the back: grin (plate) until the laugh, one in-between, laugh with 2 states, settle to a grin
    T["BULLY"] = [(START, None), (8.70, "Bmid"), (8.833, "B")]
    t, i = 9.20, 0
    while t < 11.4:
        T["BULLY"].append((t, "Broar" if i % 2 == 0 else "B"))
        t, i = t + 0.167, i + 1
    T["BULLY"].append((11.4, "B"))
    # settle into closed smirks and stares, two waves (about 12.0 and 13.5), staggered by a few frames
    waveA = {"K1": 12.0, "K6": 12.067, "KID2": 12.10, "K10": 12.167, "K2": 12.233}
    waveB = {"K3": 13.5, "K9": 13.567, "BULLY": 13.633, "K8": 13.70, "K5": 13.767, "K7": 13.833}
    for k, t in {**waveA, **waveB}.items():
        T[k].append((t, "Bsettle" if k == "BULLY" else "Kclosed" if k == "KID2" else f"{SIDE[k]}settle"))
    return {k: [(f(t), s) for t, s in v] for k, v in T.items()}


def seq():
    T = timeline()
    state_of = {k: sorted({s for _, s in v if s}) for k, v in T.items()}
    M = mattes(state_of)
    cache = {}

    def img(s):
        if s not in cache:
            cache[s] = np.asarray(Image.open(f"{ST}/{s}.png").convert("RGB"), np.float32)
        return cache[s]
    base = np.asarray(Image.open(BASE).convert("RGB"), np.float32)
    times = sorted({t for v in T.values() for t, _ in v})
    out, combos, rows = [], {}, []
    for t in times:
        cur = {}
        for k, v in T.items():
            act = [s for tt, s in v if tt <= t + 1e-9]
            cur[k] = act[-1] if act else None
        key = tuple(sorted((k, s) for k, s in cur.items() if s))
        if out and out[-1][1] == key:
            continue
        out.append((t, key))
    for t, key in out:
        if key not in combos:
            n = f"d{len(combos) + 1:02d}.png"
            combos[key] = n
            P = base.copy()
            for k in Z:          # paint order
                s = dict(key).get(k)
                if s:
                    a = M[k][..., None]
                    P = P * (1 - a) + img(s) * a
            Image.fromarray(np.uint8(np.clip(P + .5, 0, 255))).save(f"{D}/{n}")
        rows.append(f"| {t:.3f} | {combos[key]} | {', '.join(f'{k}={s}' for k, s in key) or 'base'} |")
    S = [{"img": combos[k], "from": round(t, 3)} for t, k in out]
    S[0]["from"] = START
    for a, b in zip(S, S[1:]):
        assert b["from"] - a["from"] >= 2 / 30 - 1e-3, (a, b)
    assert END - S[-1]["from"] >= 2 / 30 - 1e-3
    json.dump(S, open(f"{D}/seq.json", "w"), indent=1)
    open(f"{D}/table.md", "w").write("| from | img | states |\n|---|---|---|\n" + "\n".join(rows) + "\n")
    # proof: outside the union of mattes every drawing is the base
    U = np.zeros(base.shape[:2], bool)
    for a in M.values():
        U |= a > 0
    for n in combos.values():
        X = np.asarray(Image.open(f"{D}/{n}").convert("RGB"), np.int16)
        assert np.abs(X - base.astype(np.int16)).max(2)[~U].max() <= 1, n
    print(f"04: {len(S)} entries, {len(combos)} drawings; outside mattes = base (checked)")


if __name__ == "__main__":
    {"states": states, "seq": seq}[sys.argv[1]]()
