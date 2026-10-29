"""v6 (Sourabh on full-v4): he calls "Nani" ONCE, stammering (take nani3-b, media/voice/s910/mix_s910_v3.py): he is on
screen through the whole call (the push onto his face, then a slow creep), no cut to her pull 4 in between; the lip flap
from the stammer, cleaned (onsets closed, short slips removed). Writes out/s9-v6-picture.mp4, out/s10-v6-picture.mp4.
v5 (qa-full-v3b #5 #6 #7): the zip states hard-swap on their pull frames again (the dissolves doubled the hands and
the bag), pull 5 with a 2-frame camera jolt; Y1-confusedL with the mouth sheet's closed state (no teeth in silence).
Writes out/s9-v5-picture.mp4, out/s10-v5-picture.mp4.
v4 (qa-full-v2 #10-#18): the zip states DISSOLVE in the bag/hands region on each pull (3 frames on pulls 1 to 3;
pull 4 holds M9z3; M9z3 -> M9c dissolved over pull 5, 0.4 s: no bag ballooning in one frame); the buckle
gets a slow camera sink; S10: YA cut to Y1-confusedL on the waking breath (YC dropped: no head jump in silence); Mummy's call and his reply on Y1-confusedR with
mouths-Y1 (closed while she speaks, the confused look kept as he answers); the reply's middle mm closed.
Writes out/s9-v4-picture.mp4, out/s10-v4-picture.mp4 (S11 is render_cta.py now).
v3: the expression states (ART-MAP 2026-10-29): zip in-betweens M9z1, M9z3 on their pulls; after the snap F9-terror
close, then F9-laugh (knees buckling, sliding down the door; wide) to the thud, F9b on it (F9-drain NOT used: it
reads possessed); S10: Y1-confusedL as his eyes open, Y1-confusedR on Mummy's call, Y1 + mouths-Y1 for the reply;
S10c-open; S11 on CTA-C1. Writes out/s9-v3-picture.mp4, out/s10-v3-picture.mp4, out/s11-v2-picture.mp4.
v2 was: S9 (slower, audio s910 v2), S10 and S11 (the CTA) on out/full-audio-v1.wav (S9 = frame 3406 of the reel).
QA s10-v1 folded: no green cast (the M9 set darkened by luminance only, hue kept: her off-white saree, grey hair and
the blue bag keep their colours; the room stays cool; her lift is luminance; S9's M9 shots get grade_night's toe only,
no cold pull); every zip state change on its pull sound; the faint is a real cut (F9 close -> F9b wide on the thud);
picture times are frame centres (QA: the picture was 1 frame after the sound); the reply on Y1 with mouths-Y1.
S9 (v2 clock, media/voice/s910/mix_s910_v2.py):
  F9 wide | far flicker 1: M9, pulls 1 to 3 (zip states composited in the bag/hands region), slow creep | F9 push,
  "Nani...?" | far flicker 3: M9, pull 4 | F9 close, "Nani..." (louder) | M9, pull 5 (zip open), a slow creep onto her
  bowed head through the near silence | SNAP: instant hard cut, close on M9b (head up, one milky eye, M9b's head on the
  open bag), hard cold-white flash on her face, the laugh | F9 close (terror) | the thud: F9b wide (jolt) | black
S10 as v1 on the v2 clock (Y1 + mouths-Y1; S10c-open when it lands).
S11 (media/voice/s11/mix_s11.py): black under the narrator; her face emerges from the dark as she speaks (C1-face when
the art lands, else R8v2 as a stand-in), a very slow push, no lip flap (hair over the mouth); the laugh; hard cut.
  .venv-parler/bin/python projects/everyday-ai-nani-ghost-hi/hook-test/v11/render_s91011.py [--frames 1.0,4.0]
Writes out/s9-v2-picture.mp4 (graded here), out/s10-v2-picture.mp4, out/s11-v1-picture.mp4.
"""
import argparse
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter

H = Path(__file__).resolve().parent
P = H.parents[1]
sys.path.insert(0, str(H))
sys.path.insert(0, str(P / "media/voice/s5"))


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


import os  # noqa: E402
os.environ["TAKE"] = "nani3-b"
M = _load("mix_s910_v3", P / "media/voice/s910/mix_s910_v3.py")
C11 = _load("mix_s11", P / "media/voice/s11/mix_s11.py")
import grade_night as GN  # noqa: E402

ART, OUT = P / "media/art/hook11", P / "out"
FPS, W, H_ = 30, 1080, 1920
F0, G0 = 3406, 113.54
S10 = M.S9_END                       # S10 starts (local)
S11 = M.LEN                          # S11 starts (local) = 139.98 global
S11_LEN = 12.53
NALL = round((G0 + S11 + S11_LEN) * FPS) - F0


def lt(i):
    """local time at the CENTRE of picture frame i (frame F0 + i)"""
    return (F0 + i + 0.5) / FPS - G0


N9 = sum(1 for i in range(NALL) if lt(i) < S10)
N10 = sum(1 for i in range(NALL) if lt(i) < S11) - N9


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def has(n):
    return (ART / f"{n}-hd.png").exists()


def rgb(n):
    a = np.asarray(Image.open(ART / f"{n}-hd.png").convert("RGB")).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


def box_mask(shape, x0, y0, x1, y1, f):
    m = np.zeros(shape[:2], np.float32)
    m[y0:y1, x0:x1] = 1
    return gaussian_filter(m, f)[..., None]


def view(a, z, cx, cy, dx=0.0, dy=0.0):
    im = Image.fromarray(np.clip(a, 0, 255).round().astype(np.uint8))
    sc = (H_ / im.size[1]) * z
    hw, hh = W / sc / 2, H_ / sc / 2
    cx = min(max(cx, hw), im.size[0] - hw)
    cy = min(max(cy, hh), im.size[1] - hh)
    k = 1 / sc
    return np.asarray(im.transform((W, H_), Image.AFFINE, (k, 0, cx - hw - dx * k, 0, k, cy - hh - dy * k),
                                   resample=Image.BICUBIC)).astype(np.float32)


def at(a, z, p, f):
    s = (H_ / a.shape[0]) * z
    return p[0] - (f[0] - W / 2) / s, p[1] - (f[1] - H_ / 2) / s


# ---------------------------------------------------------------- lip flap
def states(x, cap=2):
    w = int(M.SR / FPS)
    n = int(np.ceil(len(x) / w)) + 1
    e = np.array([np.sqrt((x[i * w:(i + 1) * w + w // 2] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(n)])
    r = e / max(np.percentile(e[e > 0], 95), 1e-9)
    st = np.where(r < 0.12, 0, np.where(r < 0.32, 1, np.where(r < 0.62, 2, 3)))
    out = st.copy()
    i = 0
    while i < len(out):
        j = i + 1
        while j < len(out) and st[j] == st[i]:
            j += 1
        if j - i == 1 and i + 1 < len(out):
            out[i + 1] = out[i]
            i += 2
        else:
            i = j
    out = np.minimum(out, cap)
    out[-1] = 0
    return out


def m_closes(x, st, a, b):
    w = int(M.SR / FPS)
    e = np.array([np.sqrt((x[i * w:(i + 1) * w] ** 2).mean()) if i * w < len(x) else 0.0 for i in range(len(st))])
    i0, i1 = int(a * FPS), min(int(b * FPS), len(st) - 1)
    k = i0 + int(np.argmin(e[i0:i1]))
    st = st.copy()
    st[k:k + 2] = 0
    return st


def clean(st):
    """v8: onset closed, end half, 1-2 frame closures inside a word filled, 1-2 frame re-openings removed"""
    st = np.array(st).copy()
    n = len(st)
    i = 0
    while i < n:  # fill short closures between two open runs
        if st[i] == 0 and i > 0 and st[i - 1] > 0:
            j = i
            while j < n and st[j] == 0:
                j += 1
            if j < n and j - i <= 2:
                st[i:j] = 1
            i = j
        else:
            i += 1
    runs, i = [], 0
    while i < n:
        if st[i] > 0:
            j = i
            while j < n and st[j] > 0:
                j += 1
            runs.append((i, j))
            i = j
        else:
            i += 1
    for a, b in runs:
        if b - a <= 2 and a > 0:  # a short re-opening (a breath, a fading tail): stays closed
            st[a:b] = 0
            continue
        st[a] = 0
        st[b - 1] = min(st[b - 1], 1)
    return st


LIP_N2 = (M.T_NANI2, clean(states(M.dec(*M.NANI2), cap=3)))  # v6: the one stammered call
_BX = M.dec(*M.BETA)
LIP_BETA = (S10 + M.T_BETA, m_closes(_BX, m_closes(_BX, states(_BX, cap=2), 1.15, 1.40), 1.45, 1.75))  # "Mu" onset, then the mm


def mouth(lip, t):
    t0, st = lip
    i = int(np.floor((t - t0) * FPS + 1e-6))
    return int(st[i]) if 0 <= i < len(st) else 0


# ---------------------------------------------------------------- S9: the M9 set, luminance only
B8_LUM = 0.299 * 4.3 + 0.587 * 12.6 + 0.114 * 16.7   # B8b's mean luma: the S5 to S8 night
M9RAW = rgb("M9")
KL = B8_LUM / float(lum(M9RAW).mean()) * 1.15       # one gain for all channels: hue kept


def lift(a, boxes):
    """luminance lift inside her box of what is brighter than its surround (hue kept: added in proportion to a)"""
    L = a.mean(2)
    bg = gaussian_filter(L, 30)
    gain = np.zeros_like(L)
    for x0, y0, x1, y1, kk in boxes:
        b = np.zeros_like(L)
        b[y0:y1, x0:x1] = 1
        gain = np.maximum(gain, gaussian_filter(b, 25) * kk)
    add = np.clip(L - bg - 1.5, 0, None) * gain
    return np.clip(a + add[..., None] * (a / np.maximum(L, 1.0)[..., None]), 0, 255)


HER = [(250, 740, 800, 1900, 1.2)]
HEAD = [(260, 720, 700, 1120, 2.4)]
BAGREG = box_mask(M9RAW.shape, 290, 1030, 790, 1500, 22)   # the bag and hands (each zip state)
HEADREG = box_mask(M9RAW.shape, 250, 700, 720, 1080, 22)   # M9b's lifted head
# the zip state after each of the five pulls (M9z1/M9z3 when they land; until then the previous state holds)
_ZWANT = ["M9z1", "M9a", "M9z3", "M9z3", "M9c"]
ZSTATE, _prev = [], "M9"
for n in _ZWANT:
    _prev = n if has(n) else _prev
    ZSTATE.append(_prev)
MISSING = sorted({n for n in _ZWANT if not has(n)})
RAW9 = {"M9": M9RAW}
for n in set(ZSTATE) - {"M9"}:
    RAW9[n] = M9RAW * (1 - BAGREG) + rgb(n) * BAGREG
RAW9["SNAP"] = RAW9[ZSTATE[-1]] * (1 - HEADREG) + rgb("M9b") * HEADREG   # head up on the open bag
_fl = rgb("M9-flash")
RATIO = np.clip((gaussian_filter(lum(_fl), 10) + 2.0) / (gaussian_filter(lum(M9RAW), 10) + 2.0), 1.0, 8.0)[..., None]
FACE_LIGHT = box_mask(M9RAW.shape, 270, 720, 680, 1180, 40)
NEUTRAL_COLD = np.array([0.97, 1.0, 1.03], np.float32)


def dark9(a):
    return np.clip(a * KL * 1.08 + 2.0, 0, 255)


DARK9 = {k: lift(dark9(v), HER) for k, v in RAW9.items()}
# the light on her: a luminance lift of what is brighter than its surround (hair, face, saree), never a box of light
LIT9 = {k: lift(np.clip(dark9(v * RATIO) * 1.45 * NEUTRAL_COLD, 0, 255), HER + [(260, 720, 700, 1120, 3.5)])
        for k, v in RAW9.items()}
# the snap: a hard light straight on her face (brighter, more face)
SNAPLIT = lift(np.clip(dark9(RAW9["SNAP"] * RATIO) * 1.7 * NEUTRAL_COLD, 0, 255), HER + [(260, 720, 700, 1120, 6.0)])


def flash_env(t, amp=1.0):
    if t < 0:
        return 0.0
    f = t * FPS
    pts = [(0, 1.0), (1, 0.9), (2, 0.35), (3, 0.2), (4, 0.7), (5, 0.55), (7, 0.3), (10, 0.15), (16, 0.04), (22, 0.0)]
    xs, ys = zip(*pts)
    return amp * float(np.interp(f, xs, ys))


def snap_env(t):
    """the snap: full on the crack, held 3 frames, one flicker, a slower decay to the dark"""
    f = t * FPS
    pts = [(0, 1.0), (2, 1.0), (3, 0.6), (4, 0.9), (6, 0.7), (12, 0.4), (24, 0.15), (40, 0.0)]
    xs, ys = zip(*pts)
    return float(np.interp(f, xs, ys))


FLICKERS = [t for t, _ in M.THUNDER]   # far flickers: 1.00, 3.30, 5.60 (half strength)


def zstate(t):
    k = sum(1 for tz, _, _ in M.ZIP if t >= tz)
    return "M9" if k == 0 else ZSTATE[k - 1]


def m9_frame(name, t):
    e = max(flash_env(t - t0, 0.55) for t0 in FLICKERS)
    if isinstance(name, tuple):  # (a, b, k): the bag region mid-dissolve
        a, b, k = name
        d = DARK9[a] * (1 - k) + DARK9[b] * k
        l = LIT9[a] * (1 - k) + LIT9[b] * k
    else:
        d, l = DARK9[name], LIT9[name]
    return d if e <= 0 else d * (1 - e) + l * e


def zmix(t):
    """the zip state as a dissolve: pulls 1 to 3 over 3 frames; pull 4 holds; M9z3 -> M9c over pull 5 (0.4 s)"""
    seq = ["M9"] + ZSTATE  # the state before pull k is seq[k], after it seq[k + 1]
    for k in range(len(M.ZIP) - 1, -1, -1):
        tz = M.ZIP[k][0]
        if t >= tz:
            a, b = seq[k], seq[k + 1]
            if k == 3:   # pull 4: no new drawing (a split dissolve would hold a half-ghost bag between pulls)
                return ZSTATE[2]
            return b  # v5: a hard swap on the pull's frame (pull 5 gets a camera jolt in frame_at)
    return "M9"


_mf = json.loads((ART / "mouths/F9/box.json").read_text())["box"]


def with_mouth(n, i, box):
    im = Image.open(ART / f"{n}-hd.png").convert("RGB")
    m = Image.open(ART / f"mouths-{n}-{i}.png").convert("RGBA")
    x, y, s = box
    m = m if m.size == (s, s) else m.resize((s, s), Image.LANCZOS)
    im.paste(m, (x, y), m)
    a = np.asarray(im).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


def with_mouth_on(base, sheet, i, box):
    im = Image.open(ART / f"{base}-hd.png").convert("RGB")
    m = Image.open(ART / f"mouths-{sheet}-{i}.png").convert("RGBA")
    x, y, s_ = box
    m = m if m.size == (s_, s_) else m.resize((s_, s_), Image.LANCZOS)
    im.paste(m, (x, y), m)
    a = np.asarray(im).astype(np.float32).copy()
    E = 5
    a[:E] = a[E]; a[-E:] = a[-E - 1]; a[:, :E] = a[:, E:E + 1]; a[:, -E:] = a[:, -E - 1:-E]
    return a


g8 = lambda a: np.clip(a * 1.08 + 2.0, 0, 255)  # noqa: E731
F9T = "F9-terror" if has("F9-terror") else "F9"     # Beta's terror state when it lands
F9 = g8(rgb("F9"))
F9C = g8(rgb(F9T))
F9M = {i: g8(with_mouth("F9", i, _mf)) for i in range(4)}
F9B = g8(rgb("F9b"))
F9L = g8(rgb("F9-laugh"))   # knees buckling, sliding down the door (wide)
T_BUCKLE = M.T_FALL - 0.25  # (the laugh's last stretch, before the body hits the floor)
FACE_F9 = (955.0, 665.0)
HEADC = (470.0, 930.0)


def f9_face(a, z, fy=820):
    return view(a, z, *at(a, z, FACE_F9, (540, fy)))


# ---------------------------------------------------------------- S10 / S11 plates
def day_soft(a):
    return np.clip(255.0 * (a / 255.0) ** 0.94 * np.array([1.02, 1.0, 0.97], np.float32), 0, 255)


YA, YC, Y1 = (day_soft(rgb(n)) for n in ("YA", "YC", "Y1"))
_my = json.loads((ART / "mouths/Y1/box.json").read_text())["box"]
Y1T = {i: day_soft(with_mouth("Y1", i, _my)) for i in range(4)}
S10B = day_soft(rgb("S10b"))
S10B_SIT = day_soft(rgb("S10b-sit-uneasy" if (ART / "S10b-sit-uneasy-hd.png").exists() else "S10b-sit")) if (ART / "S10b-sit-hd.png").exists() else None  # he sits up on the bed edge
YCL, YCR = day_soft(rgb("Y1-confusedL")), day_soft(rgb("Y1-confusedR"))
# Sourabh: after the worst night he can NOT look normal: he jolts awake terrified (Y1-shaken, lips parted) over his
# fast breaths, then settles to uneasy (Y1-uneasy, lips closed) as the breathing slows, through Mummy's call and his reply
_YK = "Y1-shaken" if (ART / "Y1-shaken-hd.png").exists() else "Y1-confusedL"
_YN = "Y1-uneasy" if (ART / "Y1-uneasy-hd.png").exists() else "Y1-confusedR"
_YS = "Y1u" if (ART / "mouths-Y1u-0.png").exists() else "Y1"  # the reply's mouth sheet (agent: Y1u if Y1 did not fit)
YSHK = day_soft(rgb(_YK))
YCLM = day_soft(with_mouth_on(_YN, _YS, 0, _my))  # closed lips in silence
YCRM = {i: day_soft(with_mouth_on(_YN, _YS, i, _my)) for i in range(4)}
T_CALM = 1.53  # QA final: the closed-lip uneasy face starts with Mummy's line (her 'Beta' never reads as his)
S10CN = "S10c-open" if has("S10c-open") else "S10c"
S10C = day_soft(rgb(S10CN))
FACE_Y = (780.0, 1250.0)
NFACE = "CTA-C1" if has("CTA-C1") else "R8v2"     # her face in the dark (S11)
NF = rgb(NFACE)


def y_cam(t, a):
    u = (t - S10) / M.T_STEPS[0]
    z = 1.0 + 0.08 * ease(u)
    return view(a, z, *at(a, z, FACE_Y, (540, 900 - 40 * ease(u))))


# ---------------------------------------------------------------- the timeline (local time)
Z = M.ZIP
T_B, T_C, T_D, T_E, T_F = FLICKERS[0], 4.25, 7.45, 7.45, 7.45  # v6: him through the call; QA v4b: her shot holds the old bag 15 frames before pull 5
T_SNAP = M.T_SNAP
T_H = T_SNAP + 1.75                 # F9 close: his terror under the laugh
T_THUD = M.T_FALL + 0.50            # the body hits the floor (the fall clip's onset at +0.50)
T_BLACK = M.T_FALL + 1.05


def frame_at(t):
    """-> (frame, kind): kind 'm9' gets the toe only (hue kept), 'night' the full night grade, 'day' nothing"""
    if t < T_B:                                               # him at the door, wide
        return view(F9, 1.05 + 0.03 * ease(t / T_B), 900, 1028), "night"
    if t < T_C:                                               # her: pulls 1 to 3, a slow creep
        u = ease((t - T_B) / (T_C - T_B))
        z = 1.0 + 0.10 * u
        return view(m9_frame(zmix(t), t), z, 720 - 80 * u, 1080 - 40 * u), "m9"
    if t < T_D:                                               # him: the push, "Nani...?"
        u = ease((t - (T_C + 0.05)) / 0.5)
        z = 1.08 + 0.72 * u + 0.08 * max(0.0, t - T_C - 0.55) / (T_D - T_C - 0.55)  # v6: then a slow creep
        a = F9M[mouth(LIP_N2, t)]
        fx, fy = at(a, z, FACE_F9, (540, 820))
        return view(a, z, 900 + (fx - 900) * u, 1028 + (fy - 1028) * u), "night"
    if t < T_E:                                               # her: pull 4
        u = ease((t - T_D) / (T_E - T_D))
        z = 1.10 + 0.04 * u
        return view(m9_frame(zmix(t), t), z, 640, 1040), "m9"
    if t < T_F:                                               # him close: "Nani..." (louder)
        z = 1.85 + 0.08 * ease((t - T_E) / (T_F - T_E))
        return f9_face(F9M[mouth(LIP_N2, t)], z), "night"
    if t < T_SNAP:                                            # her: pull 5, the zipping stops, the near silence
        u = ease((t - T_F) / (T_SNAP - T_F))
        z = 1.14 + 0.22 * u
        cx, cy = at(DARK9["M9"], z, HEADC, (540, 800))
        jk = round((t - M.ZIP[4][0]) * FPS)
        jy = {0: 4.0, 1: -2.0}.get(jk, 0.0) if t >= M.ZIP[4][0] else 0.0  # v5: pull 5's swap under a 2-frame jolt
        return view(m9_frame(zmix(t), t), z, 640 + (cx - 640) * u, 1040 + (cy - 1040) * u, 0.0, jy), "m9"
    if t < T_H:                                               # SNAP: instant, close on her face, hard light
        e = snap_env(t - T_SNAP)
        a = DARK9["SNAP"] * (1 - e) + SNAPLIT * e
        z = 1.36  # Sourabh: no zoom on her head turning up: the snap holds pull 5's last framing (only the jolt)
        k = round((t - T_SNAP) * FPS)
        dy = {0: 6.0, 1: -4.0, 2: 2.0}.get(k, 0.0)
        return view(a, z, *at(a, z, HEADC, (540, 800)), 0.0, dy), "m9"
    if t < T_BUCKLE:                                          # him close, terror, the laugh going on
        z = 1.95 + 0.10 * ease((t - T_H) / (T_BUCKLE - T_H))
        return f9_face(F9C, z, 860), "night"
    if t < T_THUD:                                            # his knees go: wide, sliding down the door
        u = ease((t - T_BUCKLE) / (T_THUD - T_BUCKLE))  # the camera sinks with him (the whole frame)
        return view(F9L, 1.04 + 0.05 * u, 900, 1028 + 45 * u), "night"
    if t < T_BLACK:                                           # the thud: on the floor, wide
        k = round((t - T_THUD) * FPS)
        dy = {0: 5.0, 1: -3.0, 2: 1.0}.get(k, 0.0)
        return view(F9B, 1.02 + 0.01 * ease((t - T_THUD) / 0.6), 900, 1028, 0.0, dy), "night"
    if t < S10:
        return np.zeros((H_, W, 3), np.float32), "day"
    if t < S11:                                               # ---------------- S10
        t_breath = S10 + M.T_BREATH - 0.05  # QA final: eyes open with the first gasp
        t_open = S10 + M.T_BREATH + 0.70
        if S10 + M.T_BETA + 2.15 <= t < S10 + M.T_DOOR_OPEN and S10B_SIT is not None:  # he sits up, about to go out:
            u = ease((t - S10 - M.T_BETA - 2.15) / (M.T_DOOR_OPEN - M.T_BETA - 2.15))  # held to the door sound (QA
            return view(S10B_SIT, 1.06 + 0.02 * u, 870, 1100), "day"                     # final: no vanishing), a slow push
        if t < S10 + M.T_STEPS[0]:
            if t < t_breath:
                return y_cam(t, YA), "day"
            # (YC dropped: the cut from YA to Y1-confusedL lands on his waking breath; a dissolve showed two faces)
            if t >= S10 + max(M.T_MUMMY + 0.25, T_CALM):  # Mummy's call and his reply: uneasy, lips closed while she speaks
                return y_cam(t, YCRM[mouth(LIP_BETA, t)]), "day"
            if t < S10 + T_CALM:  # the jolt: terrified, lips parted, over the fast breaths
                return y_cam(t, YSHK), "day"
            return y_cam(t, YCLM), "day"
        if t < S10 + M.T_SWELL:
            u = ease((t - S10 - M.T_STEPS[0]) / (M.T_SWELL - M.T_STEPS[0]))
            return view(S10B, 1.06 + 0.03 * u, 870, 1100), "day"
        u = ease((t - S10 - M.T_SWELL) / 2.0)  # Sourabh: the camera slowly finds the bag, then STAYS on it
        z = 1.0 + 0.12 * u
        cx, cy = at(S10C, z, (560.0, 1290.0), (540, 1050))
        return view(S10C, z, 720 + (cx - 720) * u, 1280 + (cy - 1280) * u), "day"
    # ---------------- S11: black under the narrator; her face out of the dark as she speaks; the laugh; hard cut
    s = t - S11
    t_in = C11.T_NANI - 0.25
    if s < t_in or s >= S11_LEN - 0.01:
        return np.zeros((H_, W, 3), np.float32), "day"
    v = ease((s - t_in) / 3.0) ** 1.4                         # emerging from the dark over about 3 s
    z = 1.04 + 0.08 * ease((s - t_in) / (S11_LEN - t_in))
    return view(g8(NF) * (0.08 + 0.92 * v), z, 720, 1280), "night"


def toe(f):
    """grade_night's toe without its cold pull: the hue stays"""
    L = lum(f)
    k = np.interp(L, [0, 5, 10, 20, 35, 60, 100, 160, 255], [2, 4, 7, 14, 27, 50, 90, 155, 255]) / np.maximum(L, 1e-3)
    return f * k[..., None]


def finish(f, kind, i):
    if kind == "m9":
        f = toe(f)
    rng = np.random.default_rng(9920_000 + i)
    f = np.clip(f + rng.normal(0, 3.4 if kind != "day" else 2.0, (H_, W)).astype(np.float32)[..., None], 0, 255)
    f = f.astype(np.uint8)
    return GN.grade(f) if kind == "night" else f


def render(i):
    f, kind = frame_at(lt(i))
    return finish(f, kind, i)


def encode(dst, rng):
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H_}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-tune", "grain", "-pix_fmt", "yuv420p",
         "-r", str(FPS), str(dst)], stdin=subprocess.PIPE)
    for i in rng:
        ff.stdin.write(render(i).tobytes())
    ff.stdin.close()
    ff.wait()
    print("wrote", dst, len(rng), "frames")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames")
    ap.add_argument("--only")
    args = ap.parse_args()
    print("zip states after pulls:", ZSTATE, "missing:", MISSING, "| F9 terror:", F9T, "| S10c:", S10CN, "| S11 face:", NFACE)
    if args.frames:
        d = OUT / "frames" / "s91011v6"
        d.mkdir(parents=True, exist_ok=True)
        for ts in args.frames.split(","):
            i = int(np.floor((float(ts) + G0) * FPS)) - F0
            Image.fromarray(render(i)).save(d / f"t{float(ts):06.2f}.png")
        return
    parts = {"s9": ("s9-v6-picture.mp4", range(0, N9)), "s10": ("s10-v6-picture.mp4", range(N9, N9 + N10))}
    for k, (name, rng) in parts.items():
        if args.only and k not in args.only.split(","):
            continue
        encode(OUT / name, rng)
    with open(OUT / "s91011v6-mouths.txt", "w") as fh:
        for i in range(NALL):
            t = lt(i)
            for lip, nm in ((LIP_N2, "F9 n2"), (LIP_BETA, "Y1")):
                if lip[0] - 0.1 <= t < lip[0] + len(lip[1]) / FPS:
                    fh.write(f"{i} {t:.3f} {nm} {mouth(lip, t)}\n")


if __name__ == "__main__":
    main()
