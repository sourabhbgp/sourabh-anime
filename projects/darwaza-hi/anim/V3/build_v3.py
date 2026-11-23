"""Darwaza v3, video step 1: the whole reel as a slideshow on the approved v3b audio (ANIM-BRIEF-V3-STEP1.md).

Every cut of board/konte.json (v3) on audio/V3/timing-v3b.json. Frames are read from board/frames/ at render time
(whatever version is in the slot), so a redrawn frame is picked up by simply running this again.
Method (same as anim/H, anim/S1, anim/S2): float crop boxes resized with LANCZOS (sub-pixel push, no stepping),
cosine-eased dissolves and pose fades, every non-held shot a slow continuous eased push or pull, locked holds
stay locked. Joins:
  hard            switch on the frame of the cut (konte: the Hook's cuts on action, the bells, the knock, the
                  floor, the rings, 'beta', black)
  soft n          n-frame dissolve centred on the cut (same moment, new angle)
  dissolve d      starts on the cut, the new shot fully in d s later (time jumps; 1.6 s into Scene 1, 1.3 s into
                  Scene 2, per timing-v3b; konte's 0.8 / 0.6 / 1.0 s elsewhere)
E3-03 is the one zoom out over its three nested drawings (E3-03a inside b inside c, registered by SIFT features,
see register_e3.py): one camera in E3-03c's pixels, log-space eased (slow, then a little faster, slowest at the
end), the inner layers drawn over the outer ones with feathered edges and faded out as they shrink (a from 84% to
66% of the frame width, b from 90% to 72%), her face sliding smoothly from its spot in E3-03a to its spot in E3-03c.

Step 1 has no lip flap, no in-betweens and no motion design (the S1-07 wave slow-down, SLOW 2/3/4, the sweater
parallax and the shiver come in the motion step).

Run: ../H/py build_v3.py [--strip T0 T1] [--frames t1,t2,...] [--jobs 5]
Writes darwaza-v3-step1.mp4 (1080x1920, 30 fps, the v3b mix as AAC 320k), shots-v3.json.
"""
import json, math, os, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FR_DIR = PROJ / "board/frames"
TJ = json.load(open(PROJ / "audio/V3/timing-v3b.json"))
AUDIO = PROJ / "audio/V3/darwaza-v3b-mix.wav"
OUT = HERE / "darwaza-v3-step1.mp4"
W, H, FPS = 1080, 1920, 30
FR = 1 / FPS
LEN = TJ["length"]                                   # 125.31
N_FRAMES = math.ceil(LEN * FPS)                      # 3760: the audio fits whole
B = TJ["beats"]
CUTS = TJ["cuts"]
KONTE = {c["id"]: c for c in json.load(open(PROJ / "board/konte.json"))["cuts"]}
FULL = [0.0, 0.0, 100.0, 100.0]
BLACK_AT = B["black"]                                # 123.81, hard to black on bell 8


def at(cid):
    return CUTS[cid].get("audio_start", CUTS[cid]["konte"][0])


def kb(cid, i=0):
    p = KONTE[cid]["panels"][i]
    return p.get("box") or FULL, p.get("end") or FULL


def toward(s, cx, cy):
    w = 100.0 / s
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def ends(t, n):        # a pose fade of n frames that is complete at t
    return t - n * FR


# Small registration offsets (source px) of plates drawn on a locked camera, measured with SIFT against the first
# plate of their run, so dissolves on the same plate do not shift.
OFFSET = {"S3-07g": (1.13, -0.79), "S3-07j": (0.62, -1.34), "E1-01a": (0.53, -1.29), "E2-02": (0.37, 1.95),
          "S0-hall-gone-low": (1.35, 2.95), "E2-01a": (-0.08, -0.59), "E2-01b": (-0.15, -0.56)}

S108_END = kb("S1-08")[1]
# Polish r1: shared camera paths (reel time -> centre x, y in % and zoom), so shots on one plate under a dissolve move
# together. door-table: S1-08 (her at the door) into S2-01 (her at the table), one continuous push in toward her.
PATHS = {"door-table": [(27.30, 50.0, 50.0, 1.00), (30.55, 57.0, 46.0, 1.10), (34.00, 52.0, 50.0, 1.22)],
         # polish r2: S3-A3 (door ajar to shut, the box slides in) into S3-B1 (the same plate, afternoon): one very
         # slow push on the box, shared so the same-plate dissolve never doubles
         "box": [(69.29, 50.0, 50.0, 1.000), (70.89, 49.6, 50.5, 1.012), (72.69, 48.0, 52.2, 1.045), (73.80, 47.4, 52.8, 1.060)]}


def path_box(name, t):
    from scipy.interpolate import PchipInterpolator
    k = PATHS[name]
    ts = [a[0] for a in k]
    tt = min(max(t, ts[0]), ts[-1])
    cx, cy = (float(PchipInterpolator(ts, [a[i] for a in k])(tt)) for i in (1, 2))
    z = float(np.exp(PchipInterpolator(ts, [np.log(a[3]) for a in k])(tt)))
    return toward(z, cx, cy)
E104_END = kb("E1-04")[1]

# Shots in order. t = the cut time on the reel clock; join = how this shot comes in.
SHOTS = [
    # ---------------- Hook ----------------
    dict(id="H-00", t=0.0, join=("hard",), plates=["H-00a", "H-00b"], cam=("box", *kb("H-00")),
         fades=[(0, 1, 0.35, 6)], note="Bell 1 at 0.00; her eyes lift, head to the door, b in by 0.55; 'Sourabh?' 0.58."),
    dict(id="H-01", t=at("H-01"), join=("hard",), plates=["H-01b"], cam=("box", *kb("H-01")), fades=[],
         note="Hard cut on action (she shoves up); chair scrape 1.20; 'Aayi beta,'."),
    dict(id="H-02", t=at("H-02"), join=("hard",), plates=["H-02a"], cam=("box", FULL, toward(1.04, 52, 40)),
         fades=[], note="Hard on her leaving the chair; feet 1.68, 1.93. Push 1.00 to 1.04."),
    dict(id="H-05", t=at("H-05"), join=("hard",), plates=["H-05a"], cam=("box", *kb("H-05")), fades=[],
         note="Hard on her stride; the box 2.38, 'aay...' cut off; near silence."),
    dict(id="H-06", t=B["knock"], join=("hard",), plates=["H-06a", "H-06b"], cam=("still", FULL),
         fades=[(0, 1, 2.86, 4)], note="Hard on the knock 2.72, no push no shake; a to b (the sink) 2.86 to 3.00, glasses 3.00."),
    dict(id="H-07", t=B["body"], join=("hard",), plates=["H-07"], cam=("box", FULL, toward(1.05, 50, 68)), fades=[],
         note="Hard on the body settling 3.15; hold to 6.45 (bell 2 4.35). Polish r1: a very slow push in 1.00 to 1.05 toward her and the strip of light (was locked)."),
    # ---------------- Scene 1 ----------------
    dict(id="S1-01", t=B["dissolve1"][0], join=("dissolve", B["dissolve1"][1] - B["dissolve1"][0]), plates=["S1-01"],
         cam=("box", *kb("S1-01")), fades=[],
         note="1.6 s time dissolve 6.45 to 8.05 from the floor; 'Haan... ekdum naap ka bana hai.' 7.65 to 10.43. Push 1.00 to 1.04."),
    dict(id="S1-02", t=at("S1-02"), join=("soft", 6), plates=["S1-02a", "S1-02b"], cam=("box", *kb("S1-02")),
         fades=[(0, 1, ends(B["lift"], 14), 14)],
         note="Soft 6 fr; 'Wahan ki thand...' pats 11.00, 12.28; fold 12.89; a to b in on the lift 13.44; his line 13.39 to 16.83. Push 1.00 to 1.06."),
    dict(id="S1-03", t=at("S1-03"), join=("soft", 6), plates=["S1-03a", "S1-03b"], cam=("box", *kb("S1-03")),
         fades=[(0, 1, B["hurt_hold"][1], 8)],
         note="Soft 6 fr on his turn; 'Yahin rehne do. Aake pehnunga.' 17.18 to 18.88; HOLD her face 18.88 to 19.88; the small smile 19.88 (8 fr); horn 20.35."),
    dict(id="S1-07", t=at("S1-07"), join=("soft", 6), plates=["S1-07a", "S1-07b", "S1-07c"], cam=("s107",),
         fades=[(0, 1, 21.90, 12), (1, 2, ends(B["car_door"], 12), 12)],
         note="Soft 6 fr on the horn's tail; from the lane on the crop [18,26,64,64], slow drift; 'Mudna nahi!' 21.26; a to b (hand back over his shoulder) 21.90; b to c (he has got in) in by the car door 25.15; THE ONE MOVE: pull back 25.45 to 27.25, 1.56 to 1.00, log eased."),
    dict(id="S1-08", t=at("S1-08"), join=("soft", 8), plates=["S1-08a", "S1-08b"], cam=("path", "door-table"),
         fades=[(0, 1, ends(B["door_shut"], 10), 10)],
         note="Soft 8 fr; the door shuts, b in on 27.95; her palm on the door HOLD to 30.55. Polish r1: one continuous push toward her (PATHS door-table, shared with S2-01 so the same-plate dissolve never doubles): 1.00 to 1.10 toward her at the door."),
    # ---------------- Scene 2 ----------------
    dict(id="S2-01", t=B["dissolve2"][0], join=("dissolve", B["dissolve2"][1] - B["dissolve2"][0]),
         plates=["S2-01a", "S2-01b"], cam=("path", "door-table"),
         fades=[(0, 1, ends(B["plate1"], 12), 12)],
         note="1.3 s time dissolve on the same plate 30.55 to 31.85; 'Mummy! Aaj pehli salary aayi hai!' 31.45 to 33.87; she draws his plate back, in on the clink 33.45. Polish r1: the door-table push continues 1.10 to 1.22, now toward her at the table."),
    dict(id="S2-02", t=B["bell3"], join=("hard",), plates=["S2-02"], cam=("still", FULL), fades=[],
         note="Hard on bell 3 33.99, locked, 0.5 s (konte)."),
    dict(id="S2-03", t=at("S2-03"), join=("hard",), plates=["S2-03a", "S2-03b"], cam=("box", *kb("S2-03")),
         fades=[(0, 1, 34.95, 10)],
         note="Hard on the dong 34.49 (her rise under way); she laughs at herself 34.95; 'Ghanti baji toh laga... tum aa gaye.'; his 'Main nahi hoon, Mummy!'. Push 1.00 to 1.05."),
    dict(id="S2-04", t=at("S2-04"), join=("soft", 6), plates=["S2-04a", "S2-04b"], cam=("box", *kb("S2-04")),
         fades=[(0, 1, ends(B["hug"], 14), 14)],
         note="Soft 6 fr; the door open 40.72; the box taken 41.67; the hug in on 42.47, HOLD to 43.57. Push 1.00 to 1.03."),
    dict(id="S2-05", t=at("S2-05"), join=("dissolve", B["dissolve3"][1] - B["dissolve3"][0]), plates=["S2-05"],
         cam=("box", *kb("S2-05")), fades=[],
         note="0.8 s years dissolve 43.57 to 44.37; the ring 43.57; cough 44.57; answer 44.82. Push 1.00 to 1.04."),
    dict(id="S2-06", t=at("S2-06"), join=("soft", 6), plates=["S2-06"], cam=("box", *kb("S2-06")), fades=[],
         note="Soft 6 fr (phone to her ear); 'two minutes mein meeting hai... tabiyat theek hai?'. Push 1.00 to 1.04."),
    dict(id="S2-07", t=at("S2-07"), join=("soft", 6), plates=["S2-07a", "S2-07b"], cam=("box", *kb("S2-07")),
         fades=[(0, 1, ends(B["therm"], 10), 10)],
         note="Soft 6 fr; the thermometer face down, in on the tap 49.63; HOLD to 50.63. Push 1.00 to 1.02."),
    dict(id="S2-08", t=at("S2-08"), join=("soft", 6), plates=["S2-08a", "S2-08b", "S2-08c"], cam=("s208",),
         fades=[(0, 1, B["hold_phone"][0], 10), (1, 2, B["bell4"], 6)],
         note="Soft 6 fr; 'Bilkul theek hoon, beta. Abhi so ke uthi thi.'; 'Achha. Main call back karta hoon.'; the line dies 56.29: THE ONE MOVE 1.02 to 1.11 on her face over 1.9 s; the smile goes 56.49; bell 4 57.79 her head to the door."),
    dict(id="S2-09", t=at("S2-09"), join=("soft", 6), plates=["S2-09a", "S2-09b"], cam=("box_stop", *kb("S2-09")),
         fades=[(0, 1, ends(B["box_set"], 14), 14)],
         note="Soft 6 fr on her rise; nobody, a box on the mat; lift 60.39, set on the stack in on 61.19; HOLD to 62.59. Push 1.00 to 1.03, easing to a stop."),
    # ---------------- Scene 3a ----------------
    dict(id="S3-A1", t=at("S3-A1"), join=("dissolve", 0.8), plates=["S3-A1a", "S3-A1b"],
         cam=("box", FULL, toward(1.22, 48, 52)), fades=[(0, 1, ends(B["plate_fingers"], 10), 10)],
         note="0.8 s years dissolve 62.59 to 63.39; dusk, the clock; the roti turns 64.19; bell 5 65.39. Polish r1: push 1.00 to 1.22 toward her (was 1.10)."),
    dict(id="S3-A2", t=at("S3-A2"), join=("hard",), plates=["S3-A2a", "S3-A2b", "S3-A2c"],
         cam=("box", FULL, toward(1.10, 50, 40)), fades=[(0, 1, ends(67.29, 15), 15), (1, 2, ends(68.49, 15), 15)],
         note="Hard on the dong 65.89; SLOW 2 65.89 to 69.29: shoulders lift (b in by 67.29) and sink (c in by 68.49); box out 68.79, scooter 68.99. Polish r1: push 1.00 to 1.10 toward her (was 1.06 toward the door)."),
    dict(id="S3-A3", t=at("S3-A3"), join=("dissolve", 0.6), plates=["S3-A3a", "S3-A3b"], cam=("path", "box"),
         fades=[(0, 1, ends(B["latch1"], 6), 6)],
         note="0.6 s dissolve 69.29 to 69.89 (later that night); the scrape 69.69 to 70.59; the door shut in on the latch 70.89; HOLD on the box to 72.09. Locked."),
    # ---------------- Scene 3b ----------------
    dict(id="S3-B1", t=at("S3-B1"), join=("dissolve", 0.6), plates=["S3-B1"], cam=("path", "box"), fades=[],
         note="0.6 s dissolve on the same plate 72.09 to 72.69 (night to afternoon); chime 72.39; his voice note from 72.84. Locked."),
    dict(id="S3-03", t=at("S3-03"), join=("soft", 6), plates=["S3-03a", "S3-03b", "S3-03c"], cam=("box", *kb("S3-03")),
         fades=[(0, 1, 76.40, 10), (1, 2, ends(B["comb"], 8), 8)],
         note="Soft 6 fr under his voice note; hope wakes 76.40; 'Kahin... khud toh nahi aa raha?' 76.55 to 78.76; phone down 78.84, the comb in on 78.96. Push 1.00 to 1.08."),
    dict(id="S3-04", t=at("S3-04"), join=("soft", 6), plates=["S3-04c", "S3-04a", "S3-04b"], cam=("box", *kb("S3-04", 1)),
         fades=[(0, 1, 79.71, 4), (1, 2, ends(B["plate2"], 4), 4)],
         note="Soft 6 fr; the palm wipes the wool 79.31; the plate comes 79.71; it touches down in on 80.01. Push 1.00 to 1.03."),
    dict(id="S3-05", t=at("S3-05"), join=("soft", 6), plates=["S3-05a", "H-01a"], cam=("box", FULL, kb("S3-05", 1)[1]),
         fades=[(0, 1, ends(B["light_dies"], 16), 16)],
         note="Soft 6 fr; the wait HOLD; the light dies gold to blue, her back sinks, in on 82.11 (16 fr, same plate). One push 1.00 to 1.11 toward her face."),
    dict(id="S3-06", t=B["bell6"], join=("hard",), plates=["S3-06"], cam=("still", FULL), fades=[],
         note="Hard on bell 6 82.53 (the measured onset; timing's 82.61 is 2 frames after the ding), locked."),
    # ---------------- The floor + E1-01 (one locked plate, no join between them) ----------------
    dict(id="S3-07", t=B["thud2"], join=("hard",), plates=["H-07", "S3-07f", "S3-07g", "S3-07j", "E1-01a"],
         cam=("still", FULL),
         fades=[(0, 1, ends(B["box_out2"], 6), 6), (1, 2, B["scooter3"], 24), (2, 3, 87.81, 24), (3, 4, 90.11, 8)],
         note="Hard on the thud 83.01; locked. Courier 83.91 to 86.44; the feet go, in on the box 85.66; the strip warms 86.79 to 87.59; the light dies to night 87.81 to 88.61 (F hold 88.29 to 89.61). E1-01 from 89.61 on the same plate: ringtone, her eyes move 90.11 (8 fr)."),
    # ---------------- E1 the call ----------------
    dict(id="E1-02", t=at("E1-02"), join=("hard",), plates=["E1-02a", "E1-02b"], cam=("box", *kb("E1-02")),
         fades=[(0, 1, B["rings"][2], 4)],
         note="Hard on the second ring 91.01; the phone creeps on ring 3 92.41. Push 1.00 to 1.04."),
    dict(id="E1-03", t=at("E1-03"), join=("hard",), plates=["E1-03a", "E1-03b", "E1-03c"],
         cam=("box", FULL, toward(1.03, 35, 35)),
         fades=[(0, 1, ends(B["try_S"], 8), 8), (1, 2, B["slow3"][0], 18), (2, 1, 94.95, 15)],
         note="Hard 92.81; 'S...' 93.23, 'Sau...' 94.61; SLOW 3: the hand lifts 94.01 to 94.61, comes down 94.95 to 95.45. Push 1.00 to 1.03."),
    dict(id="E1-04", t=at("E1-04"), join=("hard",), plates=["E1-04"], cam=("box_stop", *kb("E1-04")), fades=[],
         note="Hard on the ring cut 95.61; the long hall, nobody; HOLD, push 1.00 to 1.02 easing to a stop by 97.61."),
    # ---------------- E2 the days (one locked picture) ----------------
    dict(id="E2-01", t=at("E2-01"), join=("dissolve", 1.0), plates=["E2-01a", "E2-01b"], cam=("still", E104_END),
         fades=[(0, 1, 99.21, 9)],
         note="1.0 s dissolve 97.61 to 98.61 (grey morning); the hand falls 99.21. Locked at E1-04's end framing."),
    dict(id="E2-02", t=at("E2-02"), join=("dissolve", 1.0), plates=["E2-02"], cam=("still", E104_END), fades=[],
         note="1.0 s dissolve 99.81 to 100.81 (another day, noon). Locked."),
    dict(id="E2-03", t=at("E2-03"), join=("dissolve", 1.0), plates=["S0-hall-gone-low"], cam=("still", E104_END),
         fades=[], note="1.0 s dissolve 102.01 to 103.01 (days later, dusk, she is gone); clock stops 103.51; 'Kitne duble ho gaye ho, beta.' 103.96 to 105.99. Locked."),
    # ---------------- E3 ----------------
    dict(id="E3-01", t=at("E3-01"), join=("hard",), plates=["E3-01a", "E3-01b"], cam=("box", FULL, toward(1.04, 40, 45)),
         fades=[(0, 1, 106.55, 10)],
         note="Hard on 'beta' 106.01; her palm down the flat sleeve 106.55 to 106.88. Push 1.00 to 1.04."),
    dict(id="E3-02", t=at("E3-02"), join=("soft", 6), plates=["E3-02a", "E3-02b", "E3-02c"], cam=("box", *kb("E3-02")),
         fades=[(0, 1, ends(111.40, 8), 8), (1, 2, ends(B["pat3"], 4), 4), (2, 1, 111.85, 4), (1, 2, ends(B["pat4"], 4), 4)],
         note="Soft 6 fr; 'Tumne kaha tha na... aake pehnunga.' 107.91 to 111.40; SLOW 4: palms lift, pat 111.55, lift, pat 112.25; HOLD her face to 113.31. Push 1.00 to 1.06."),
    dict(id="E3-03", t=at("E3-03"), join=("soft", 6), plates=["E3-03a", "E3-03a2", "E3-03b", "E3-03b2", "E3-03c", "E3-03c2"],
         cam=("zoom",), fades=[],
         note="Soft 6 fr; THE ZOOM OUT 113.31 to 123.81 over E3-03a in b in c (about 5.2x to 1x, log eased: slow, a little faster, slowest at the end); laugh 114.81; the plate pushed 117.3; bell 7 119.91; her hand out 120.1; 'Bajne do, beta. Tum khao.' 120.91 to 122.76; HARD to black on bell 8 123.81."),
]

# visible windows
for i, s in enumerate(SHOTS):
    j = s["join"]
    if j[0] == "hard":
        s["a"] = s["t"]
    elif j[0] == "soft":
        s["a"] = s["t"] - j[1] * FR / 2
    else:
        s["a"] = s["t"]
for i, s in enumerate(SHOTS):
    if i + 1 < len(SHOTS):
        n = SHOTS[i + 1]
        j = n["join"]
        s["b"] = n["t"] if j[0] == "hard" else (n["t"] + j[1] * FR / 2 if j[0] == "soft" else n["t"] + j[1])
    else:
        s["b"] = BLACK_AT


def cos_ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def soft(x):           # half linear, half cosine: already moving at the start, never stops inside the shot
    x = min(1.0, max(0.0, x))
    return 0.5 * x + 0.5 * cos_ease(x)


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def join_k(i, t):
    """How much of shot i is in at t (0..1)."""
    s = SHOTS[i]
    k = 1.0
    j = s["join"]
    if i > 0 and j[0] != "hard":
        a0 = s["a"]
        a1 = s["t"] + j[1] * FR / 2 if j[0] == "soft" else s["t"] + j[1]
        k = cos_ease((t - a0) / (a1 - a0))
    if i + 1 < len(SHOTS):
        n = SHOTS[i + 1]
        if n["join"][0] != "hard":
            a0 = n["a"]
            a1 = n["t"] + n["join"][1] * FR / 2 if n["join"][0] == "soft" else n["t"] + n["join"][1]
            k = min(k, 1 - cos_ease((t - a0) / (a1 - a0)))
    return k


# ---------------- camera specials ----------------
CROP7 = [18.0, 26.0, 64.0, 64.0]
DRIFT7 = [18.8, 26.0, 64.0, 64.0]
PULL0, PULL1 = B["pull"], B["pull"] + 1.8
S208_END = kb("S2-08")[1]


def cam_box(s, t):
    k = s["cam"][0]
    u = (t - s["a"]) / (s["b"] - s["a"])
    if k == "still":
        return s["cam"][1]
    if k == "box":
        return lerp(s["cam"][1], s["cam"][2], soft(u))
    if k == "box_stop":
        return lerp(s["cam"][1], s["cam"][2], cos_ease(u))
    if k == "s107":
        if t < PULL0:
            return lerp(CROP7, DRIFT7, (t - s["a"]) / (PULL0 - s["a"]))
        q = cos_ease((t - PULL0) / (PULL1 - PULL0))
        s0 = 100.0 / DRIFT7[2]
        sc = math.exp(math.log(s0) * (1 - q))
        c0 = (DRIFT7[0] + DRIFT7[2] / 2, DRIFT7[1] + DRIFT7[3] / 2)
        return toward(sc, c0[0] + (52 - c0[0]) * q, c0[1] + (50 - c0[1]) * q)
    if k == "s208":
        m0, m1 = B["call_drop"], B["call_drop"] + 1.9
        if t < m0:
            z = 1.0 + 0.02 * max(0.0, t - s["a"]) / (m0 - s["a"])
        else:
            e = 1 - (1 - min(1.0, (t - m0) / (m1 - m0))) ** 2
            z = 1.02 + (100.0 / S208_END[2] - 1.02) * e
        p = (1 - 1 / z) / (1 - S208_END[2] / 100.0)
        return [S208_END[0] * p, S208_END[1] * p, 100.0 / z, 100.0 / z]
    if k == "path":
        return path_box(s["cam"][1], t)
    raise ValueError(k)


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, jj, st, n in s["fades"]:
        k = cos_ease((t - st) / (n * FR))
        if k > 0:
            moved = w[i] * k
            w[i] -= moved
            w[jj] += moved
    return w


PAD = 6


@lru_cache(maxsize=14)
def plate(name):
    im = Image.open(FR_DIR / f"{name}.png").convert("RGB")
    pw, ph = im.size
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    # a 6 px edge-replicated border so registration offsets never push the crop box off the drawing
    big = Image.fromarray(np.pad(np.asarray(im), ((PAD, PAD), (PAD, PAD), (0, 0)), mode="edge"))
    return big, (pw - bw) / 2 + PAD, (ph - bh) / 2 + PAD, bw, bh


def render_plate(name, box):
    im, ox, oy, bw, bh = plate(name)
    dx, dy = OFFSET.get(name, (0.0, 0.0))
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100 + dx, oy + bh * y / 100 + dy
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


# ---------------- E3-03: the zoom out over the nested drawings ----------------
E3 = None


def e3_setup():
    """Layer transforms into E3-03c pixels, the camera path and the face points."""
    global E3
    if E3 is not None:
        return E3
    import cv2
    sys.path.insert(0, str(HERE))
    from register_e3 import affine
    Mab = affine("E3-03a", "E3-03b")
    Mbc = affine("E3-03b", "E3-03c")
    A3 = lambda M: np.vstack([M, [0, 0, 1]])
    Tb = A3(Mbc)                       # b px -> c px
    Ta = Tb @ A3(Mab)                  # a px -> c px
    sa, ra = math.hypot(Ta[0, 0], Ta[1, 0]), math.atan2(Ta[1, 0], Ta[0, 0])
    ha, wa = 1671, 941
    START_IN = 1.07                    # start a little inside E3-03a so its feathered edge is outside the frame
    face_a = np.array([0.47 * wa, 0.318 * ha, 1.0])   # her face (between the eyes) in E3-03a
    face_c = (Ta @ face_a)[:2]
    face_frame0 = np.array([W / 2 + (face_a[0] - wa / 2) * START_IN * W / wa, H / 2 + (face_a[1] - ha / 2) * START_IN * W / wa])
    face_frame1 = face_c * (W / 941.0)  # where her face sits when E3-03c fills the frame
    s0 = START_IN * W / wa / sa        # camera scale (frame px per c px) at the start
    s1 = W / 941.0                     # at the end: E3-03c fills the frame
    # velocity profile in log zoom: slow start, a little faster in the middle, slowest (zero) at the end
    xs = np.linspace(0, 1, 2001)
    v = 0.3 * (1 - xs) + np.sin(np.pi * xs)
    F = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2)])
    F /= F[-1]
    E3 = dict(cv2=cv2, Ta=Ta, Tb=Tb, ra=ra, s0=s0, s1=s1, ff0=face_frame0, ff1=face_frame1, face_c=face_c,
              xs=xs, F=F, Ta2=Ta, Tb2=Tb)
    return E3


def e3_feather(shape, edge):
    h, w = shape
    yy = np.minimum(np.arange(h), np.arange(h)[::-1]) / (edge * w)
    xx = np.minimum(np.arange(w), np.arange(w)[::-1]) / (edge * w)
    fy = np.clip(yy, 0, 1); fx = np.clip(xx, 0, 1)
    fy = fy * fy * (3 - 2 * fy); fx = fx * fx * (3 - 2 * fx)
    return (fy[:, None] * fx[None, :]).astype(np.float32)


_lmask = {}


def e3_layer_mask(key):
    """Feathered rectangle (5% of the width) and the figure matte (e3-masks, dilated 6 px, softened) in layer px."""
    if key not in _lmask:
        import cv2
        m = np.asarray(Image.open(HERE / "e3-masks" / f"{key}-raw.png"), dtype=np.float32) / 255
        m = cv2.dilate(m, np.ones((13, 13), np.uint8))
        m = cv2.GaussianBlur(m, (0, 0), 4)
        _lmask[key] = dict(rect=e3_feather(m.shape, 0.05), matte=np.clip(m, 0, 1).astype(np.float32))
    return _lmask[key]


def e3_frame(t):
    e = e3_setup()
    cv2 = e["cv2"]
    s = next(x for x in SHOTS if x["id"] == "E3-03")
    T0, T1 = s["t"] - 3 * FR, BLACK_AT          # the move runs over the whole visible shot
    x = min(1.0, max(0.0, (t - T0) / (T1 - T0)))
    p = float(np.interp(x, e["xs"], e["F"]))     # 0..1 along the log zoom
    sc = math.exp(math.log(e["s0"]) * (1 - p) + math.log(e["s1"]) * p)
    rot = -e["ra"] * (1 - p)                     # the camera turns with E3-03a at the start, upright on E3-03c at the end
    ff = e["ff0"] * (1 - p) + e["ff1"] * p       # her face's spot in the frame
    c, sn = math.cos(rot), math.sin(rot)
    R = np.array([[c, -sn], [sn, c]]) * sc
    off = ff - R @ e["face_c"]
    Cam = np.array([[R[0, 0], R[0, 1], off[0]], [R[1, 0], R[1, 1], off[1]], [0, 0, 1]])   # c px -> frame px

    def layer(name, T):
        im = np.asarray(plate(name)[0], dtype=np.uint8)
        M = (Cam @ T @ np.array([[1, 0, -PAD], [0, 1, -PAD], [0, 0, 1]]))[:2]
        return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32), M

    def pick(a, b, t_sw, n):
        k = cos_ease((t - t_sw) / (n * FR))
        return [(a, 1 - k), (b, k)]

    I3 = np.eye(3)
    out = sum(layer(nm, I3)[0] * w for nm, w in pick("E3-03c", "E3-03c2", 120.10, 10) if w > 1e-4)
    # inner layers: her figure (rembg matte) stays sharp from the inner drawing; its room hands over to the outer
    # drawing's room early (r: 1 -> 0, while the camera is slowest), then the figure itself fades as it shrinks (g)
    for names, T, r01, lo, hi in [(pick("E3-03b", "E3-03b2", 117.15, 10), e["Tb"], (1.07, 0.98), 0.74, 0.84),
                                  (pick("E3-03a", "E3-03a2", 114.71, 10), e["Ta"], (1.055, 0.95), 0.68, 0.80)]:
        frac = sc * abs(T[0, 0] + 1j * T[1, 0]) * 941 / W   # the layer's width as a share of the frame width
        g = cos_ease((frac - lo) / (hi - lo))
        if g <= 1e-4:
            continue
        r = cos_ease((frac - r01[1]) / (r01[0] - r01[1]))
        key = names[0][0]
        lm = e3_layer_mask(key)
        img = None
        for nm, w in names:
            if w > 1e-4:
                li, _ = layer(nm, T)
                img = li * w if img is None else img + li * w
        lm_t = lm["rect"] * (r + (1 - r) * lm["matte"])
        mask = cv2.warpAffine(lm_t, (Cam @ T)[:2], (W, H), flags=cv2.INTER_LINEAR, borderValue=0)[..., None] * g
        out = out * (1 - mask) + img * mask
    return out


# ---------------- frames ----------------
def frame_t(t):
    if t >= BLACK_AT - 1e-6:
        return np.zeros((H, W, 3), np.uint8)
    out = None
    for i, s in enumerate(SHOTS):
        if not (s["a"] - 1e-9 <= t < s["b"]):
            continue
        k = join_k(i, t)
        if k <= 1e-4:
            continue
        if s["cam"][0] == "zoom":
            img = e3_frame(t)
        else:
            box = cam_box(s, t)
            img = None
            for name, wgt in zip(s["plates"], weights(s, t)):
                if wgt > 1e-4:
                    r = render_plate(name, box) * wgt
                    img = r if img is None else img + r
        out = img * k if out is None else out + img * k
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def frame_n(n):
    return frame_t(n / FPS).tobytes()


def write_shots():
    rows = []
    for s in SHOTS:
        rows.append(dict(id=s["id"], cut=round(s["t"], 3), join=list(s["join"]), visible=[round(s["a"], 3), round(s["b"], 3)],
                         plates=s["plates"], camera=s["cam"][0],
                         fades=[dict(frm=s["plates"][a], to=s["plates"][b], start=round(c, 3), frames=n)
                                for a, b, c, n in s["fades"]], note=s["note"]))
    json.dump(dict(reel="Darwaza v3 step 1", clock="reel seconds", fps=FPS, frames=N_FRAMES, black=BLACK_AT,
                   audio=str(AUDIO.relative_to(PROJ)), shots=rows), open(HERE / "shots-v3.json", "w"), indent=1)


def main():
    write_shots()
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else 5
    if "--frames" in sys.argv:
        d = HERE / "_frames"; d.mkdir(exist_ok=True)
        for t in map(float, sys.argv[sys.argv.index("--frames") + 1].split(",")):
            Image.fromarray(frame_t(t)).save(d / f"t{t:07.3f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        a, b = float(sys.argv[i + 1]), float(sys.argv[i + 2])
        d = HERE / "_strip"; d.mkdir(exist_ok=True)
        n0, n1 = round(a * FPS), round(b * FPS)
        for n in range(n0, n1):
            Image.fromarray(frame_t(n / FPS)).save(d / f"f{n:05d}_{n / FPS:07.3f}.png")
        return
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", str(OUT)],
        stdin=subprocess.PIPE)
    with Pool(jobs) as pool:
        for k, buf in enumerate(pool.imap(frame_n, range(N_FRAMES), chunksize=8)):
            enc.stdin.write(buf)
            if k % 300 == 0:
                print("frame", k, "/", N_FRAMES, flush=True)
    enc.stdin.close()
    enc.wait()
    print("wrote", OUT, N_FRAMES, "frames")


if __name__ == "__main__":
    main()
