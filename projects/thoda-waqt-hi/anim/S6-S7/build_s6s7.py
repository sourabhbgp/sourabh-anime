"""Thoda Waqt Scenes 6 + 7 (ANIM-BRIEF-S6-S7-VIDEO-PREP.md, worker vid67, 2026-11-17).

v1 (default): the APPROVED audio's clock (audio/S6-S7/timing.json, mix v2: shorter laughs, S7-02 12.6 to 14.4, the pull
back 14.4 to 19.19, the end 20.99), lip charts per syllable from the voice stem, laugh mouths from each laugh take's
envelope as the mix placed it. The five moves not animated yet are clean: the walk dips through Scene 1's empty lane,
the turn is a hard cut inside a blink, the reach a hard cut on the action (a cross showed two faces), the laugh pulse a hard swap on a burst, the lean the
S7-02 > S7-03a cut. Out: S6S7-v1.mp4 (+ -30fps), timing-v1.json, work/charts-v1.json. --plan-clock rebuilds the prep.

PREP notes follow.

PREP build: everything that does not need the final audio, on the PLAN's clock (board/S6-S7-PLAN.md). The clock lives in
a timing file (timing-plan.json, written by this script from PLAN below); when the audio is approved,
audio/S6-S7/timing.json replaces it (--audio-clock) and only the beats move.

Clock: t = 0 is the centre of the Scene 5 > S6-01 dissolve (Scene 5's file ends at its t 12.35 = our 0.35). The file
covers t -0.35 to the end (planned 20.8 = the music's cadence 19.0 + 1.8), cut on the last frame, no fade.

Cut (approved frames only, board/frames/S6-*, S7-*):
  in    dissolve 0.7 s from Scene 5 v2's OWN out-handle frames (build_s5_v2.frame, its pull back still running).
  S6-01 C10  S1-07t's camera: push 1.00 > 1.08 toward the gate. a (walking) > b (at the gate).  [walk: PLACEHOLDER]
  2.5   soft cut 6 frames on the step (gate > threshold).
  S6-02 D1   one drawing, push 1.00 > 1.04.                                                     [feet: PLACEHOLDER]
  4.0   soft cut 8 frames.
  S6-03 H1   push 1.00 > 1.06; "Mummy! Kahan ho?" lip flap.
  6.6   soft cut 8 frames (same moment, 1.6x closer, 30 degrees round).
  S6-04 H2   push 1.00 > 1.06; a > b (smile, features only) HARD inside a blink at 7.3; b > c (his turn) from 8.4,
             then the camera follows him out at picture right.                                 [turn: PLACEHOLDER]
  9.2   soft cut 8 frames (the short edit: he washed his hands).
  S7-01 K1   push 1.00 > 1.06; a: "Dho liye!"; a > b (reach, the ladle tap) at 10.4 [PLACEHOLDER]; "Chal hat!" on
             her; his laugh bursts at 12.3.
  12.6  soft cut 8 frames on the laugh.
  S7-02 K2   pull 1.04 > 1.00; laugh mouths both; a > b swap at 13.9 (the laugh pulse).
  15.2  soft cut 8 frames.
  S7-03 K1 (S7-03a, her head on his shoulder, S7-01's framing) pulling back 1.06 > 1.00, then a slow dissolve
             (inside > outside) to X (S7-03x, Scene 1's own house front, the two in its lit window) pulling back
             1.40 > 1.02 (wide at 19.0, the cadence), then a crawl 1.02 > 1.00 to the end. CUT on the last frame.
Motion design (code, plate space, one scene clock; no wind on hair or cloth, no part warps; blinks only inside picture
changes): S6-01 the wet lane (drips from the eave and the gate bars, rings where they land, the kneel-spot puddle
ripple when his step crosses it, the lamp and streetlight reflections shimmering, the porch lamp breathing, two birds
settling into the tree); S6-02 drips off the porch eave, wet porch shimmer, the lamp; S6-03 the lamp through the door;
S7-01/S7-03a the stove flame flicker and the kadhai steam; S7-02 steam at the bottom right; X drips from the eaves
(one at 19.6), rings in the puddles, the road reflections shimmering, the lamp, the warm window breathing.

Run (.venv-parler): python build_s6s7.py [--fps 30] [--still T ...] [--strip T0 T1 DIR] [--no-layers] [--no-faces]
                    [--audio-clock] [--out PATH]
"""
import json, math, subprocess, sys
V5 = "--v5" in sys.argv          # v5 (walkcut, ANIM-BRIEF-S6-S7-V5-WALKCUT.md): v4 with v3's walk to the touch (see V5 below)
V6 = "--v6" in sys.argv          # v6 (build6, ANIM-BRIEF-S6-S7-V6.md): v5 + kitchen shoulder2 + QA-FULL-FINAL #4 and #6 (needs --v5)
if V5 and "--v4" not in sys.argv:
    sys.argv.append("--v4")
V4 = "--v4" in sys.argv          # v4 (build67b, ANIM-BRIEF-S6-S7-V4.md): v3 on a warped clock (see V4 below)
if V4 and "--v3" not in sys.argv:
    sys.argv.append("--v3")
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
ROOT = PROJ.parents[1]
FRAMES = PROJ / "board" / "frames"
WORK67 = PROJ / "board" / "work" / "s67"
FACES = HERE / "faces"
sys.path.insert(0, str(PROJ / "anim" / "S3"))
import layers_s3 as L3   # noqa: E402  (steam, drift_field, _soft_mask, lum)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import layers_s67 as L67  # noqa: E402  (the full motion design pass)


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


W, H = 1080, 1920
PW, PH = 941, 1672
RFPS = int(arg("--fps", 24))
NO_LAYERS = "--no-layers" in sys.argv
NO_FACES = "--no-faces" in sys.argv
SOFT = 8 / 30
SOFT6 = 6 / 30
DX = 0.7

# ================================================================ the clock (PLAN; the audio's timing.json replaces it)
PLAN = dict(
    clock="PLAN (board/S6-S7-PLAN.md), TEMP until audio/S6-S7/timing.json is approved",
    file=[-0.35, 20.8],
    cuts={"s601_s602": 2.5, "s602_s603": 4.0, "s603_s604": 6.6, "s604_s701": 9.2, "s701_s702": 12.6,
          "s702_s703": 15.2},
    swaps={"s601_a_b": 1.4, "s604_smile_blink": 7.3, "s604_turn": 8.4, "s701_reach": 10.4, "s702_pulse": 13.9},
    dissolve_03a_x=[16.3, 17.5],
    wide=19.0,
    end=20.8,
    lines={"him_mummy_kahan_ho": [4.4, 5.5], "mum_yahan_hoon": [6.3, 8.0], "him_dho_liye": [9.4, 9.9],
           "mum_chal_hat": [11.0, 11.5]},
    laugh={"him_burst": 12.3, "her_join": 12.75, "last_burst": 17.8, "chuckle": 20.2},
    puddle_step=0.95,
    eave_drip_x=19.6,
)
CLK = PLAN
TAG = "prep"
AUDIO = None
E1 = "--v3" in sys.argv            # v3 FINAL (build67b): the approved E1 audio (timing-v5-E1.json, true final chord 16.82)
if "--plan-clock" not in sys.argv:   # v1: the approved audio's clock (audio/S6-S7/timing.json, v2 of the mix)
    TJ = json.loads((PROJ / ("audio/S6-S7/timing-v5-E1.json" if E1 else "audio/S6-S7/timing.json")).read_text())
    B = TJ["beats"]
    cut = {c["id"]: c["t"] for c in TJ["cuts"]}
    if E1:                          # E1 cuts: S7-02 = P4 12.6, S7-02b = the lean P4 > P5 13.3, S7-03x = P5 > X 15.0
        cut["S7-03"] = cut["S7-02b"]
    CLK = dict(
        clock="audio/S6-S7/timing.json (approved 2026-11-17; t 0 = Scene 5 > S6-01 dissolve centre)",
        file=[TJ["file"]["starts_at_t"], TJ["end"]],
        cuts={"s601_s602": cut["S6-02"], "s602_s603": cut["S6-03"], "s603_s604": cut["S6-04"],
              "s604_s701": cut["S7-01"], "s701_s702": cut["S7-02"], "s702_s703": cut["S7-03"]},
        swaps={"s601_a_b": 1.42, "s604_smile_blink": B["smile_swap_blink"], "s604_turn": B["turn_starts"],
               # the reach (10.4) and the ladle tap (10.9) share one drawing until the in-betweens: cut halfway
               "s701_reach": round((B["reach_for_bite"] + B["ladle_on_hand"]) / 2, 3), "s702_pulse": B["laugh_pulse_swap"]},
        dissolve_03a_x=[cut["S7-03x"], cut["S7-03x"] + 1.0] if E1 else [15.5, 16.9],
        # E1: the true final C chord lands at 16.819 (timing music.ending); X stops on it
        wide=16.82 if E1 else TJ["wide"], end=TJ["end"],
        lines={ln["id"]: [ln["voice_on"], ln["end"]] for ln in TJ["lines"]},
        laugh={"him_burst": B["laugh_burst"], "her_join": B["her_laugh_catches"]}, bite=B["bite_to_mouth"], reach=B["reach_for_bite"], left_off=B["left_flipflop_off"],
        puddle_step=B["puddle_step"], eave_drip_x=B["eave_drip"])
    TAG = arg("--tag", "v3" if "--v3" in sys.argv else "v1")
    AUDIO = PROJ / ("audio/S6-S7/S6S7-v5-E1.wav" if E1 else "audio/S6-S7/S6S7-FINAL-music.wav")
T0, T1 = CLK["file"]
C = CLK["cuts"]
SWP = CLK["swaps"]
CUTS = [C["s601_s602"], C["s602_s603"], C["s603_s604"], C["s604_s701"], C["s701_s702"], C["s702_s703"]]
DX0, DX1 = CLK["dissolve_03a_x"]
WIDE = CLK["wide"]


# ================================================================ helpers
def ease_io(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def hermite(x, s0, s1):
    x = min(1.0, max(0.0, x))
    return (-2 * x ** 3 + 3 * x ** 2) + s0 * (x ** 3 - 2 * x ** 2 + x) + s1 * (x ** 3 - x ** 2)


def f24(t):
    return int(math.floor(t * 24 + 1e-6))


def at_box(cx, cy, scale):
    w = 100 / scale
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def lerp(a, b, u):
    return a + (b - a) * u


def zoom(s0, s1, u):          # log interpolation of the scale
    return s0 * (s1 / s0) ** u


# ================================================================ shots: camera(t) -> (scale, cx, cy) in plate %
def cam601(t):
    u = (t - T0) / (CUTS[0] + SOFT6 / 2 - T0)
    return zoom(1.00, 1.08, hermite(u, 0.9, 1.0)), lerp(50, 30, u), lerp(50, 45, u)


def cam602(t):
    u = (t - CUTS[0] + SOFT6 / 2) / (CUTS[1] - CUTS[0] + SOFT6 / 2 + SOFT / 2)
    return zoom(1.00, 1.04, u), 48, lerp(50, 58, u)


def cam603(t):
    u = (t - CUTS[1] + SOFT / 2) / (CUTS[2] - CUTS[1] + SOFT)
    return zoom(1.00, 1.06, u), lerp(50, 38, u), lerp(50, 36, u)


TURN = SWP["s604_turn"]


def cam604(t):
    a, b = CUTS[2] - SOFT / 2, TURN + 0.2
    if t <= b:
        u = (t - a) / (b - a)
        return zoom(1.00, 1.06, u), lerp(50, 44, u), lerp(50, 36, u)
    # he turns and comes toward the lens, passing it at picture right: the camera eases with him (right and in)
    u = (t - b) / (CUTS[3] + SOFT / 2 - b)
    v = hermite(u, 0.45, 1.6)
    return zoom(1.06, 1.14, v), lerp(44, 60, v), lerp(36, 40, v)


def cam701(t):
    u = (t - CUTS[3] + SOFT / 2) / (CUTS[4] - CUTS[3] + SOFT)
    return zoom(1.00, 1.06, u), lerp(50, 52, u), lerp(50, 42, u)


def cam702(t):
    u = (t - CUTS[4] + SOFT / 2) / (CUTS[5] - CUTS[4] + SOFT)
    return zoom(1.04, 1.00, hermite(u, 1.0, 1.15)), 50, lerp(46, 50, u)


def cam703a(t):
    u = (t - CUTS[5] + SOFT / 2) / (DX1 - CUTS[5] + SOFT / 2)
    return zoom(1.06, 1.00, hermite(u, 1.2, 0.8)), lerp(52, 50, u), lerp(42, 50, u)


XWIN = (52.8, 37.7)          # the lit window in S7-03x (plate %)


def cam_x(t):
    if t < WIDE:
        u = (t - DX0) / (WIDE - DX0)
        v = hermite(u, 0.9, 0.35)
        return zoom(1.40, 1.02, v), lerp(XWIN[0], 50, v), lerp(XWIN[1] + 2, 50, v)
    u = (t - WIDE) / (T1 - WIDE)
    return zoom(1.02, 1.00, u), 50, 50


SHOTS = [
    dict(n=1, name="S6-01", start=T0, end=CUTS[0] + SOFT6 / 2, cam=cam601, soft_out=SOFT6),
    dict(n=2, name="S6-02", start=CUTS[0] - SOFT6 / 2, end=CUTS[1] + SOFT / 2, cam=cam602, soft_out=SOFT),
    dict(n=3, name="S6-03", start=CUTS[1] - SOFT / 2, end=CUTS[2] + SOFT / 2, cam=cam603, soft_out=SOFT),
    dict(n=4, name="S6-04", start=CUTS[2] - SOFT / 2, end=CUTS[3] + SOFT / 2, cam=cam604, soft_out=SOFT),
    dict(n=5, name="S7-01", start=CUTS[3] - SOFT / 2, end=CUTS[4] + SOFT / 2, cam=cam701, soft_out=SOFT),
    dict(n=6, name="S7-02", start=CUTS[4] - SOFT / 2, end=CUTS[5] + SOFT / 2, cam=cam702, soft_out=SOFT),
    dict(n=7, name="S7-03a", start=CUTS[5] - SOFT / 2, end=DX1, cam=cam703a, soft_out=DX1 - DX0),
    dict(n=8, name="S7-03x", start=DX0, end=T1, cam=cam_x, soft_out=0),
]
SOFT_IN = {1: DX, 2: SOFT6, 3: SOFT, 4: SOFT, 5: SOFT, 6: SOFT, 7: SOFT, 8: DX1 - DX0}

# picture changes inside a shot: (shot n, t, from plate, to plate, cross length s). Hard swaps have length 0.
SW_BLINK = f24(SWP["s604_smile_blink"])
BITE_T = CLK.get("bite", 11.7)
REACH_T = CLK.get("reach", 10.4)
B_LEFT_OFF = CLK.get("left_off", 3.15)
TURN_F = f24(TURN)               # v1: the turn b > c is a hard cut inside a blink (no double image)
# v1: the walk a > b dips through Scene 1's empty lane (him out 3 frames, then in 3 frames: never two of him);
# the reach a > b a short cross; the laugh pulse a hard swap on a burst (never two drawings of a face at once)
INNER = {
    # the walk through two drawn in-betweens (his figure on Scene 1's clean lane), on his steps (taps 0.55, 1.05),
    # at the gate for the latch (1.95)
    1: [(0.80, "S6-01a", "IB:walk-1", "hard", 0.0), (1.30, "IB:walk-1", "IB:walk-2", "hard", 0.0),
        (1.80, "IB:walk-2", "S6-01b", "hard", 0.0)],
    # the feet: one held drawing, plain cuts in and out (Sourabh 2026-11-17: no in-betweens for the feet)
    4: [(SW_BLINK / 24, "S6-04a", "S6-04b", "hard", 0.0), (TURN_F / 24, "S6-04b", "S6-04c", "hard", 0.0)],
    5: [(REACH_T, "S7-01a", "IB:reach-1", "hard", 0.0), (REACH_T + 0.33, "IB:reach-1", "S7-01b", "hard", 0.0),  # drawn reach
        # the bite (inbetweens/): hand up out of the kadhai, the potato at his lips on the bite sound, down to his chest
        (BITE_T - 0.28, "S7-01b", "IB:bite-1", "hard", 0.0), (BITE_T - 0.12, "IB:bite-1", "IB:bite-2", "hard", 0.0),
        (BITE_T + 0.22, "IB:bite-2", "IB:bite-3", "hard", 0.0)],
    # the lean a > b on the laugh burst through two drawn in-betweens (inbetweens/), 2 frames each
    6: [(SWP["s702_pulse"] - 4 / 24, "S7-02a", "IB:lean-1", "hard", 0.0),
        (SWP["s702_pulse"] - 2 / 24, "IB:lean-1", "IB:lean-2", "hard", 0.0),
        (SWP["s702_pulse"], "IB:lean-2", "S7-02b", "hard", 0.0)],
}
IB = HERE / "inbetweens"
IB_BOX = json.loads((IB / "boxes.json").read_text())
IB_PARENT = {"bite": "S7-01b", "lean": "S7-02a", "walk": "EMPTY:S6-01a", "reach": "S7-01a", "feet": "S6-02"}
DIP = {"S6-01a": WORK67 / "S6-01-plate-s1.png"}
DIP_AS = {"EMPTY:S6-01a": "S6-01-empty"}

# ================================================================ v3 (build67, 2026-11-17, ANIM-BRIEF-S6-S7-V3-BUILD.md)
# S7-01 = the kitchen move (moves/kitchen via hook, P1 > P2 > P3); after its window (12.6) the shot's soft out holds the
# move's LAST drawing. S7-02 = P4 (two-shot laugh) > P5 (head on his shoulder) by a soft cut on the lean (13.5);
# S7-03a = P6 (the wide hold); S7-03x = S7-03x-v2 (eyes open). v2's cut times, dissolves and camera moves kept.
V3 = "--v3" in sys.argv
V3FILES = {}
LEAN_T = 13.5
if V3:
    KP = HERE / "kitchen" / "plates"
    KMOVE = arg("--kitchen-move", "kitchen")       # the hook move that carries S7-01 (kib's drawn in-betweens may rename it)
    _kc = json.loads((HERE / "moves" / KMOVE / "frames/chart.json").read_text())
    V3FILES = {"P4": KP / "P4.png", "P5": KP / "P5.png", "P6": KP / "P6.png", "S7-03x": KP / "S7-03x-v2.png",
               "S7-01a": HERE / "moves" / KMOVE / "frames" / _kc["drawings"][-1]["plate"]}
    # v3 FINAL (build67b, E1 clock, DIRECTOR-SHORTER.md option A): S7-01 = kitchen gif2 (its hook) to 12.6; P4 two-shot
    # laugh 12.6-13.3; the lean = a 4-frame soft cut P4 > P5 at 13.3; P5 still to 14.0, then a slow pull back (crop
    # 92% > 100%, ease in) through the P5 > X dissolve 15.0-16.0; X (S7-03x-v2) pulls 90% > 100% and STOPS on the final
    # chord (16.82); last hold to the end (19.40), rain and window alive; a 6-frame fade ending on the last frame.
    # P6 and every old S7-0x plate are out.
    LEAN_T = C["s702_s703"]                          # 13.3
    P5_STILL = 14.0
    LS = 2 / 24                                      # half the 4-frame lean soft cut
    S_P5 = 1 / 0.92
    S_X = 1 / 0.90

    def cam_p4(t):
        a = CUTS[4] - SOFT / 2
        u = (t - a) / (LEAN_T + LS - a)
        return zoom(1.04, 1.00, hermite(u, 1.0, 1.0)), 50, lerp(46, 50, u)

    def cam_p5(t):
        if t <= P5_STILL:
            return S_P5, 47, 46
        u = (t - P5_STILL) / (DX1 - P5_STILL)
        v = hermite(u, 0.0, 1.3)                     # ease in: the first 0.5 s nearly invisible, still moving at 16.0
        return zoom(S_P5, 1.0, v), lerp(47, 50, v), lerp(46, 50, v)

    def cam_x3(t):
        if t >= WIDE:
            return 1.0, 50, 50                       # stopped on the chord: the last hold
        u = (t - DX0) / (WIDE - DX0)
        v = hermite(u, 1.0, 0.0)                     # moving as it appears, easing out to a stop on the chord
        return zoom(S_X, 1.0, v), lerp(XWIN[0], 50, v), lerp(45, 50, v)

    SHOTS[4]["name"] = "S7-01a"
    SHOTS[5:] = [
        dict(n=6, name="P4", start=CUTS[4] - SOFT / 2, end=LEAN_T + LS, cam=cam_p4, soft_out=2 * LS),
        dict(n=7, name="P5", start=LEAN_T - LS, end=DX1, cam=cam_p5, soft_out=DX1 - DX0),
        dict(n=8, name="S7-03x", start=DX0, end=T1, cam=cam_x3, soft_out=0),
    ]
    SOFT_IN.update({6: SOFT, 7: 2 * LS, 8: DX1 - DX0})
    INNER[5] = []                                    # the gif2 move carries reach, tap and bite (kitchen/gif2/hook.py)
    INNER[6] = []
    INNER.pop(7, None)
    FADE_N = 6                                       # the last 6 frames fade 6/7 .. 1/7 (no black frame)
    L67.use_v3(eave=CLK["eave_drip_x"])


# ================================================================ plates
_pl = {}


def _inner(w, h):
    if w / h > 9 / 16:
        bh, bw = h, h * 9 / 16
    else:
        bw, bh = w, w * 16 / 9
    return (w - bw) / 2, (h - bh) / 2, bw, bh


def base_plate(name):
    if name.startswith("IB:") and name not in _pl:          # a drawn in-between: its parent plate + the state patch
        st = name[3:]
        a = base_plate(IB_PARENT[st.split("-")[0]]).copy()
        p = np.asarray(Image.open(IB / "states" / f"{st}.png").convert("RGBA"), np.float32)
        x, y = IB_BOX[st]
        h, w = p.shape[:2]
        al = p[..., 3:] / 255
        a[y:y + h, x:x + w] = a[y:y + h, x:x + w] * (1 - al) + p[..., :3] * al
        _pl[name] = a
    if name not in _pl:
        src = DIP[name[6:]] if name.startswith("EMPTY:") else V3FILES.get(name, FRAMES / f"{name}.png")
        a = np.asarray(Image.open(src).convert("RGB"), np.float32)
        if a.shape[:2] != (PH, PW):   # 941 x 1671 / 940 x 1672 / 941 x 1670: edge rows/columns repeated (no resample)
            a = a[:PH, :PW]
            a = np.pad(a, ((0, PH - a.shape[0]), (0, PW - a.shape[1]), (0, 0)), mode="edge")
        _pl[name] = a
    return _pl[name]


# ================================================================ faces: mouths, laughs, lids (TEMP charts on the plan clock)
FBOX = json.loads((FACES / "boxes.json").read_text())
PLATE_STATE = {"him63": "aa", "him64a": "open", "him64b": "open", "him64c": "open", "him71a": "aa", "him71b": "grin", "mum71b": "closed",
               "him72a": "wide", "mum72a": "wide", "him72b": "wide", "mum72b": "wide", "two73a": "wide"}
ON_PLATE = {"S6-03": ["him63"], "S6-04a": ["him64a"], "S6-04b": ["him64b"], "S6-04c": ["him64c"], "S7-01a": ["him71a"],
            "S7-01b": ["him71b", "mum71b"], "S7-02a": ["him72a", "mum72a"], "S7-02b": ["him72b", "mum72b"],
            "S7-03a": ["two73a"]}
ON_PLATE.update({f"IB:bite-{i}": ["him71b", "mum71b"] for i in (1, 2, 3)})
ON_PLATE["IB:reach-1"] = ["him71a"]
# v3 faces (faces/v3_faces.py): mouths only on the new finals, eyes open as drawn
PLATE_STATE.update({"himP4": "wide", "mumP4": "wide", "himP5": "smile", "mumP5": "half", "twoP6": "half"})
ON_PLATE.update({"P4": ["himP4", "mumP4"], "P5": ["himP5", "mumP5"], "P6": ["twoP6"]})
_patch = {}


def patch(face, st):
    p = FACES / "states" / f"{face}-{st}.png"
    if p not in _patch:
        if not p.exists():
            _patch[p] = None
        else:
            a = np.asarray(Image.open(p).convert("RGBA"), np.float32)
            _patch[p] = (a[..., :3], a[..., 3:] / 255)
    return _patch[p]


def lay(arr, ra, xy):
    rgb, a = ra
    x, y = xy
    h, w = rgb.shape[:2]
    arr[y:y + h, x:x + w] = arr[y:y + h, x:x + w] * (1 - a) + rgb * a


def bp(points, t):
    st = points[0][1]
    for tt, s in points:
        if tt <= f24(t) / 24 + 1e-6:
            st = s
    return st


def pulses(t0, t1, period, start="wide", other="half", breaths=(), phase=0.0):
    """laugh pulses: open on every burst, half between; `breaths` = [(t, dur)] closed-smile rests."""
    pts, t, k = [], t0 + phase, 0
    while t < t1:
        pts.append((t, start if k % 2 == 0 else other))
        t += period * (0.85 + 0.3 * ((k * 7919) % 11) / 10)
        k += 1
    for bt, d in breaths:
        pts = [p for p in pts if not bt <= p[0] < bt + d] + [(bt, "smile")]
        nxt = [p for p in pts if p[0] >= bt + d]
        if not nxt:
            pts.append((bt + d, start))
    return sorted(pts)


# ---- v1 charts on the approved audio (audio/S6-S7/stems/voice.wav, 10 ms envelope, hand-checked per syllable;
# the mouth leads the sound by about one frame)
# "Mummy! Kahan ho?": Mu 4.38-4.56 | mm dip 4.58 | my 4.62-4.90 | trail to 5.05 | pause | Ka 5.30-5.42 | han 5.44-5.54 |
# ho 5.56-5.88 | trail to 6.0
HIM63 = [(-99, "smile"), (4.33, "closed"), (4.39, "o"), (4.53, "closed"), (4.59, "ee"), (4.75, "slight"), (4.81, "ee"),
         (4.93, "slight"), (5.02, "closed"), (5.26, "slight"), (5.30, "aa"), (5.40, "slight"), (5.44, "aa"),
         (5.53, "o"), (5.84, "slight"), (5.98, "closed"), (6.12, "smile")]
# "Dho liye!": Dho 9.39-9.59 | li 9.61-9.67 | ye 9.69-9.82 | the held 'e!' 9.83-10.15
HIM71A = [(-99, "closed"), (9.35, "slight"), (9.40, "o"), (9.57, "slight"), (9.62, "ee"), (9.68, "aa"), (9.80, "ee"),
          (9.90, "aa"), (10.10, "slight"), (10.20, "closed")]
# "Chal hat!": Cha 11.00-11.06 | (l) 11.08 | al 11.12-11.30 | gap 11.38-11.46 | ha 11.48-11.62 | t release 11.78
def _mum71b():
    """'Chal hat!' option A (take chalfun-3, mix of 19:22; Sourabh's pick), read off the voice stem's 10 ms envelope:
    'ch' 10.99, 'a' opens 11.03 and peaks 11.13 to 11.33, the l 11.35, a gap 11.37 to 11.43, 'hat' 11.45 to 11.61, the
    voice decays to 11.70, the t releases 11.81; the mouth leads by about a frame."""
    return [(-99, "closed"), (10.96, "ee"), (11.01, "aa"), (11.08, "slight"), (11.11, "aa"), (11.32, "slight"),
            (11.37, "closed"), (11.42, "slight"), (11.45, "aa"), (11.59, "slight"), (11.68, "closed"), (11.78, "slight"),
            (11.85, "closed"), (12.02, "smile")]


MUM71B = _mum71b()
LINE_ON = {"him63": (4.33, 6.12), "him71a": (9.35, 10.2), "mum71b": (10.96, 11.84)}


def _load(p, ss=0.0, dur=None, sr=16000):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{ss}", "-i", str(p)] + (["-t", f"{dur}"] if dur else []) + \
          ["-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def _env(x, step):
    h = int(16000 * step)
    return np.array([np.sqrt(np.mean(x[i * h:(i + 1) * h] ** 2) + 1e-12) for i in range(len(x) // h)])


def laugh_levels(take, t_on, dur, fade=0.0):
    """per 24 fps frame, the laugh take's level 0..1 as placed by audio/S6-S7/mix_s67.py: the take starts at
    t_on - onset (onset = the first sample over 6% of the peak, as the mix measures it)."""
    x = _load(PROJ / "audio/S6-S7" / take, 0, dur).copy()
    if fade:
        nf = int(fade * 16000)
        x[-nf:] *= np.linspace(1, 0, nf, dtype=np.float32)
    ons = np.argmax(np.abs(x) > np.abs(x).max() * 0.06) / 16000
    start = t_on - ons
    db = 20 * np.log10(_env(x, 1 / 24))
    top = np.percentile(db, 95)
    lvl = np.clip((db - (top - 22)) / 22, 0, 1)
    f0 = int(round(start * 24))
    LAUGH_FIT[take] = dict(take_starts_at=round(start, 3), onset_in_take=round(float(ons), 3))
    f_on = int(math.floor(t_on * 24)) - 1                          # nothing opens before the sound (one frame lead)
    return {f0 + i - 1: (float(v) if f0 + i - 1 >= f_on else 0.0) for i, v in enumerate(lvl)}


LAUGH_FIT = {}


def laugh_states(lv, f_lo, f_hi, quiet, during=None):
    """level -> wide / half / quiet, every shape held at least 2 frames."""
    out, prev, held = {}, None, 0
    for f in range(f_lo, f_hi + 1):
        v = lv.get(f)
        if v is None:
            st = quiet
        else:
            st = "wide" if v > 0.62 else "half" if v > 0.28 else (during or quiet)
        if prev is not None and st != prev and held < 2:
            st = prev
        held = held + 1 if st == prev else 1
        out[f] = st
        prev = st
    return out


CH = {"him63": HIM63, "him71a": HIM71A, "mum71b": MUM71B}
FCH = {}


def make_charts():
    ln = {x["id"]: x for x in TJ["lines"]}
    if E1:      # the take as the E1 mix cut it ("takes/x.mp3 0.00-0.95") and its fade out
        def _cut(l):
            tk, rg = l["take"].split()
            return tk, float(rg.split("-")[1]), l.get("fade_out_s", 0.0)
        tk, d, fo = _cut(ln["05-him-laugh"])
        his = laugh_levels(tk, ln["05-him-laugh"]["voice_on"], d, fo)
        tk, d, fo = _cut(ln["06-her-laugh"])
        her = laugh_levels(tk, ln["06-her-laugh"]["voice_on"], d, fo)
    else:
        his = laugh_levels("takes/hislaugh2-1.mp3", ln["05-him-laugh"]["voice_on"], 2.0)
        her = laugh_levels("takes/herlaugh3-4.mp3", ln["06-her-laugh"]["voice_on"], 2.45)
    lo, hi = f24(CUTS[3]) - 6, f24(T1) + 2
    FCH["him71b"] = laugh_states(his, lo, hi, "grin", during="half")
    FCH["him72a"] = laugh_states(his, lo, hi, "smile", during="half")
    FCH["him72b"] = FCH["him72a"]
    FCH["mum72a"] = laugh_states(her, lo, hi, "smile", during="half")
    FCH["mum72b"] = FCH["mum72a"]
    FCH["two73a"] = laugh_states(her, lo, hi, "smile", during="half")
    FCH["himP4"] = laugh_states(his, lo, hi, "smile", during="half")
    FCH["mumP4"] = laugh_states(her, lo, hi, "smile", during="half")
    FCH["himP5"] = laugh_states(his, lo, hi, "smile", during="half")
    FCH["mumP5"] = laugh_states(her, lo, hi, "smile", during="half")
    FCH["twoP6"] = laugh_states(her, lo, hi, "smile", during="half")
    for k, pts in CH.items():
        FCH[k] = {f: bp(pts, f / 24) for f in range(f24(T0) - 2, f24(T1) + 2)}
    (HERE / "work").mkdir(exist_ok=True)
    (HERE / "work" / f"charts-{TAG}.json").write_text(json.dumps(
        dict(fit=LAUGH_FIT, charts={k: {str(f): s for f, s in sorted(v.items())} for k, v in FCH.items()}), indent=0))


BLINK = {SW_BLINK - 2: ("him64a", "half"), SW_BLINK - 1: ("him64a", "closed"),
         SW_BLINK: ("him64b", "closed"), SW_BLINK + 1: ("him64b", "half")}
# the turn b > c: a plain hard cut at 8.4 (Sourabh 2026-11-17: a plain cut, no in-betweens; its blink removed)


def paint_faces(name, t, arr):
    if NO_FACES or name not in ON_PLATE:
        return arr
    arr = arr.copy()
    f = f24(t)
    for face in ON_PLATE[name]:
        if face.startswith("him64"):
            if f in BLINK and BLINK[f][0] == face:
                st = BLINK[f][1]
            else:
                continue
        else:
            st = FCH.get(face, {}).get(f, PLATE_STATE[face])
        if st == PLATE_STATE[face]:
            continue
        pa = patch(face, st)
        if pa is None:
            continue
        _, x, y, _s = FBOX[face]
        lay(arr, pa, (x, y))
    if V4 and name in V4_LIDS:                       # v4 item e: lids over the mouth state (eye band only)
        for face, ev in V4_LIDS[name].items():
            if f in ev:
                pa = patch(face, ev[f])
                if pa is not None:
                    _, x, y, _s = FBOX[face]
                    lay(arr, pa, (x, y))
    return arr


# ================================================================ motion design layers (plate space, one clock)
_cache = {}


def _blend(arr, a, col):
    return arr + (np.asarray(col, np.float32) - arr) * a[..., None]


def _mask(key, polys=(), rects=(), blur=8):
    k = ("m67", key)
    if k not in _cache:
        _cache[k] = L3._soft_mask((PW, PH), polys=polys, rects=rects, blur=blur)
    return _cache[k]


def person_mask(name, clean):
    """where the plate differs from its clean (no people) plate: the people, kept out of shimmer and rings."""
    k = ("pm", name)
    if k not in _cache:
        a = base_plate(name)
        c = np.asarray(Image.open(clean).convert("RGB"), np.float32)[:PH, :PW]
        c = np.pad(c, ((0, PH - c.shape[0]), (0, PW - c.shape[1]), (0, 0)), mode="edge")
        d = (np.abs(a - c).max(-1) > 14).astype(np.uint8) * 255
        m = Image.fromarray(d).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
        _cache[k] = np.asarray(m, np.float32) / 255
    return _cache[k]


def drop_times(seed, t_from, t_to, mean):
    rng = np.random.default_rng(seed)
    ts, t = [], t_from + rng.uniform(0, mean)
    while t < t_to:
        ts.append(t)
        t += rng.uniform(0.55, 1.6) * mean
    return ts


# drips: (x px, top px, land px, px per metre, seed, mean interval s, ring rx px at the landing or 0, extra times)
DRIPS = {
    "S6-01": [(196, 612, 905, 260, 11, 1.5, 0, ()), (292, 598, 880, 260, 12, 1.9, 0, ()),
              (470, 196, 470, 260, 13, 1.6, 0, ()), (612, 128, 420, 260, 14, 2.2, 0, ()),
              (88, 300, 640, 260, 15, 1.8, 0, ())],
    "S6-02": [(170, 6, 300, 420, 21, 1.1, 16, ()), (520, 4, 290, 420, 22, 1.4, 14, ()), (735, 6, 305, 420, 23, 1.7, 0, ())],
    "S7-03x": [(232, 418, 760, 300, 31, 1.7, 0, ()), (520, 492, 772, 300, 32, 2.4, 0, ()),
               (640, 470, 760, 300, 33, 2.0, 0, (CLK["eave_drip_x"],))],
}
# rings on the wet road: (x px, y px, rx px, seed, mean interval s)
RINGS = {"S6-01": [(612, 1340, 34, 41, 2.3), (180, 1460, 30, 42, 2.8), (790, 1560, 34, 43, 2.5)],
         "S7-03x": [(520, 1280, 30, 51, 2.4), (226, 1187, 26, 52, 3.2), (760, 1450, 34, 53, 2.6)]}
KNEEL = (332, 1146)             # the spot where he knelt in S1-07t (S6-01 plate px)
ROAD = {"S6-01": [[(0, 62), (100, 6), (100, 100), (0, 100)]],
        "S6-02": [[(8, 14), (82, 14), (82, 20), (8, 20)]],
        "S7-03x": [[(0, 57), (100, 50), (100, 100), (0, 100)]]}
LAMPS = {"S6-01": (213, 362, 60), "S6-01a": (213, 362, 60), "S6-01b": (213, 362, 60), "S6-02": (612, 30, 55),
         "S6-03": (130, 400, 30), "S7-03x": (155, 452, 50)}
CLEAN = {"S6-01a": WORK67 / "S6-01-plate-s1.png", "S6-01b": WORK67 / "S6-01-plate-s1.png",
         "S7-03x": WORK67 / "X-plate-s1.png"}
STEAM = {"S7-01a": dict(src=(55.6, 44.6), n=9, rise=8.0, life=2.8, spread=1.4, r0=1.0, r1=3.4, alpha=0.16, seed=71),
         "S7-01b": dict(src=(55.6, 44.6), n=9, rise=8.0, life=2.8, spread=1.4, r0=1.0, r1=3.4, alpha=0.16, seed=71),
         "S7-03a": dict(src=(76.2, 44.0), n=8, rise=7.0, life=2.8, spread=1.2, r0=0.9, r1=3.0, alpha=0.15, seed=73),
         "S7-02a": dict(src=(93.0, 88.0), n=9, rise=14.0, life=3.0, spread=2.4, r0=2.0, r1=6.0, alpha=0.14, seed=72),
         "S7-02b": dict(src=(93.0, 88.0), n=9, rise=14.0, life=3.0, spread=2.4, r0=2.0, r1=6.0, alpha=0.14, seed=72)}
FLAME_BOX = {"S7-01a": (430, 770, 640, 880), "S7-01b": (430, 770, 640, 880), "S7-03a": (640, 760, 800, 860)}
BIRDS = [(104, 3.0, -0.3, -9.0, 1.1, 3.2, 74, 9.0), (110, 6.0, 0.0, -10.5, 1.0, 3.6, 70, 10.5)]   # S6-01
if V3:
    CLEAN.pop("S7-03x", None)        # S7-03x-v2 is a redraw (17% off the clean plate): no person mask from it


def drips(arr, t, key):
    h, w = arr.shape[:2]
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    rip = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(rip)
    for x, y0, y1, ppm, seed, mean, ring, extra in DRIPS.get(key, []):
        g = 9.8 * ppm
        tf = math.sqrt(2 * (y1 - y0) / g)
        for ts in list(drop_times(seed, T0 - 3, T1 + 1, mean)) + [e - tf for e in extra]:
            u = t - ts
            if -0.45 <= u < 0:
                r = 0.9 + 1.7 * (u + 0.45) / 0.45
                d.ellipse([x - r, y0 - r * 0.6, x + r, y0 + r * 1.5], fill=int(150 + 90 * (u + 0.45) / 0.45))
            elif 0 <= u < tf:
                y = y0 + 0.5 * g * u * u
                ln = max(7.0, min(34.0, g * u / 24 * 0.7))
                d.line([(x, y - ln), (x, y)], fill=235, width=3)
                d.ellipse([x - 2.3, y - 2.3, x + 2.3, y + 2.3], fill=250)
            elif tf <= u < tf + 0.13 and not ring:
                k = 1 - (u - tf) / 0.13
                r = 3 + 4 * (1 - k)
                d.ellipse([x - r, y1 - 2, x + r, y1 + 2], fill=int(220 * k))
            if ring and tf <= u < tf + 1.0:
                k = (u - tf)
                r = 3 + ring * k ** 0.6
                dr.ellipse([x - r, y1 - 0.3 * r, x + r, y1 + 0.3 * r], outline=int(220 * (1 - k) ** 1.3), width=2)
    for x, y, rx, seed, mean in RINGS.get(key, []):
        for ts in drop_times(seed, T0 - 2, T1 + 1, mean):
            k = (t - ts) / 1.2
            if 0 <= k < 1:
                r = 2 + rx * k ** 0.6
                dr.ellipse([x - r, y - 0.26 * r, x + r, y + 0.26 * r], outline=int(200 * (1 - k) ** 1.3), width=2)
    if key == "S6-01":           # his step crosses the spot where he knelt: one ring through the reflection
        k = (t - CLK["puddle_step"]) / 1.6
        if 0 <= k < 1:
            for j, lag in enumerate((0.0, 0.18)):
                kk = k - lag
                if kk > 0:
                    r = 4 + 70 * kk ** 0.55
                    dr.ellipse([KNEEL[0] - r, KNEEL[1] - 0.27 * r, KNEEL[0] + r, KNEEL[1] + 0.27 * r],
                               outline=int((230 - 70 * j) * (1 - kk) ** 1.2), width=3)
    a = np.asarray(img.filter(ImageFilter.GaussianBlur(0.6)), np.float32) / 255
    b = np.asarray(rip.filter(ImageFilter.GaussianBlur(0.8)), np.float32) / 255
    return a, b


def lamp(arr, t, key):
    if key not in LAMPS:
        return arr
    k = ("lamp", key)
    if k not in _cache:
        lx, ly, sg = LAMPS[key]
        ys, xs = np.mgrid[0:PH, 0:PW].astype(np.float32)
        _cache[k] = np.exp(-((xs - lx) ** 2 + (ys - ly) ** 2) / (2 * sg * sg))
    br = 0.035 * math.sin(2 * math.pi * t / 2.9) + 0.015 * math.sin(2 * math.pi * t / 0.83 + 0.6)
    return arr * (1 + br * _cache[k])[..., None]


def shimmer(arr, t, key, excl=None):
    """the bright reflections on the wet ground breathe and ripple slowly (Scene 1's own reflections)."""
    if key not in ROAD:
        return arr
    k = ("wet", key)
    if k not in _cache:
        m = _mask("road" + key, polys=ROAD[key], blur=10) * np.clip((L3.lum(arr) - 70) / 70, 0, 1)
        _cache[k] = m
    m = _cache[k] if excl is None else _cache[k] * (1 - excl)
    size = (PW, PH)
    f = L3.drift_field(91, t, size, scale=1.1, vel=(0.0, 1.8), blur=1.3)     # streaks ripple along the reflections
    g = L3.drift_field(92, t, size, scale=2.6, vel=(0.6, -0.5), blur=1.6)
    return arr * (1 + (0.16 * f + 0.08 * g) * m)[..., None]


def flame(arr, t, key):
    if key not in FLAME_BOX:
        return arr
    x0, y0, x1, y1 = FLAME_BOX[key]
    k = ("flame", key)
    if k not in _cache:
        sub = arr[y0:y1, x0:x1]
        m = np.clip((sub[..., 2] - sub[..., 0] - 40) / 50, 0, 1) * np.clip((sub[..., 2] - 110) / 60, 0, 1)
        _cache[k] = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)),
                               np.float32) / 255
    m = _cache[k]
    n = 0.5 * math.sin(2 * math.pi * 7.3 * t) + 0.3 * math.sin(2 * math.pi * 11.1 * t + 1.3) + 0.2 * math.sin(
        2 * math.pi * 3.7 * t + 0.4)
    cols = np.linspace(0, 1, x1 - x0, dtype=np.float32)
    nc = n + 0.5 * np.sin(2 * math.pi * (5.3 * t + 6 * cols))
    out = arr.copy()
    out[y0:y1, x0:x1] = _blend(out[y0:y1, x0:x1], (0.24 * (0.5 + 0.5 * nc))[None, :] * m, (170, 215, 255))
    return out


def window_glow(arr, t):
    """X: the warm lit window breathes very slightly (a lamp inside), the people inside untouched by it."""
    k = ("win",)
    if k not in _cache:
        m = _mask("winx", rects=[(41.8, 29.5, 64.0, 46.0)], blur=6) * np.clip((L3.lum(arr) - 110) / 60, 0, 1)
        m *= 1 - _mask("ppl", rects=[(47.5, 38.5, 63.0, 46.5)], blur=6) * 0.85
        _cache[k] = m
    br = 0.03 * math.sin(2 * math.pi * t / 3.4 + 0.3) + 0.012 * math.sin(2 * math.pi * t / 1.1)
    return arr * (1 + br * _cache[k])[..., None]


def birds(arr, t):
    """two birds glide in from the right over the lane and settle into the flowering tree (fade into the leaves)."""
    h, w = arr.shape[:2]
    img = Image.new("L", (w * 2, h * 2), 0)
    d = ImageDraw.Draw(img)
    any_ = False
    for x0, y0, t0, v, sz, fz, xland, yland in BIRDS:
        u = t - t0
        if u < 0:
            continue
        x = x0 + v * u
        if x < xland:
            continue
        p = (x0 - x) / (x0 - xland)                      # 0..1 along the path
        y = y0 + (yland - y0) * p ** 1.6
        fade = 1.0 if p < 0.8 else max(0.0, 1 - (p - 0.8) / 0.2)
        if fade <= 0:
            continue
        any_ = True
        X, Y, S = x * w / 50, y * h / 50, sz * w / 50 * (1 - 0.25 * p)
        fl = math.sin(2 * math.pi * fz * t + x0) * (1 - 0.7 * p)        # flapping slows as it glides in
        tip = -0.45 * S * fl
        wd = max(2, int(S / 4))
        col = int(255 * fade)
        d.line([(X - S, Y + tip), (X - 0.35 * S, Y - 0.12 * S + 0.3 * tip), (X, Y)], fill=col, width=wd)
        d.line([(X, Y), (X + 0.35 * S, Y - 0.12 * S + 0.3 * tip), (X + S, Y + tip)], fill=col, width=wd)
    if not any_:
        return arr
    a = np.asarray(img.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.5)), np.float32) / 255
    return arr * (1 - 0.85 * a[..., None]) + 0.85 * a[..., None] * np.array([14, 16, 26], np.float32)


def layers(name, t, arr):
    """the full motion design pass (layers_s67.py, Sourabh 2026-11-17: as rich as Scene 5 v2); faces protected."""
    if NO_LAYERS:
        return arr
    if name == "S6-01-empty":
        name = "S6-01a"                       # the empty lane during the walk's dip: the same layers
    ex = person_mask(name, CLEAN[name]) if name in CLEAN else None     # the walk hook gives his matte per drawing
    return L67.apply(name, t, arr, T0, T1, puddle_step=CLK["puddle_step"], excl=ex)


# ================================================================ rendering
def plate_at(s, t):
    """[(plate, weight)] for this shot at t. Inner changes: "hard" (on a 24 fps frame, inside a blink or on a burst),
    "cross" (a short dissolve), "dip" (the first drawing fades to its empty plate, then the second fades in: the two
    drawings of a person are never on screen together)."""
    cur = [(s["name"], 1.0)] if s["name"] in ON_PLATE or s["name"] in V3FILES or (FRAMES / f"{s['name']}.png").exists() else None
    ch = INNER.get(s["n"], [])
    if not ch:
        return cur
    f = f24(t)
    out = [(ch[0][1], 1.0)]
    for tt, frm, to, kind, ln in ch:
        if kind == "hard":
            if f >= round(tt * 24):
                out = [(to, 1.0)]
            continue
        if t < tt:
            continue
        u = (t - tt) / ln
        if u >= 1:
            out = [(to, 1.0)]
        elif kind == "cross":
            k = ease_io(u)
            out = [(frm, 1 - k), (to, k)]
        else:                               # dip through the empty plate
            emp = "EMPTY:" + frm
            if u < 0.5:
                k = ease_io(u / 0.5)
                out = [(frm, 1 - k), (emp, k)]
            else:
                k = ease_io((u - 0.5) / 0.5)
                out = [(emp, 1 - k), (to, k)]
    return out


def render_plate(name, t, box):
    arr = base_plate(name)
    arr = paint_faces(name, t, arr)
    nm = IB_PARENT.get(name[3:].split("-")[0], name) if name.startswith("IB:") else name
    arr = layers(DIP_AS.get(nm, "S6-01a" if nm.startswith("EMPTY:") else nm), t, arr)
    im = Image.fromarray(np.clip(arr + 0.5, 0, 255).astype(np.uint8))
    ox, oy, bw, bh = _inner(PW, PH)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)), np.float32)


def render_shot(s, t):
    sc, cx, cy = s["cam"](t)
    box = at_box(cx, cy, sc)
    out = 0
    for name, k in plate_at(s, t):
        if k > 1e-4:
            out = out + render_plate(name, t, box) * k
    return out


_S5 = []


def s5_frame(t):
    """Scene 5 v2's own out-handle frame (its file ends at its t 12.35 = our 0.35)."""
    if not _S5:
        argv = sys.argv[:]
        sys.argv = [sys.argv[0], "--fps", str(RFPS)]
        sys.path.insert(0, str(PROJ / "anim" / "S5"))
        if E1:
            import build_s5_v5 as S5      # v3 FINAL: Scene 5 v5 (approved in the S1-S5 join)
        else:
            import build_s5_v2 as S5
        sys.argv = argv
        S5.make_charts()
        _S5.append(S5)
    return _S5[0].frame(t + 12.0).astype(np.float32)


def frame(t):
    out = np.zeros((H, W, 3), np.float32)
    tot = 0.0
    if t < DX / 2:
        k = 1 - ease_io((t + DX / 2) / DX)
        if k > 1e-4:
            out += s5_frame(t) * k
            tot += k
    for i, s in enumerate(SHOTS):
        last = i == len(SHOTS) - 1
        if not (s["start"] <= t < s["end"] or (last and t >= s["start"])):
            continue
        if i == 0:
            k = ease_io((t + DX / 2) / DX)
        else:
            k = ease_io((t - s["start"]) / SOFT_IN[s["n"]])
        if not last and t > s["end"] - s["soft_out"]:
            k = min(k, 1 - ease_io((t - (s["end"] - s["soft_out"])) / s["soft_out"]))
        if k <= 1e-4:
            continue
        out += render_shot(s, t) * k
        tot += k
    out = out / max(tot, 1e-6)
    if V3 and not V4:                       # a 6-frame fade ending on the last frame (last frame at 1/6, no black)
        n = nframes()
        i = int(round((t - T0) * RFPS))
        if i > n - 1 - FADE_N:
            out = out * ((n - i) / (FADE_N + 1))
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def nframes():
    return int(math.floor((TEND - T0) * RFPS + 1e-6))


def encode(out, audio=None):
    ra, rb = float(arg("--from", T0)), float(arg("--to", TEND))
    vf = ["-vf", f"scale={W // 2}:{H // 2}"] if "--half" in sys.argv else []
    a_in = ["-ss", f"{ra - T0:.4f}", "-t", f"{rb - ra:.4f}", "-i", str(audio)] if audio else ["-f", "lavfi", "-t", f"{(TEND - T0):.3f}", "-i",
                                             "anullsrc=r=48000:cl=stereo"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RFPS),
           "-i", "-", *a_in, "-map", "0:v", "-map", "1:a", *vf, "-c:v", "libx264", "-preset", "slow", "-crf", "16",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    i0 = int(math.ceil((ra - T0) * RFPS - 1e-6))
    n = int(math.floor((rb - T0) * RFPS + 1e-6))
    for i in range(i0, n):
        enc.stdin.write(frame(T0 + i / RFPS).tobytes())
        if i % 48 == 0:
            print("frame", i, "/", n, flush=True)
    enc.stdin.close()
    enc.wait()
    print("frames", n, "->", out)


# ================================================================ v4 (build67b, Sourabh's round on v3, NOTES item 27 a-e)
# The audio v6 (audio/S6-S7/S6S7-v6-E1short.wav, timing-v6.json) is E1 one bar (D = 2.41 s) shorter inside 0-4 s.
# The picture is v3 on a warped clock t' (everything inside, charts, gif2, layers, stays on v3's own clock):
#   S5 > S6 dissolve      Scene 5 v5 at t' (as v3)
#   S6-01 walk            v3's S6-01 at t' + W (W = 1.10: mid-lane under the dissolve), the walk held on walk-19 (the
#                         gate only a LITTLE open; walk-20 and the fully open S6-01b dropped), 6-frame soft cut at 0.90
#   S6-02 feet            v3's S6-02 at t' + D, 0.90 to 1.59 (0.69 s, was 1.5 s), its push re-timed to the new length
#   S6-03 to the end      v3 at t' + D exactly (the hall line 1.99, the final chord 14.41, the end 16.99)
#   d. S6-04b             the warm open smile (faces/smile4/, features only, head locked) + its new blink lids
#   e. one slow blink     Mummy on P5 as her laugh settles (v3 13.75, t' 11.34)
TEND = T1
# v5 (walkcut, Sourabh 23:38 on v4: "the walk got faster; everything was fine before"; the gate still opened):
#   S6-01 = v3's S6-01 exactly (W = 0: the same start, the same speed, the same drawings) to walk-13, the first drawing
#   with his right hand on the gate while it is SHUT (1.333); walk-13 held; the 6-frame soft cut to S6-02 centred 1.50
#   (the music splice); S6-02 0.69 s as v4 (to 2.19); from S6-03 on: v4 exactly, 0.60 s later (= v3 - 1.81). Audio v7.
V5_LAST = "walk-13.png"
if V4:
    V4D, V4W, V4CUT = (1.81, 0.0, 1.50) if V5 else (2.41, 1.10, 0.90)
    TEND = round(T1 - V4D, 2)                        # v4 16.99, v5 17.59
    AUDIO = PROJ / ("audio/S6-S7/S6S7-v7-E1walk.wav" if V5 else "audio/S6-S7/S6S7-v6-E1short.wav")
    TAG = arg("--tag", "v5" if V5 else "v4")
    SM4 = HERE / "faces" / "smile4"
    V3FILES["S6-04b"] = SM4 / "S6-04b-v4.png"
    _patch_orig = patch

    def patch(face, st):                             # v4 lids first (smile4/states), else the v3 states
        p = SM4 / "states" / f"{face}-{st}.png"
        if p.exists():
            if p not in _patch:
                a = np.asarray(Image.open(p).convert("RGBA"), np.float32)
                _patch[p] = (a[..., :3], a[..., 3:] / 255)
            return _patch[p]
        return _patch_orig(face, st)

    _bf = f24(13.75)                                 # her slow blink: half 2, closed 3, half 2 frames (24 fps grid)
    V4_LIDS = {"P5": {"mumP5": {_bf: "lidhalf", _bf + 1: "lidhalf", _bf + 2: "lidclosed", _bf + 3: "lidclosed",
                                _bf + 4: "lidclosed", _bf + 5: "lidhalf", _bf + 6: "lidhalf"}}}
    if V5:
        # QA-v4 #1 + Sourabh (the b > c jump "very off", c much bigger): c = a NEW turn plate drawn from b's own framing
        # (faces/smile5: the same hallway, camera and scale, his head in b's place at b's size; the turn pose; the warm
        # smile), and the change sits inside one blink: b half, b closed | c closed, c half (the a > b swap's grammar)
        SM5 = HERE / "faces" / "smile5"
        V3FILES["S6-04c"] = SM5 / "S6-04c-v5.png"
        FBOX["him64c"] = ["S6-04c", 270, 370, 260]
        _patch_v4 = patch

        def patch(face, st):
            if face == "him64c":
                p = SM5 / "states" / f"him64c5-{st}.png"
                if p not in _patch:
                    a = np.asarray(Image.open(p).convert("RGBA"), np.float32)
                    _patch[p] = (a[..., :3], a[..., 3:] / 255)
                return _patch[p]
            return _patch_v4(face, st)

        BLINK.update({TURN_F - 2: ("him64b", "half"), TURN_F - 1: ("him64b", "closed"),
                      TURN_F: ("him64c", "closed"), TURN_F + 1: ("him64c", "half")})
        # QA-v4 #2: the lean P4 > P5 is a HARD cut on her laugh peak (her last pulse, 13.458 = 24 fps frame 323), no
        # dissolve (no two Mummies); P4's push ends on it, P5 as before
        LEAN_T, LS = 323 / 24, 0.0
        SHOTS[5]["end"], SHOTS[5]["soft_out"] = LEAN_T, 1e-6
        SHOTS[6]["start"] = LEAN_T - 1e-4
        SOFT_IN[7] = 1e-6
        # QA-v4 #6: her P4 laugh reads as pulses: open (the plate's wide laugh) on her bursts, HALF only in the two
        # troughs between them (24 fps frames 309-310, 313-314: -35 to -42 dB) and in the quiet tail before the cut
        # (317-322), open again on the last burst at the cut (323)
        _mc_v4 = make_charts

        def make_charts():
            _mc_v4()
            f_on = f24(LEAN_T) - 17                  # 306: her laugh's first burst (voice on 12.75)
            for f in range(f_on, f24(LEAN_T) + 1):
                FCH["mumP4"][f] = "half" if f in (309, 310, 313, 314) or 317 <= f <= 322 else "wide"
            (HERE / "work" / f"charts-{TAG}.json").write_text(json.dumps(
                dict(fit=LAUGH_FIT, charts={k: {str(f): s for f, s in sorted(v.items())} for k, v in FCH.items()}),
                indent=0))
    if V6:
        # v6 (build6, final QA anim/JOIN/QA-FULL-FINAL.md): #4 the S6-02 feet > S6-03 hall soft cut was 8/30 s (the big
        # legs over the small figure for 3 frames): now a 4-frame soft cut (4/24 s) on the same centre, the cameras
        # unchanged; #6 the hall call: his mouth closes 2 frames earlier after "Mummy!" (voice ends v3 4.953):
        # ee 116-117, slight 118, closed from 119 (was ee 116-118, slight 119-120, closed 121; 24 fps frames, v3 clock)
        S4F = 4 / 24
        SHOTS[1]["end"], SHOTS[1]["soft_out"] = CUTS[1] + S4F / 2, S4F
        SHOTS[2]["start"] = CUTS[1] - S4F / 2
        SOFT_IN[3] = S4F
        HIM63[HIM63.index((4.93, "slight"))] = (4.89, "slight")
        HIM63[HIM63.index((5.02, "closed"))] = (4.95, "closed")
    s2_start = V4CUT + V4D - SOFT6 / 2

    def cam602v4(t):
        u = (t - s2_start) / (CUTS[1] + SOFT / 2 - s2_start)
        return zoom(1.00, 1.04, u), 48, lerp(50, 58, u)

    SHOTS[1]["start"], SHOTS[1]["cam"] = s2_start, cam602v4
    SOFT_IN[2] = SOFT6

    def frame_v4(tp):
        out = np.zeros((H, W, 3), np.float32)
        tot = 0.0
        if tp < DX / 2:                              # Scene 5 v5 under the dissolve, on its own clock
            k = 1 - ease_io((tp + DX / 2) / DX)
            if k > 1e-4:
                out += s5_frame(tp) * k
                tot += k
        if tp < V4CUT + SOFT6 / 2:                   # S6-01 at t' + W
            k = ease_io((tp + DX / 2) / DX)
            if tp > V4CUT - SOFT6 / 2:
                k = min(k, 1 - ease_io((tp - (V4CUT - SOFT6 / 2)) / SOFT6))
            if k > 1e-4:
                out += render_shot(SHOTS[0], tp + V4W) * k
                tot += k
        t = tp + V4D                                 # S6-02 on: v3 exactly, D later
        for i, s in enumerate(SHOTS[1:], 1):
            last = i == len(SHOTS) - 1
            if not (s["start"] <= t < s["end"] or (last and t >= s["start"])):
                continue
            k = ease_io((t - s["start"]) / SOFT_IN[s["n"]])
            if not last and t > s["end"] - s["soft_out"]:
                k = min(k, 1 - ease_io((t - (s["end"] - s["soft_out"])) / s["soft_out"]))
            if k > 1e-4:
                out += render_shot(s, t) * k
                tot += k
        out = out / max(tot, 1e-6)
        n = nframes()
        i = int(round((tp - T0) * RFPS))
        if i > n - 1 - FADE_N:                       # the 6-frame fade ending on the last frame (6/7 .. 1/7)
            out = out * ((n - i) / (FADE_N + 1))
        return np.clip(out + 0.5, 0, 255).astype(np.uint8)

    frame = frame_v4


def walk_v4(T):
    """v4 b/c: the walk ends on walk-19 (the gate a little open): walk-20 dropped, walk-19 held, no swap to S6-01b."""
    tr = T["walk"]
    k = next(j for j, d in enumerate(tr.dr) if d["plate"] == (V5_LAST if V5 else "walk-19.png"))
    tr.f, tr.paths = tr.f[:k + 1] + [10 ** 6], tr.paths[:k + 1] + [tr.paths[k]]
    tr.chart = dict(tr.chart, window=[tr.f[0] / 24, 99.0])
    INNER[1] = [(99.0, "S6-01a", "S6-01b", "hard", 0.0)]


def write_json():
    j = dict(scene=f"Thoda Waqt S6+S7 {TAG}", fps=RFPS, clock=CLK["clock"], file=[T0, T1], plan=CLK,
             shots=[dict(n=s["n"], plate=s["name"], visible=[round(s["start"], 3), round(s["end"], 3)],
                         cam_start=[round(v, 3) for v in at_box(*[s["cam"](s["start"])[i] for i in (1, 2, 0)])],
                         cam_end=[round(v, 3) for v in at_box(*[s["cam"](min(s["end"], T1))[i] for i in (1, 2, 0)])])
                    for s in SHOTS],
             inner_swaps={str(k): [list(v) for v in vs] for k, vs in INNER.items()},
             blink_24fps_frames={str(k): v for k, v in BLINK.items()},
             laugh_fit=LAUGH_FIT,
             not_animated_yet=["S6-01 walk a>b: dip through the empty lane (6 frames)", "S6-02 feet: one held drawing",
                               "S6-04 turn b>c: hard cut inside a blink", "S7-01 reach a>b: hard cut on the action at the reach sound",
                               "S7-02b>S7-03a lean onto his shoulder: the soft cut"])
    (HERE / f"timing-{TAG}.json").write_text(json.dumps(j, indent=1))


def main():
    (HERE / "work").mkdir(exist_ok=True)
    if ("--moves" in sys.argv or (HERE / "moves" / "READY.json").exists()) and "--no-moves" not in sys.argv:
        sys.path.insert(0, str(HERE / "moves"))
        import hook
        only = arg("--moves", None)
        only = only.split(",") if only else None
        if V3 and only and "kitchen" in only:     # v3 FINAL: the kitchen = the approved gif2 (its own hook, READY.md)
            only = [m for m in only if m != "kitchen"]
            KDIR = HERE / "kitchen" / arg("--kitchen", "shoulder2" if V6 else "gif2")   # v6: --kitchen shoulder2 (approved drop-in, RESULT.md)
            sys.path.insert(0, str(KDIR))
            import importlib.util
            sp = importlib.util.spec_from_file_location("kgif2_hook", KDIR / "hook.py")
            kgif2 = importlib.util.module_from_spec(sp)
            sp.loader.exec_module(kgif2)
            T = dict(kgif2.install(sys.modules[__name__], only=["kitchen"]))
        else:
            T = {}
        if only:
            T.update(hook.install(sys.modules[__name__], only=only))
        if V4 and "walk" in T:
            walk_v4(T)
        print("moves:", {m: [round(v, 3) for v in tr.window()] for m, tr in T.items()}, flush=True)
    make_charts()
    write_json()
    if "--still" in sys.argv:
        i = sys.argv.index("--still")
        for v in sys.argv[i + 1:]:
            if v.startswith("--"):
                break
            Image.fromarray(frame(float(v))).save(HERE / "work" / f"still_{float(v):.2f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(int(math.ceil((t0 - T0) * RFPS)), int((t1 - T0) * RFPS)):
            Image.fromarray(frame(T0 + n / RFPS)).save(d / f"f{n:04d}_{T0 + n / RFPS:.3f}.png")
        return
    if TAG == "prep":
        out = HERE / "work" / ("S6S7-prep.mp4" if RFPS == 24 else f"S6S7-prep-{RFPS}fps.mp4")
    else:
        out = HERE / (f"S6S7-{TAG}.mp4" if RFPS == 24 else f"S6S7-{TAG}-{RFPS}fps.mp4")
    encode(Path(arg("--out", out)), AUDIO)


if __name__ == "__main__":
    main()
