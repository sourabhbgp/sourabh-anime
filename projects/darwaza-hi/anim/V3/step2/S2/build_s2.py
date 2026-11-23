"""Darwaza v3 step 2, Scene 2 (builder2): lip sync on her two lines, the plate drawn back, the bell jump and rise, the
hug, the thermometer turned face down, the phone staying at her ear, bell 4 and the slow rise, the box onto the stack.

Shots, joins, cameras: step 1 (build_v3.py) via seglib. Each shot keeps ONE plate (its first board frame, the "a");
every other drawing is pasted on it only where it differs (tight difference mattes inside the action zone), so the room
never moves. The board pairs a/b/c are already pixel-registered (SIFT: shift under 0.6 px). In-betweens are Codex
in-place edits (edits/, jobs-b1/b2.json), small figures drawn on 9:16 crops (CROPS) and scaled back. Mouths: 4 per
face (lipsync/m03b, m08a), head locked, chart ../states.json (v3b voice). Schedules are reel frames (30 fps).
Run: ../../../H/py build_s2.py [--strip T0 T1] [--frames t,..] [--jobs N]
"""
import json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
sys.path.insert(0, str(STEP2))
import seglib as G  # noqa: E402

PROJ = STEP2.parents[2]
sys.path.insert(0, str(PROJ / "anim/S1"))
import s1lib as L  # noqa: E402

FPS, B = G.FPS, G.B
PS = (941, 1672)
f = lambda t: round(t * FPS)
CROPS = {"C201": (180, 790, 620, 1572), "C204": (250, 480, 650, 1191), "C209": (240, 400, 860, 1502)}
# background kept for registering a crop edit on its source crop (crop px): everything outside this box
REGX = {"C201": (150, 150, 941, 1150), "C204": (150, 0, 800, 1450), "C209": (0, 560, 941, 1520)}


def comp(base, layer, a):
    a = a[..., None] if a.ndim == 2 else a
    return layer * a + base * (1 - a)


def clean(m, minarea=300):
    """drop small specks of a 0..1 matte (Codex's faint redraw noise)"""
    b = (m > 0.5).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    keep = np.zeros_like(b)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= minarea:
            keep[lab == i] = 1
    k = cv2.GaussianBlur(cv2.dilate(keep, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), 2)
    return np.minimum(m, np.clip(k * 1.5, 0, 1))


def dm(A, K, zone, thr=24, exclude=None, minarea=300, grow=4, feather=2.0):
    return clean(L.diffmask(A, K, zone, thr=thr, close=9, grow=grow, feather=feather, exclude=exclude), minarea)


def from_crop(edit, c, base):
    x0, y0, x1, y1 = CROPS[c]
    src = L.rgb(HERE / f"work/{base}-{c}.png")
    E = L.register(L.rgb(HERE / f"edits/{edit}.png"), src, REGX[c])
    E = np.asarray(Image.fromarray(np.clip(E, 0, 255).astype(np.uint8)).resize((x1 - x0, y1 - y0), Image.LANCZOS),
                   np.float32)
    F = L.frame(base).copy()
    F[y0:y1, x0:x1] = E
    return F


def full_edit(edit, key, act):
    return L.register(L.rgb(HERE / f"edits/{edit}.png"), L.frame(key), act)


def layer(F, K, zone, **kw):
    return (F, dm(F, K, zone, **kw)[..., None])


def sched(table, n):
    """table: [(first frame, state)], ascending; returns the state at n"""
    s = table[0][1]
    for n0, st in table:
        if n >= n0:
            s = st
    return s


# ---------------- mouths ----------------
ST = json.load(open(STEP2 / "states.json"))["lines"]


def load_patches(face):
    meta = json.load(open(HERE / f"lipsync/{face}/box.json"))
    x, y, s = meta["box"]
    out = []
    for i in range(4):
        a = np.asarray(Image.open(HERE / f"lipsync/{face}/mouth{i}.png").convert("RGBA").resize((s, s), Image.LANCZOS),
                       np.float32)
        out.append((a[..., :3], a[..., 3:] / 255))
    return x, y, s, out


MOUTH = {k: load_patches(k) for k in ("m03b", "m08a")}


def talk(D, face, lid, n):
    l = ST[lid]
    i = n - l["first"]
    st = l["states"][i] if 0 <= i < len(l["states"]) else 0
    x, y, s, pats = MOUTH[face]
    c, a = pats[st]
    D = D.copy()
    D[y:y + s, x:x + s] = c * a + D[y:y + s, x:x + s] * (1 - a)
    return D


# ---------------- S2-01: she draws his plate back (clink 33.45) ----------------
K01 = L.frame("S2-01a")
Z01 = CROPS["C201"]
L01 = {"p1": layer(from_crop("p1", "C201", "S2-01a"), K01, Z01),
       "p2": layer(from_crop("p2", "C201", "S2-01a"), K01, Z01),
       "p3": layer(from_crop("p3", "C201", "S2-01b"), K01, Z01),
       "b": layer(L.frame("S2-01b"), K01, Z01)}
CLINK = f(B["plate1"])                               # 1004
T01 = [(0, "a"), (CLINK - 19, "p1"), (CLINK - 13, "p2"), (CLINK - 8, "p3"), (CLINK - 1, "b")]


def plate01(n):
    s = sched(T01, n)
    return K01 if s == "a" else comp(K01, *L01[s])


# ---------------- S2-03: bell 3 makes her jump; she rises; laughs at herself; her line ----------------
K03 = L.frame("S2-03a")
Z03 = (150, 60, 941, 1320)
ACT03 = (200, 80, 941, 1150)
L03 = {"r1": layer(full_edit("r1", "S2-03a", ACT03), K03, Z03),
       "r2": layer(full_edit("r2", "S2-03a", ACT03), K03, Z03),
       "t1": layer(full_edit("t1", "S2-03b", ACT03), K03, Z03),
       "b": layer(L.frame("S2-03b"), K03, Z03)}
D03 = f(B["dong3"])                                  # 1035: the hard cut on the dong, the jump
T03 = [(0, "r1"), (D03 + 3, "r2"), (D03 + 6, "a"), (f(34.95), "t1"), (f(34.95) + 3, "b")]


def plate03(n):
    s = sched(T03, n)
    D = K03 if s == "a" else comp(K03, *L03[s])
    if s == "b":
        D = talk(D, "m03b", "S2b", n)
    return D


# ---------------- S2-04: the courier lets go, she pulls the box in, the hug (42.47) ----------------
K04 = L.frame("S2-04a")
Z04 = CROPS["C204"]
L04 = {"h1": layer(from_crop("h1", "C204", "S2-04a"), K04, Z04),
       "h2": layer(from_crop("h2", "C204", "S2-04a"), K04, Z04),
       "h3": layer(from_crop("h3", "C204", "S2-04b"), K04, Z04),
       "b": layer(L.frame("S2-04b"), K04, Z04)}
HUG = f(B["hug"])                                    # 1274
T04 = [(0, "a"), (f(B["box_take"]), "h1"), (HUG - 12, "h2"), (HUG - 6, "h3"), (HUG, "b")]


def plate04(n):
    s = sched(T04, n)
    return K04 if s == "a" else comp(K04, *L04[s])


# ---------------- S2-07: the thermometer turned face down (tap 49.63) ----------------
K07 = L.frame("S2-07a")
Z07 = (60, 780, 941, 1320)
ACT07 = (100, 780, 941, 1300)
L07 = {k: layer(full_edit(k, "S2-07a", ACT07), K07, Z07) for k in ("th0", "th1", "th2")}
L07["b"] = layer(L.frame("S2-07b"), K07, Z07)
TAP = f(B["therm"])                                  # 1489
T07 = [(0, "a"), (TAP - 9, "th0"), (TAP - 6, "th1"), (TAP - 3, "th2"), (TAP, "b")]


def plate07(n):
    s = sched(T07, n)
    return K07 if s == "a" else comp(K07, *L07[s])


# ---------------- S2-08: her line, the line dies, the smile goes, bell 4, the slow rise ----------------
K08, K08B = L.frame("S2-08a"), L.frame("S2-08b")
Z08 = (120, 220, 941, 1240)
ACT08 = (200, 300, 941, 1200)
L08 = {"b": layer(K08B, K08, Z08),
       "t1": layer(full_edit("t1b", "S2-08b", ACT08), K08, Z08),
       "c": layer(L.frame("S2-08c"), K08, Z08),
       "u1": layer(full_edit("u1", "S2-08c", ACT08), K08, Z08),
       "u2": layer(full_edit("u2", "S2-08c", ACT08), K08, Z08)}
_f1 = full_edit("f1", "S2-08b", ACT08)
F1FACE = dm(_f1, K08B, (400, 480, 640, 780), thr=12, minarea=60, grow=3)[..., None]
SMILE = f(B["hold_phone"][0])                        # 1695: the smile goes after the line dies
BELL4 = f(B["bell4"])                                # 1734
T08 = [(0, "a"), (SMILE, "f1"), (SMILE + 8, "b"), (BELL4, "t1"), (BELL4 + 3, "c"), (f(58.50), "u1"), (f(58.85), "u2")]


def plate08(n):
    s = sched(T08, n)
    if s == "a":
        return talk(K08, "m08a", "S2e", n)
    if s == "f1":
        return comp(comp(K08, *L08["b"]), _f1, F1FACE)
    return comp(K08, *L08[s])


# ---------------- S2-09: nobody; she bends for the box (lift 60.39), carries it, sets it on the stack (61.19) ----------------
K09 = L.frame("S2-09a")
Z09 = CROPS["C209"]
L09 = {"q1": layer(from_crop("q1", "C209", "S2-09a"), K09, Z09),
       "q2": layer(from_crop("q2", "C209", "S2-09a"), K09, Z09),
       "q2b": layer(from_crop("q2b", "C209", "S2-09a"), K09, Z09),
       "q3": layer(from_crop("q3", "C209", "S2-09b"), K09, Z09),
       "q4": layer(from_crop("q4", "C209", "S2-09b"), K09, Z09),
       "b": layer(L.frame("S2-09b"), K09, Z09)}
LIFT9, SET9 = f(B["box_lift"]), f(B["box_set"])      # 1812, 1836
T09 = [(0, "a"), (f(59.95), "q1"), (LIFT9, "q2"), (LIFT9 + 7, "q2b"), (LIFT9 + 14, "q3"), (SET9 - 4, "q4"), (SET9, "b")]


def plate09(n):
    s = sched(T09, n)
    return K09 if s == "a" else comp(K09, *L09[s])


PLATES = {"S2-01": plate01, "S2-03": plate03, "S2-04": plate04, "S2-07": plate07, "S2-08": plate08, "S2-09": plate09}

if __name__ == "__main__":
    G.main("S2", PLATES, HERE)
