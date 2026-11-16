"""Thoda Waqt S1, animation Step 1 version A: the joins rebuilt from the research (soft cuts, few dissolves).

Rebuild 2026-11-16 from docs/research/smooth-shot-changes-2026-11-16.md, Part 3 (join by join). The earlier
smoothing pass (0.8 to 1.0 s dissolves everywhere, gamma 1.6 mixing, 14 to 16 frame pose swaps) made 49% of the
scene a double exposure and put a brightness bump on every join; its render is kept as
S1-slideshow-vA-long-dissolves.mp4. Now:
- plain sRGB mixing (MIX = 1.0);
- same-moment angle changes are SOFT CUTS of 0.3 s; a dissolve only where it means something (17.1: his eyes, then
  what he loses, 0.45 s); the impact join on the knee splash stays (24.445, 0.25 s); 29.0 stays 1.0 s; 32.4 is 0.5 s
  and the last push runs 1.18 to 1.35;
- 6.35 (two drawings of his face): 8 frames with the eyes registered on the eyes, place AND size; 12.9 (cut-in to the
  eyes): 6 frames, the eyes' midpoint on the same screen point, shot 6 pushing toward his eyes; 23.4 (pull-out to the
  full figure): 6 frames with his head on the same screen point (join centre 23.56 so shot 11's swap at 22.6 stays
  0.5 s clear);
- pose swaps 8 frames, nothing changing within 0.5 s of a join (the fall's own swap is the action and is exempt);
  shot 8's swap dropped (holds S1-05ta); shot 10's swap ends on 'her gone' 21.32; shot 11's swap starts at 22.6;
- kept: every camera moves at one steady speed through its joins (moving to moving; ease only at the scene's first
  moments and onto the match frame), all pushes in, and the eye-trace placement at the other joins.
Times in "frames" are 24 fps frames (FR = 1/24); --fps renders at another rate with the same timing.

THE FALL (2026-11-16, Sourabh): one new frame, S1-07c (s1-recut/frames: the S1-07b plate with his knees halfway to
the road). S1-07a holds; a to b (knees give) 23.83 to 24.17 (8 fr, half way at 24.0, fully in on knees_give); b to c
from 24.35 (3 fr, fast); then a CUT ON ACTION into the top view S1-07t: a 4 frame soft cut 24.40 to 24.57, fully in
on the knee splash. His fall starts in the low wide and finishes in the top view. (anim/S1/fall/ frames are not used.)

Writes timing-shots-vA.json and S1-slideshow-vA.mp4 (1080x1920, 24 fps, H.264 + AAC, the final audio).
Run:  python build_slideshow_vA.py [--json-only] [--fps 30 --out NAME.mp4] [--strip T0 T1]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
BOARD = PROJ / "board"
AUDIO = PROJ / "audio/S1/S1-FINAL-snehithane.wav"


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


KNEE = "--knee" in sys.argv  # alternate: the knee-impact insert S1-07i1 between the fall and the top view
# THE END CREEP (Sourabh 2026-11-16: "never hold a still picture"): the final push never stops. It eases DOWN to a slow
# steady creep (CREEP: zoom grows 0.75% a second) instead of landing; the match frame S1-08c3 comes in at the board's
# framing (full plate) and keeps creeping through the cut (34.67) and the music ring-out to the last frame (39.67).
# The match frame for Scene 2 is S1-08c3's framing at 34.67 (timing json). --hold-end renders the old still ending.
HOLD_END = "--hold-end" in sys.argv
CREEP = 0.0 if HOLD_END else 0.0075
OUT = HERE / arg("--out", "S1-slideshow-vA-knee.mp4" if KNEE else "S1-slideshow-vA.mp4")
W, H = 1080, 1920
RFPS = int(arg("--fps", 24))  # render rate
FR = 1 / 24                  # timing unit: swaps and joins are written in 24 fps frames
RATE_CAP = 0.04              # max zoom change per second for the board's pushes
MIN_IN_ZOOM = 1.06           # incoming shots start at least this tight, so their crop can move for the eye trace
SWAP = 8                     # pose swap length (frames)

konte = {c["id"]: c for c in json.load(open(BOARD / "konte.json"))["cuts"]}
tj = json.load(open(PROJ / "audio/S1/timing.json"))
SCENE_END = tj["total"]  # 34.67 since the end trim
BEAT = tj["beats"]
FULL = [0.0, 0.0, 100.0, 100.0]


def zoom(box):
    return 100.0 / box[2]


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def at_zoom(z, cx, cy):
    """Box at zoom z centred on (cx, cy) percent, clamped inside the plate."""
    w = 100.0 / z
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def centre(box):
    return box[0] + box[2] / 2, box[1] + box[3] / 2


def kbox(cid):
    p = konte[cid]["panels"][0]
    return p.get("box"), p.get("end")


def board_cam(cid, vis_len):
    """The board's box -> end move for cut cid, at the board's speed (part way on a shorter shot), capped to RATE_CAP."""
    b, e = kbox(cid)
    e2 = lerp(b, e, min(1.0, vis_len / konte[cid]["secs"]))
    dz = zoom(e2) - zoom(b)
    if abs(dz) > RATE_CAP * vis_len:
        k = RATE_CAP * vis_len / abs(dz)
        if dz > 0:
            e2 = lerp(b, e2, k)
        else:
            b = lerp(e2, b, k)
    return b, e2


# ---- joins: (centre, length s, kind, why). Kinds: soft (same moment, new angle), meaning (a dissolve that says
# something), impact (fully in on the sound), registered (two drawings of one subject, matched on screen).
SPLASH = BEAT["knee_splash"]
FALL_XD = 4 * FR  # the cut on action: 4 frames, fully in on the splash
FALL_JOIN = round(SPLASH - FALL_XD / 2, 3)  # 24.487: 24.40 to 24.57
JOINS = [
    (2.0, 0.3, "soft", "her line runs across it"),
    (3.80, 0.3, "soft", "his face fully in at 3.95 on 'Bhool jao' (3.872)"),
    (6.35, 8 * FR, "registered", "two drawings of his face: eyes on eyes, place and size; in before his line 6.708"),
    (9.7, 0.3, "soft", "his last words carry it"),
    (11.1, 0.3, "soft", "back to the shot-3 setup; in before 'Kaha tha to?' 11.42"),
    (12.9, 6 * FR, "registered", "cut-in to his eyes: eye midpoint on the same screen point; in before 'Ab' 13.22"),
    (17.1, 0.45, "meaning", "his eyes, then what he loses; in before her first step 17.47"),
    (18.51, 0.3, "soft", "0.5 s clear of the boot swap (19.16)"),
    (20.15, 0.3, "soft", "in before the drip 20.48"),
    (21.95, 0.3, "soft", "0.5 s after shot 10's swap, 0.5 s before shot 11's (22.6)"),
    (23.56, 6 * FR, "registered", "pull-out to the full figure: his head on the same screen point"),
    (FALL_JOIN, FALL_XD, "cut on action", "his fall finishes in the top view; fully in on the knee splash 24.57"),
    (29.0, 1.0, "meaning", "time: the top view hold, then his hands"),
    (32.4, 0.5, "soft", "32.15 to 32.65, the grip settled first"),
]
T = [0.0] + [c for c, *_ in JOINS] + [SCENE_END]
XDS = {round(c, 3): x for c, x, *_ in JOINS}


def xd(t):
    return XDS.get(round(t, 3), 0.0)


def vis(start, end, first=False, last=False):
    return (start if first else start - xd(start) / 2), (end if last else end + xd(end) / 2)


def L(i):
    a, b = vis(T[i - 1], T[i], i == 1, i == 15)
    return b - a


SHOTS = []


def shot(n, ids, plates, cam, subj, fades=(), note="", fixed=(), hold_last=0.0, ease="lin", zooms=None):
    """plates: frame names; cam: (from_box, to_box) over the shot's whole visible length (zooms overrides the two
    zooms, keeping the centres); subj: where the eye is (plate %) on the first plate at the start and the last plate
    at the end; fades: [(from, to, start, frames)]."""
    if zooms:
        cam = (at_zoom(zooms[0], *centre(cam[0])), at_zoom(zooms[1], *centre(cam[1])))
    SHOTS.append(dict(n=n, ids=ids, start=T[n - 1], end=T[n], plates=plates, cam=cam, subj=subj, fades=list(fades),
                      note=note, fixed=set(fixed), hold_last=hold_last, ease=ease))


def sw(centre_t):
    """Start time of an 8 frame swap centred on a time."""
    return centre_t - SWAP / 2 * FR


EYES3, EYES4 = (39.6, 38.0), (39.0, 30.4)   # S1-02a / S1-03c eye midpoints (plate %), eye spacing 14.2 / 14.6
EYES6, EYES7 = (39.2, 36.4), (53.3, 53.4)   # S1-04sb / S1-04ea eye midpoints
HEAD11, HEAD12 = (39.3, 25.3), (41.7, 22.7)  # S1-06b / S1-07a head centres

shot(1, ["S1-00w"], ["S1-00w"], (FULL, at_zoom(1.05, 50, 52)), ((20, 52), (20, 52)), ease="start",
     note="Wide. Slow push 1.00 to 1.05 (eases in at the very start only). Her line 1 starts at 0.35.")
shot(2, ["S1-01"], ["S1-01"], board_cam("S1-01", L(2)), ((32, 30), (32, 30)),
     note="Over her shoulder, push toward his face. Her line 1 ends 2.38 on this shot.")
shot(3, ["S1-02a"], ["S1-02a"], board_cam("S1-02", L(3)), (EYES3, EYES3), zooms=(1.06, 1.15),
     note="'Bhool jao mujhe' 3.87 (fully in 3.95). ONE plate, S1-02a, held still under the slow push.")
shot(4, ["S1-03c", "S1-03d"], ["S1-03c", "S1-03d"], board_cam("S1-03c", L(4)), (EYES4, (37, 30)),
     fades=[(0, 1, 8.70, SWAP)],
     note="His line from 6.71. Comes in on S1-02a's eyes (registered, 8 fr). c to d at 8.70 (8 fr) on 'kabhi "
          "chhodkar'.")
shot(5, ["S1-03ha"], ["S1-03ha"], board_cam("S1-03h", L(5)), ((20, 62), (20, 62)),
     note="His line's last words run over it. ONE plate, S1-03ha (hand hanging), clean 9.85 to 10.95.")
shot(6, ["S1-04sa", "S1-04sb"], ["S1-04sa", "S1-04sb"], board_cam("S1-04s", L(6)), (EYES6, EYES6),
     zooms=(1.08, 1.18), fades=[(0, 1, sw(BEAT["her_shrug"]), SWAP)],
     note="'Kaha tha to?' 11.42. a to b centred on the shrug 12.02 (8 fr). The push heads for his eyes, so the "
          "cut-in at 12.9 lands eyes on eyes.")
shot(7, ["S1-04ea", "S1-04en"], ["S1-04ea", "S1-04en"], (FULL, kbox("S1-04e")[1]), (EYES7, EYES7),
     zooms=(1.10, 1.18), fades=[(0, 1, 14.50, SWAP)],
     note="'Ab mann badal gaya' 13.22. One steady push. a to b at 14.50 after 'gaya' (8 fr).")
shot(8, ["S1-05ta"], ["S1-05ta"], board_cam("S1-05t", L(8)), ((35, 55), (35, 55)),
     note="Her exit, dissolving in from his eyes (0.45 s). ONE plate, S1-05ta: the umbrella swap is dropped (the "
          "umbrella slide is a later layer).")
shot(9, ["S1-05ja", "S1-05jb"], ["S1-05ja", "S1-05jb"], board_cam("S1-05j", L(9)), ((42, 55), (48, 40)),
     fades=[(0, 1, sw(19.33), SWAP)],
     note="Her boot breaks his reflection: a to b 19.16 to 19.50, half way at 19.33 (the step 19.27 sound leads).")
shot(10, ["S1-05pb", "S1-05pc"], ["S1-05pb", "S1-05pc"], board_cam("S1-05p", L(10)), ((25, 62), (25, 62)),
     fades=[(0, 1, BEAT["her_gone"] - 0.02 - SWAP * FR, SWAP)],
     note="The drip 20.48 on the shot fully in. b to c (the dark takes her, the hand closes) 20.97 to 21.30, "
          "done on 'her gone' 21.32.")
shot(11, ["S1-06a", "S1-06b"], ["S1-06a", "S1-06b"], board_cam("S1-06", L(11)), ((38, 25), HEAD11),
     fades=[(0, 1, 22.60, SWAP)],
     note="His gaze follows, then drops: a to b from 22.60 (8 fr).")
shot(12, ["S1-07a", "S1-07b", "S1-07c"], ["S1-07a", "S1-07b", "S1-07c"], board_cam("S1-07", L(12)),
     (HEAD12, (40, 55)), fades=[(0, 1, BEAT["knees_give"] - SWAP * FR, SWAP), (1, 2, 24.35, 3)],
     note="The fall (an action beat): comes in with his head matched (6 fr). a holds; a to b (knees give) 23.83 to "
          "24.17 (8 fr, half way at 24.0); b to c (knees halfway to the road) from 24.35 (3 fr, fast); then a CUT ON "
          "ACTION into the top view: 4 frames, 24.40 to 24.57, fully in on the knee splash.")
shot(13, ["S1-07t"], ["S1-07t"], (FULL, at_zoom(1.20, 35, 68)), ((33, 58), (33, 58)),
     note="Top view, him knelt small in the wet lane, fully in on the splash 24.57. One steady push IN toward him "
          "that keeps moving through the join out.")
shot(14, ["S1-08ga", "S1-08gb"], ["S1-08ga", "S1-08gb"], (FULL, at_zoom(1.06, 50, 58)), ((52, 62), (52, 60)),
     fades=[(0, 1, 31.10, SWAP)],
     note="Close on his hands on his thighs (the tear lands 30.37). The grip: ga to gb 31.10 to 31.43 (8 fr), "
          "after his cry starts 30.52; settled 0.7 s before the join.")
_b, _e = kbox("S1-08r")
_u = (_b[2] - 100 / 1.18) / (_b[2] - _e[2])
# 2026-11-16 (Sourabh): the final frame is S1-08c3 (his suppressed cry: gritted teeth, a tear line), the push plate
# S1-08b3 (same drawing, same face). Until S1-08b3.png exists, S1-08b stands in for it (PLATE_PATHS below).
shot(15, ["S1-08b3", "S1-08c3"], ["S1-08b3", "S1-08c3"], (lerp(_b, _e, _u), _e), ((48, 31), (48, 31)),
     fades=[(0, 1, SCENE_END - 0.5 - SWAP * FR, SWAP)], fixed=["S1-08c3"], hold_last=0.5, ease="end",
     note="The one final view: the board's push, now 1.18 to 1.35, to his bowed head, moving as it comes in and "
          "easing out to land at 34.17 as the drawn match frame c comes in (8 fr); c still to the cut 34.67 and "
          "held under the music ring-out to 39.67. His second small catch (33.6) is on this view.")

DROPPED = [
    ("S1-01f", "her hand tightens on the umbrella"),
    ("S1-03f", "his half step (feet)"),
    ("S1-06w", "him alone, wide"),
    ("S1-07i1", "knee impact insert"),
    ("S1-08i2", "the drop in the puddle"),
    ("S1-08a", "kneel medium close (vA: the four ending shots are long enough without it)"),
    ("S1-08da", "chin close-up for the first tear (vA: the tear lands on the hands close-up instead)"),
]
PLATES_DROPPED = [("S1-03hb", "shot 5 hand lifted (A2: no hand movement, holds ha)"),
                  ("S1-02b", "shot 3 eyes and brows plate (vA holds a)"),
                  ("S1-02c", "shot 3 mouth and shoulders plate (vA holds a)"),
                  ("S1-04sc", "shot 6 settle after the shrug"), ("S1-05pa", "shot 10 first plate (her nearer)"),
                  ("S1-05tb", "shot 8 umbrella moved on (rebuild: swap dropped; the umbrella slide is a later layer)")]


# ---- placement across joins: eye trace everywhere, registration where the join says so
def screen(p, box):
    return (p[0] - box[0]) / box[2] * 100, (p[1] - box[1]) / box[3] * 100


def reach(p, z):
    """Screen range (per axis) where plate point p can sit at zoom z."""
    w = 100.0 / z
    return [((p[i] - (100 - w)) / w * 100, p[i] / w * 100) for i in range(2)]


def aim(p, z, target):
    w = 100.0 / z
    return [min(max(p[0] - target[0] * w / 100, 0.0), 100 - w), min(max(p[1] - target[1] * w / 100, 0.0), 100 - w),
            w, w]


def meet(ro, ri):
    """Closest screen points of two reach ranges (per axis): the shared middle if they overlap, else facing edges."""
    to, ti = [], []
    for (a0, a1), (b0, b1) in zip(ro, ri):
        lo, hi = max(a0, b0), min(a1, b1)
        if lo <= hi:
            to.append((lo + hi) / 2)
            ti.append((lo + hi) / 2)
        elif a1 < b0:
            to.append(a1)
            ti.append(b0)
        else:
            to.append(a0)
            ti.append(b1)
    return to, ti


for s in SHOTS[1:]:  # room to move the crop; keep the push amount (at least 0.03) from there
    f, e = s["cam"]
    if zoom(f) < MIN_IN_ZOOM:
        push = max(zoom(e) - zoom(f), 0.03)
        s["cam"] = (at_zoom(MIN_IN_ZOOM, *centre(f)), at_zoom(MIN_IN_ZOOM + push, *centre(e)))
# 6.35: two drawings of his face, size matched too (eye spacing 14.2 on S1-02a, 14.6 on S1-03c)
s3, s4 = SHOTS[2], SHOTS[3]
z4 = zoom(s3["cam"][1]) * 14.2 / 14.6
s4["cam"] = (at_zoom(z4, *centre(s4["cam"][0])), at_zoom(z4 + 0.08, *centre(s4["cam"][1])))

EYE = []
for k in range(len(SHOTS) - 1):
    so, si = SHOTS[k], SHOTS[k + 1]
    po, pi = so["subj"][1], si["subj"][0]
    eo, ei = screen(po, so["cam"][1]), screen(pi, si["cam"][0])
    to, ti = meet(reach(po, zoom(so["cam"][1])), reach(pi, zoom(si["cam"][0])))
    si["cam"] = (aim(pi, zoom(si["cam"][0]), ti), si["cam"][1])
    so["cam"] = (so["cam"][0], aim(po, zoom(so["cam"][1]), to))
    eo2, ei2 = screen(po, so["cam"][1]), screen(pi, si["cam"][0])
    j = JOINS[k]
    EYE.append(dict(join=j[0], kind=j[2], before=[round(x, 1) for x in (*eo, *ei)],
                    after=[round(x, 1) for x in (*eo2, *ei2)], jump_before=round(math.dist(eo, ei), 1),
                    jump_after=round(math.dist(eo2, ei2), 1)))
# the last push must land exactly on the board's end framing (the match frame): shot 15's end is never re-aimed
SHOTS[-1]["cam"] = (SHOTS[-1]["cam"][0], _e)

# sideways drift at most DRIFT_CAP % of the frame per second (research checklist: no motion blur, 3%/s): where the
# placement asks for more, the end at the less important join gives way (registered joins and the landing hold)
DRIFT_CAP = 3.0
PRIO = {"registered": 2, "impact": 1, "cut on action": 1, "meaning": 1, "soft": 0}


def _span(s):
    a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == 15)
    return (s["end"] - s["hold_last"] if s["n"] == 15 else b) - a


for k, s in enumerate(SHOTS):
    f, e = s["cam"]
    (fx, fy), (ex, ey) = centre(f), centre(e)
    d, cap = math.hypot(ex - fx, ey - fy), DRIFT_CAP * _span(s)
    if d <= cap:
        continue
    p_in = 9 if k == 0 else PRIO[JOINS[k - 1][2]]
    p_out = 9 if k == len(SHOTS) - 1 else PRIO[JOINS[k][2]]
    u = 1 - cap / d  # share of the path to take back
    if p_in > p_out:     # keep the start, bring the end closer
        e = at_zoom(zoom(e), ex + (fx - ex) * u, ey + (fy - ey) * u)
    elif p_out > p_in:   # keep the end, bring the start closer
        f = at_zoom(zoom(f), fx + (ex - fx) * u, fy + (ey - fy) * u)
    else:                # both give way
        mx, my = (fx + ex) / 2, (fy + ey) / 2
        f = at_zoom(zoom(f), fx + (mx - fx) * u, fy + (my - fy) * u)
        e = at_zoom(zoom(e), ex + (mx - ex) * u, ey + (my - ey) * u)
    s["cam"] = (f, e)
for k, row in enumerate(EYE):  # the jumps as built (after the drift cap)
    so, si = SHOTS[k], SHOTS[k + 1]
    eo, ei = screen(so["subj"][1], so["cam"][1]), screen(si["subj"][0], si["cam"][0])
    row["built"] = [round(x, 1) for x in (*eo, *ei)]
    row["jump_built"] = round(math.dist(eo, ei), 1)
for s in SHOTS:
    assert zoom(s["cam"][1]) >= zoom(s["cam"][0]) - 1e-9, f"shot {s['n']} pulls back"

# ---- the knee alternate (--knee; Sourabh's "if it fits"): S1-07b -> S1-07c, then the 4 frame cut lands on the knee
# insert S1-07i1 exactly on the splash 24.57 (cut on the impact), held 0.7 s with a tiny push toward the splash, then
# a 6 frame soft cut into the top view S1-07t, whose push runs exactly as in the main version.
KNEE_SPOT = (55, 63)        # the knee in the splash (plate %)
KNEE_OUT = 25.27            # the soft cut into the top view starts here (insert fully on screen 24.57 to 25.27)
if KNEE:
    s13 = SHOTS[12]
    a13, _ = vis(s13["start"], s13["end"])
    b_in = KNEE_OUT + 6 * FR
    k0 = aim(KNEE_SPOT, 1.06, screen(SHOTS[11]["subj"][1], SHOTS[11]["cam"][1]))
    top_at = screen(s13["subj"][0], lerp(*s13["cam"], (b_in - a13) / (vis(s13["start"], s13["end"])[1] - a13)))
    k1 = aim(KNEE_SPOT, 1.10, top_at)
    s13["ids"] = ["S1-07i1", "S1-07t"]
    s13["plates"] = ["S1-07i1", "S1-07t"]
    s13["fades"] = [(0, 1, KNEE_OUT, 6)]
    s13["pcam"] = {"S1-07i1": (k0, k1, a13, b_in)}
    s13["note"] = ("Knee alternate: the 4 frame cut on the impact lands on the knee insert S1-07i1 fully in on the "
                   "splash 24.57; held to 25.27 with a tiny push 1.06 to 1.10 toward the splash; a 6 frame soft cut "
                   "(25.27 to 25.52) into the top view S1-07t, whose push runs as in the main version. " + s13["note"])

# nothing changes within 0.5 s of a join (the fall's swaps are the action itself and run into its cut: exempt)
SWAPS = [(s["n"], st, st + fr * FR) for s in SHOTS for _, _, st, fr in s["fades"]]
for n, a, b in SWAPS:
    if n == 12:
        continue
    for c, x, *_ in JOINS:
        ja, jb = c - x / 2, c + x / 2
        clear = 0.5 - 1e-3
        assert b <= ja - clear or a >= jb + clear, f"shot {n} swap {a:.2f}-{b:.2f} too near join {c}"


# ---- motion and mixing
def ease_start(x, x0):
    return (x * x / (2 * x0) if x < x0 else x - x0 / 2) / (1 - x0 / 2)


def ease(kind, x):
    x = min(1.0, max(0.0, x))
    if kind == "inout":
        return 0.5 - 0.5 * math.cos(math.pi * x)
    if kind == "start":  # accelerates over the first quarter, then steady
        return ease_start(x, 0.25)
    if kind == "end":  # steady, then decelerates over the last 40%: lands (HOLD_END) or slows to the creep speed
        return (1 - END_SLOPE) * (1 - ease_start(1 - x, 0.4)) + END_SLOPE * x
    return x  # "lin": one steady speed through the joins


def _end_slope():
    """Shot 15's ease ends at the creep speed instead of 0: the share of linear motion c with
    (1/z) dz/dt = CREEP at the landing (box width w lerps from wf to we over the span)."""
    s = SHOTS[-1]
    a, _ = vis(s["start"], s["end"], False, True)
    span = s["end"] - s["hold_last"] - a
    wf, we = s["cam"][0][2], s["cam"][1][2]
    return CREEP * span * we / (wf - we)


END_SLOPE = _end_slope()


def creep_box(t):
    """S1-08c3 (the drawn match frame): the full plate when it is fully in (34.17), then creeping in toward his bowed
    head at CREEP per second, never stopping (through 34.67 and the ring-out). Full plate before 34.17 (its fade-in,
    while S1-08b3 is already moving at the same creep speed underneath)."""
    t0 = SCENE_END - SHOTS[-1]["hold_last"]
    return at_zoom(1.0 + CREEP * max(0.0, t - t0), *SHOTS[-1]["subj"][1])


def box_for(s, t, name):
    """The crop of plate name in shot s at time t (every renderer uses this)."""
    if name in s["fixed"]:
        return creep_box(t) if (s["n"] == len(SHOTS) and CREEP > 0) else FULL
    return plate_box(s, t, name)


def plate_box(s, t, name=None):
    if name in s.get("pcam", {}):
        f, e, a, b = s["pcam"][name]
        return lerp(f, e, (t - a) / (b - a))
    a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == 15)
    if s["n"] == 15:
        b = s["end"] - s["hold_last"]
    f, e = s["cam"]
    return lerp(f, e, ease(s["ease"], (t - a) / (b - a)))


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, fr in s["fades"]:
        k = ease("inout", (t - st) / (fr * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    return w


MIX = 1.0  # plain sRGB mixing (the research: linear light puts a brightness bump on every join in this dark scene)
LIN = (np.arange(256) / 255.0).astype(np.float32) ** MIX


def to_srgb(x):
    return np.power(np.clip(x, 0.0, 1.0), 1 / MIX) * 255.0


_cache = {}
RECUT = PROJ / "s1-recut" / "frames"
PLATE_PATHS = {"S1-07c": RECUT / "S1-07c.png", "S1-08c3": RECUT / "S1-08c3.png",   # new frames not in board/frames
               "S1-08b3": RECUT / "S1-08b3.png" if (RECUT / "S1-08b3.png").exists() else BOARD / "frames" / "S1-08b.png"}


def plate(name):
    if name not in _cache:
        path = PLATE_PATHS.get(name, BOARD / "frames" / f"{name}.png")
        im = Image.open(path).convert("RGB")
        pw, ph = im.size
        if pw / ph > 9 / 16:
            bh, bw = ph, ph * 9 / 16
        else:
            bw, bh = pw, pw * 16 / 9
        _cache[name] = (im, (pw - bw) / 2, (ph - bh) / 2, bw, bh)
    return _cache[name]


def render_plate(name, box):
    im, ox, oy, bw, bh = plate(name)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    x1, y1 = x0 + bw * w / 100, y0 + bh * h / 100
    return LIN[np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x1, y1)))]


def render_shot(s, t):
    img = None
    for name, k in zip(s["plates"], weights(s, t)):
        if k <= 1e-4:
            continue
        a = render_plate(name, box_for(s, t, name)) * k
        img = a if img is None else img + a
    return img


def frame(t):
    """The picture at t. After the cut (SCENE_END) the last shot stays on screen and its camera keeps creeping (the
    camera clock is the real t; only the choice of shot is clamped)."""
    tc = t if CREEP > 0 else min(t, SCENE_END - 1e-6)
    t = min(t, SCENE_END - 1e-6)
    out = None
    for i, s in enumerate(SHOTS):
        a, b = vis(s["start"], s["end"], i == 0, i == len(SHOTS) - 1)
        if not (a <= t < b):
            continue
        k = 1.0
        xa, xb = xd(s["start"]), xd(s["end"])
        if i > 0 and t < s["start"] + xa / 2:
            k = ease("inout", (t - a) / xa)
        if i < len(SHOTS) - 1 and t > s["end"] - xb / 2:
            k = min(k, 1 - ease("inout", (t - (s["end"] - xb / 2)) / xb))
        if k <= 1e-4:
            continue
        a_img = render_shot(s, tc if i == len(SHOTS) - 1 else t) * k
        out = a_img if out is None else out + a_img
    return np.clip(to_srgb(out) + 0.5, 0, 255).astype(np.uint8)


# ---- the numbers (research Part 2 checklist)
def metrics():
    blends = sorted([(c - x / 2, c + x / 2) for c, x, *_ in JOINS] + [(a, b) for _, a, b in SWAPS])
    merged = []
    for a, b in blends:
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    mid = sum(b - a for a, b in merged)
    edges = [0.0] + [x for ab in merged for x in ab] + [SCENE_END]
    clean = [(edges[i], edges[i + 1]) for i in range(0, len(edges), 2)]
    short = min(clean, key=lambda ab: ab[1] - ab[0])
    motion = []
    for s in SHOTS:
        a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == 15)
        if s["n"] == 15:
            b = s["end"] - s["hold_last"]
        (fx, fy), (ex, ey) = centre(s["cam"][0]), centre(s["cam"][1])
        motion.append(dict(shot=s["n"], drift_pct_s=round(math.hypot(ex - fx, ey - fy) / (b - a), 1),
                           push_pct_s=round((zoom(s["cam"][1]) - zoom(s["cam"][0])) / (b - a) * 100, 1)))
    return dict(changes=len(JOINS) + len(SWAPS), joins=len(JOINS), swaps=len(SWAPS),
                changes_per_s=round((len(JOINS) + len(SWAPS)) / SCENE_END, 3),
                seconds_per_change=round(SCENE_END / (len(JOINS) + len(SWAPS)), 2),
                mid_blend_share=round(mid / SCENE_END, 3),
                shortest_clean=[round(short[0], 2), round(short[1], 2), round(short[1] - short[0], 2)],
                clean_under_1s=[[round(a, 2), round(b, 2)] for a, b in clean if b - a < 1.0],
                motion=motion)


def boxes_summary(s):
    res = {}
    for name in s["plates"]:
        if name in s["fixed"]:
            if CREEP > 0:
                mb = creep_box(SCENE_END)
                res[name] = (f"full plate at {SCENE_END - s['hold_last']:.2f}, then a creep of {CREEP * 100:.2f}% "
                             f"a second to the last frame; at the cut {SCENE_END} (Scene 2's match frame) zoom "
                             f"{zoom(mb):.4f}, box {[round(v, 2) for v in mb]}")
            else:
                res[name] = "still, full frame"
            continue
        f, e = s["cam"]
        res[name] = (f"{zoom(f):.3f} to {zoom(e):.3f}, centre ({centre(f)[0]:.1f}, {centre(f)[1]:.1f}) to "
                     f"({centre(e)[0]:.1f}, {centre(e)[1]:.1f})")
    return res


def write_json():
    rows = []
    for s in SHOTS:
        rows.append(dict(shot=s["n"], ids=s["ids"], start=round(s["start"], 3), end=round(s["end"], 3),
                         length=round(s["end"] - s["start"], 3), plates=[f"frames/{p}.png" for p in s["plates"]],
                         zoom=boxes_summary(s), ease=s["ease"],
                         dissolves=[{"from": s["plates"][i], "to": s["plates"][j], "start": round(st, 3),
                                     "frames": fr} for i, j, st, fr in s["fades"]],
                         note=s["note"]))
    json.dump(dict(scene="Thoda Waqt S1", version="A", fps=24, scene_end=SCENE_END, mixing="plain sRGB",
                   joins=[dict(centre=round(c, 3), length=round(x, 3), start=round(c - x / 2, 3),
                               end=round(c + x / 2, 3), kind=k, why=why) for c, x, k, why in JOINS],
                   metrics=metrics(), eye_trace=EYE,
                   note="Shot times are the join centres. eye_trace: subject screen % (x_out, y_out, x_in, y_in) "
                        "at each join, before and after placement. Built by build_slideshow_vA.py.", shots=rows,
                   dropped=[dict(id=a, what=b) for a, b in DROPPED],
                   plates_dropped=[dict(id=a, what=b) for a, b in PLATES_DROPPED]),
              open(HERE / ("timing-shots-vA-knee.json" if KNEE else "timing-shots-vA.json"), "w"), indent=1)


def main():
    write_json()
    m = metrics()
    print(f"S1: {m['changes']} changes ({m['joins']} joins + {m['swaps']} swaps) = {m['changes_per_s']}/s (one per "
          f"{m['seconds_per_change']} s); mid-blend {m['mid_blend_share'] * 100:.1f}%; shortest clean stretch "
          f"{m['shortest_clean'][2]} s ({m['shortest_clean'][0]} to {m['shortest_clean'][1]}); clean under 1 s: "
          f"{m['clean_under_1s']}")
    if "--json-only" in sys.argv:
        for e in EYE:
            print(e)
        print("motion per shot:", m["motion"])
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1 = float(sys.argv[i + 1]), float(sys.argv[i + 2])
        d = HERE / "_strip_vA"
        d.mkdir(exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:04d}.png")
        return
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", str(AUDIO)]).decode())
    nframes = round(dur * RFPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RFPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
         str(OUT)], stdin=subprocess.PIPE)
    end_frame = round(SCENE_END * RFPS)
    last = None
    for n in range(nframes):
        if CREEP == 0 and n >= end_frame and last is not None:
            enc.stdin.write(last)
            continue
        last = frame(n / RFPS).tobytes()
        enc.stdin.write(last)
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
