"""Agent B, Scene 2 shot 02 (2.2-4.93): BULLY lip sync "Abey, / teri mummy ne / phir koyla bhej diya?", one smug
blink, a small lean toward the boy on "koyla" (2 in-betweens + key, guide method), the boy tears a bit of his burnt
roti (2 drawings). Base = S2-02a with the bully's mouth CLOSED (p/closed.png over the whole lower-face zone, so the
plate's open mouth never shows). Every mouth patch is cut against that closed base (threshold matte: old line and new
shape together, no rectangle). The boy's face and hair are the plate in every drawing.
Run from the repo root: .venv-parler/bin/python projects/reel13-story-copy/s2anim/tools-b/build02.py [patches|seq]"""
import json
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(__file__))
from crops import FR, TB  # noqa: E402
import lib  # noqa: E402

D = "projects/reel13-story-copy/s2anim/shots/02"
RAW, PP = f"{D}/raw", f"{D}/p"
BASE = f"{TB}/base02c.png"
START, END = 2.2, 4.93
MZ = [[560, 766, 652, 826]]          # bully mouth zone (inside the closed lower-face zone)
EZ = [[530, 724, 642, 766], [530, 766, 600, 779]]          # bully eyes and lids
LEANZ = [[430, 560, 941, 905]]       # bully head, neck, shoulders (legs, desk, the boy outside)
MK = dict(thr=14, grow=4, feather=2)
LEAN = []    # the lean is DROPPED: 10 Codex tries (leana/b, H, H2, Q1, Q2, g1, g2, gK, gKb) all moved his head
             # about 75 px and redrew his forearms bigger: a body-size pop. Head locked instead (NOTES.md).


def patches():
    os.makedirs(PP, exist_ok=True)
    for n, src in [("m-slight", "m-slightb"), ("m-aa", "m-aaa"), ("m-ee", "m-eea"), ("m-o", "m-oa")]:
        lib.patchcrop(BASE, f"{RAW}/{src}.png", "02face", MZ, f"{PP}/{n}.png", **MK)
    for n in ["half", "blink"]:
        lib.patchcrop(BASE, f"{RAW}/{n}.png", "02face", EZ, f"{PP}/{n}.png", thr=12, grow=3, feather=2)


def lean_matte(srcs):
    base = np.asarray(Image.open(BASE).convert("RGB"), np.float32)
    zm = np.zeros(base.shape[:2], bool)
    for x0, y0, x1, y1 in LEANZ:
        zm[y0:y1, x0:x1] = True
    m = np.zeros_like(zm)
    for s in srcs:
        S = np.asarray(Image.open(s).convert("RGB"), np.float32)
        m |= (ndi.gaussian_filter(np.abs(S - base).max(2), 1.2) > 18) & zm
    m = ndi.binary_fill_holes(ndi.binary_closing(m, iterations=4))
    lab, n = ndi.label(m)
    if n:
        sz = ndi.sum(m, lab, range(1, n + 1))
        m = np.isin(lab, 1 + np.where(sz >= 200)[0])
    m = ndi.binary_dilation(m, iterations=5)
    a = ndi.gaussian_filter(m.astype(np.float32), 3)
    a = np.minimum(a, ndi.gaussian_filter(ndi.binary_erosion(zm, iterations=3, border_value=1).astype(np.float32), 1.5))
    a[~zm] = 0
    return a


def f(t):
    return round(t * 30) / 30


S_, A_, E_, O_, C_ = "m-slight", "m-aa", "m-ee", "m-o", None
TL = {
    # shapes lead the voice by 1-2 frames; "aa" only on stressed vowels; closed in every silence; 2+ frames each
    "mouth": [(2.20, A_), (2.367, C_), (2.433, E_), (2.567, S_), (2.633, C_),
              (3.033, E_), (3.133, S_), (3.233, C_), (3.333, O_), (3.433, C_), (3.533, A_), (3.633, E_), (3.767, C_),
              (3.90, S_), (3.967, E_), (4.10, S_), (4.167, O_), (4.30, A_), (4.467, C_), (4.533, E_), (4.667, S_),
              (4.733, E_), (4.80, A_)],
    "eyes": [(2.20, None), (2.70, "half"), (2.767, "blink"), (2.867, "half"), (2.933, None)],
    "hand": [(2.20, None), (3.233, "tear1"), (3.433, "tear2")],
}


def seq():
    st = {s: f"{TB}/st02/{s}.png" for s in LEAN}
    M = lean_matte([st[s] for s in LEAN]) if LEAN else np.zeros((1672, 941), np.float32)
    base = np.asarray(Image.open(BASE).convert("RGB"), np.float32)
    times = sorted({f(t) for v in TL.values() for t, _ in v})
    out, combos, rows = [], {}, []
    for t in times:
        cur = {}
        for k, v in TL.items():
            act = [s for tt, s in v if f(tt) <= t + 1e-9]
            cur[k] = act[-1] if act else None
        if cur.get("lean"):
            cur["mouth"] = None          # the lean drawings carry their own mouths
            cur["eyes"] = None
        key = tuple(sorted((k, s) for k, s in cur.items() if s))
        if not out or out[-1][1] != key:
            out.append((t, key))
    for t, key in out:
        if key not in combos:
            n = f"d{len(combos) + 1:02d}.png"
            combos[key] = n
            k = dict(key)
            layers = []
            if k.get("lean"):
                ln = k["lean"]
                body = ln.split("-")[0]
                layers.append((st[body], M))
                if "-" in ln:
                    layers.append(f"{PP}/{ln}.png")
            if k.get("mouth"):
                layers.append(f"{PP}/{k['mouth']}.png")
            if k.get("eyes"):
                layers.append(f"{PP}/{k['eyes']}.png")
            if k.get("hand"):
                layers.append(f"{PP}/{k['hand']}.png")
            lib.compose(BASE, layers, f"{D}/{n}")
        rows.append(f"| {t:.3f} | {combos[key]} | {', '.join(f'{a}={b}' for a, b in key) or 'base'} |")
    S = [{"img": combos[k], "from": round(t, 3)} for t, k in out]
    S[0]["from"] = START
    for a, b in zip(S, S[1:]):
        assert b["from"] - a["from"] >= 2 / 30 - 1e-3, (a, b)
    json.dump(S, open(f"{D}/seq.json", "w"), indent=1)
    open(f"{D}/table.md", "w").write("| from | img | states |\n|---|---|---|\n" + "\n".join(rows) + "\n")
    # proof: outside every patch matte each drawing equals the plate (the closed mouth base aside)
    plate = np.asarray(Image.open(FR("02a")).convert("RGB"), np.int16)
    U = np.asarray(Image.open(f"{PP}/closed.png"))[..., 3] > 0
    U |= M > 0
    for p in os.listdir(PP):
        U |= np.asarray(Image.open(f"{PP}/{p}"))[..., 3] > 0
    for n in combos.values():
        X = np.asarray(Image.open(f"{D}/{n}").convert("RGB"), np.int16)
        assert np.abs(X - plate).max(2)[~U].max() <= 1, n
    print(f"02: {len(S)} entries, {len(combos)} drawings; outside the mattes = plate S2-02a (checked)")


if __name__ == "__main__":
    {"patches": patches, "seq": seq}[sys.argv[1]]()
