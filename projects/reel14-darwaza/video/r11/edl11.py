"""Reel 14 Darwaza r11 edit list (BUILD-R11-BRIEF.md, 2026-12-08): r10 with tier A safe cuts (video/r10/CUT-PLAN.md).
Shared by build_r11.py (picture), sound/r11/mix_r11.py (stems) and sound/score/build_score_v8.py (score).

Everything is in r10 reel frames (30 fps). PIC: picture windows [a, b) taken out. An r11 frame shows one r10 frame
(pic_map); the build adds the camera shifts, the two warm dips, the hook transition and the S2 bloom on top.
AUD: the matching audio windows (seconds) per stem class; equal length to their picture window, placed where they do
not cut a line or a sound that belongs on a cut (A1 bloom swell, A6 honk, A7 "...ungli nahi hataunga", A11
"aa rahi hoon!"). MUS: the score's windows (layer X of build_score_v8.py), each inside a rest of the bansuri.
"""
FPS = 30
NF10 = 5568

# name, picture window [a, b) r10 frames, what goes (CUT-PLAN.md tier A)
PIC = [
    ("A1", 181, 202, "hook: the still floor before the bloom (the soften/bloom runs 21 frames earlier, kept whole)"),
    ("A2", 202, 217, "S2: head of the young-hall shot (the bloom out of white kept, on the later frames)"),
    ("A3", 370, 382, "S2: tail of the switch close-up after the lift (shot 0.9 s)"),
    ("A4", 505, 535, "S2: 1.0 s of the school-shoes push-in"),
    ("A5", 582, 603, "time jump: the sneakers hold (dissolve kept, 1.7 > 1.0 s)"),
    ("A6", 668, 692, "S3: trolley dragging before 'gale toh'"),
    ("A7", 1202, 1232, "S3: the porch wide; her close starts under '...ungli nahi hataunga'"),
    ("A8", 1404, 1612, "S4: sky, plane, airport; his lines move onto her chair shot as phone voice"),
    ("A9", 1872, 1890, "S5: ring tail of her calling shot"),
    ("A10", 1890, 1905, "S5: office shot head (phone already at his ear)"),
    ("A11", 2444, 2459, "S6: the head-up of the hook echo"),
    ("A12", 2637, 2660, "S6: the boys running down the lane"),
    ("A13", 2904, 2958, "S8: the trunk insert (S7 > S8-02 through a warm dip)"),
    ("A14", 3018, 3063, "S8: shoe placement (2.8 > 1.3 s)"),
    ("A15", 3132, 3140, "S8: head of the boys stopping and turning"),
    ("A16", 3393, 3421, "S9: corridor walk before his first line (dip kept)"),
    ("A17", 4002, 4056, "S10: his back at the gate (3.0 > 1.2 s, match dissolve kept)"),
    ("A18a", 4056, 4070, "S10: the hand reaching to the switch (press kept)"),
    ("A18b", 4100, 4110, "S10: tail of the switch shot (shot 1.0 s)"),
    ("A19", 4259, 4307, "S10: her hurry down the hall"),
]
PIC = sorted(PIC, key=lambda x: x[1])
NF11 = NF10 - sum(b - a for _, a, b, _ in PIC)

# the two warm dips (r10 frames): 6 frames of the outgoing shot past its hold, 6 of the incoming shot's head
DIP_A8 = (1398, 1612)          # S3-05c-cu (its push running on) > S4 her chair shot
DIP_A13 = (2898, 2958)         # S7-H3-cu (its push running on) > S8-02 (her face with the shoes)
DIP_N = 6


def pic_map(f11):
    """r11 frame -> r10 frame"""
    g = f11
    for _, a, b, _ in PIC:
        if g >= a:
            g += b - a
        else:
            break
    return g


def r10_to_r11_frame(g):
    """r10 frame -> r11 frame (a removed frame maps to the first r11 frame after its window)"""
    out = g
    for _, a, b, _ in PIC:
        if g >= b:
            out -= b - a
        elif g >= a:
            out -= g - a
    return out


def t_pic(t10):
    """r10 seconds -> r11 seconds along the picture"""
    s = t10
    for _, a, b, _ in PIC:
        a_, b_ = a / FPS, b / FPS
        if t10 >= b_:
            s -= b_ - a_
        elif t10 > a_:
            s -= t10 - a_
    return s


# ---------------- audio windows (seconds, r10 clock), one list per stem class ----------------
def _w(a, b):
    return (a / FPS, b / FPS)


_GEN = {n: _w(a, b) for n, a, b, _ in PIC}
_GEN["A1"] = _w(153, 174)            # after her wet breath (4.75 s), before the bloom swell's rise (5.15 s)
_GEN["A7"] = (41.10, 42.10)          # after "...ungli nahi hataunga!" ends (41.063): the line plays whole over the cut
_GEN["A9"] = (1871 / FPS, 1889 / FPS)   # A9+A10 one frame earlier: the pickup click (1904.0) lands on the office cut
_GEN["A10"] = (1889 / FPS, 1904 / FPS)
_GEN["A11"] = _w(2429, 2444)         # the S5 > S6 dissolve's room tail: "aa rahi hoon!" and the echo's bell stay whole
_GEN["A13"] = _w(2904, 2958)
AUD_VOICE = dict(_GEN)
AUD_SCENE = dict(_GEN)
AUD_SCENE["A6"] = _w(682, 706)       # the honk (s3 3.95-4.40 s) stays on the 01a cut; the thumps and drag go
SWELL_A1 = (4.40, 5.10)              # the hook's bloom swell (silent before 5.1 s) moves 0.7 s earlier with the bloom


def wins(d):
    return sorted(d.values())


def t_aud(t10, d=None):
    """r10 seconds -> r11 seconds along an audio window list"""
    s = t10
    for a, b in wins(d or AUD_VOICE):
        if t10 >= b:
            s -= b - a
        elif t10 > a:
            s -= t10 - a
    return s


# ---------------- A8: his two phone lines on her chair shot ----------------
HER = 1612                           # r10 frame: her chair shot's first frame (scene 4 local 214)
A8_LINE_A_AT = 0.40                  # s after her shot starts: "Mummy! Pahunch gaya!" (1.56 s)
A8_EXHALE_K, A8_HAND0, A8_FACE0, A8_LINE_B_K, A8_TEAR0 = 279, 281, 287, 291, 329   # scene 4 local frames (her shot 214-)
# her exhale 0.2 s after line A, her hand off the phone 2 frames later, B 0.5 s after the hand (as r10), the tear 1.27 s
# into B (on "kha liya!", as r10)

# ---------------- S10: the faint bell from the cut to her face to his hand sliding off (S10-13b) ----------------
S10_F0 = 3966                        # r10 frame of scene 10 local 0
BELL_FAINT = (530 / FPS, 1086 / FPS)  # scene 10 local s: bell_stop (cut to S10-09a) .. b13 (13a > 13b, the hand slides)


# ---------------- cutting audio along a window list ----------------
def merge(ws):
    out = []
    for a, b in sorted(ws):
        if out and a <= out[-1][1] + 1e-6:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def edl_audio(x, ws, sr, n_out, xf=0.04, xfs=None):
    """x (r10 clock, samples first) with the windows [a, b) s taken out; an equal-power crossfade of xf s centred on
    each join (xfs: per-window crossfade s, keyed by round(window start, 3)). Returns n_out samples (r11 clock)."""
    import numpy as np
    ws = merge(ws)
    t11 = np.arange(n_out, dtype=np.float64) / sr
    off = np.zeros(n_out)
    joins = []
    cum = 0.0
    for a, b in ws:
        a11 = a - cum
        joins.append((a11, cum, cum + (b - a), round(a, 3)))
        cum += b - a
        off[t11 >= a11] = cum
    take = lambda o, k: x[np.clip(np.round((t11[k] + o) * sr).astype(np.int64), 0, len(x) - 1)]   # noqa: E731
    y = take(off, slice(None))
    for a11, o0, o1, key in joins:
        h = (xfs or {}).get(key, xf) / 2
        i0, i1 = max(int((a11 - h) * sr), 0), min(int((a11 + h) * sr), n_out)
        if i1 - i0 < 2:
            continue
        k = slice(i0, i1)
        u = np.linspace(0, 1, i1 - i0)
        wo, wi = np.cos(u * np.pi / 2), np.sin(u * np.pi / 2)
        if x.ndim == 2:
            wo, wi = wo[:, None], wi[:, None]
        y[k] = take(o0, k) * wo + take(o1, k) * wi
    return y
