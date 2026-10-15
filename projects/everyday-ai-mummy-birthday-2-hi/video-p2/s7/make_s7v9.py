# S7 v9 (2026-10-08, the FINAL card-rethink/PLAN.md): as v8 with: gv on give-v8 only (push 1.00 -> 1.05 on him, give-v8b
# dropped); pc: pov-card -> pov-thumb (redrawn: thumb resting on the card's lower-left front) by a 0.30 s crossfade on the
# thumb move, the drawn card face composited UNDER her thumb (s7/make_art.py skin guard); hg: a CUT to the new whole hug
# panel p2s7-hug-v8 (eyes closed), hard swap to p2s7-hug-v8b (eyes opening) at section 14.40; the piano back over 1.5 s
# from section 12.30; ots2-take is the lid-off panel. v8 files untouched.
#   python3 video-p2/s7/make_s7v9.py [--dur | --lead | --ins]  -> video/compositions/s7v9.html (id s7v9), foley-v9.txt
# ---- the v8 header follows:
# S7 v8 (2026-10-08, video-p2/card-rethink/PLAN.md option B): S7 v7 to 27.00 (the end of "ye peeche kya chhupa rahe ho?"),
# then the new card section to section t 15.60 (S7 42.60 s): caught (h3), he holds the card OUT and says "Happy birthday...
# Mummy." on HIS face (gv, new p2s7-give-v8 + mouth set), she takes it (tk), "Thank you, thank you beta!" (o2), her POV of
# the card, the thumb (pc), the card HUG, eyes closing (hg: press-v4 -> face-only dissolve to the new hug panels). Removed
# from v7: two-step, pov-him, ots2-offer, pov-grin, recog-soft, press-up, palm. INS: (19.53, 1.00), (31.30, 0.35) kept;
# (32.20, 1.20) and (34.50, 1.50) dropped; (34.50, 0.56) added (PLAN 'Build notes'). v7 files untouched.
#   python3 video-p2/s7/make_s7v8.py [--dur | --lead | --ins]  -> video/compositions/s7v8.html (id s7v8), foley-v8.txt
# ---- the v7 header follows:
# S7 v7 (2026-10-07, creator feedback + out/REVIEW-full-v2.md; v6 make_s7v6.py and render/s7-v6-*.mp4 untouched):
#  - the lid STAYS FALLEN: v6's O6 (he sets the dome back on, p2s6-recover) is cut; the opening ends at 4.60
#  - a 1.00 s pause before her "Arre, koi baat nahi, beta..." (after his broken "main...")
#  - the payoff: the step 1.00 s (was 0.65), HER POV of him in the photo pose 2.00 s (was 0.80)
#  - the card: the grin (pov-grin, the card still in HIS hands) moves to right after "Happy birthday... Mummy." (before she
#    takes the card), 1.50 s; the hand-back (palm-v4c) is cut; S7 ends on the palm with the card in HER hands (S8 opens so)
# Time map: v7 = M(v5 time) = v5 - 4.30 + the inserted holds before it (INS); voice-time holds are inserted in silence.
#   python3 video-p2/s7/make_s7v7.py [--dur | --lead | --ins | --start <shot>]  -> video/compositions/s7v7.html, foley-v7.txt
# ---- the v6 header follows:
# S7 v6 (STORY v7 'THE CRASH', 2026-10-07; video-p2/s6s8/STORYBOARD.md 'S7 NEW OPENING'): a NEW 5.40 s opening (no knock:
# the door is flung open after the crash, her worry, her POV of the dome on the floor and the full plate, the worry
# softens, he covers the plate), then S7 v5 from v5 8.90 (d1, door-v4) exactly as approved, every later time minus
# SHIFT 3.50 (LEAD 9.59 -> 6.09, DUR 51.45 -> 47.95). v5 (make_s7.py, foley.txt, render/s7-v5.mp4) is untouched.
# Writes video/compositions/s7v6.html (composition id s7v6) and video-p2/s7/foley-v6.txt.
#   python3 video-p2/s7/make_s7v6.py [--dur | --lead | --start <shot>]
# ---- v5 header follows (times below in it are v5 scene time; v6 = v5 - 3.50 from d1 on)
# Generates video/compositions/s7.html AND video-p2/s7/foley.txt (part 2, S7 v5 render = STORYBOARD-v4, the CARD REWORK,
# with the DECIDED fallback for the line: pov-him holds his breath only, the whole "Happy birthday... Mummy." plays over
# HER face on ots2-offer-v4, as approved; CARD-ASSETS.md "DECIDED").   python3 video-p2/s7/make_s7.py   (--dur scene length, --lead voice offset,
# --start <shot>, --crops the crop boxes as JSON for make_art.py)
# Plan: video-p2/s7/STORYBOARD-v4.md over STORYBOARD-v3.md (shots 1 to 14 as v3 with the v4 art swaps). Audio APPROVED and FIXED, never re-cut:
# video-p2/s7/voice-src.wav = assemble_voice.py (s7-audio.mp3 0.00 to 21.63 + beats/06-hb-cut.wav + beats/07-reply.wav,
# 27.79 s) laid at LEAD = 9.59. Voice windows RE-MEASURED on that file (20 ms RMS, speech over -40 dBFS, any sound over
# -45): they match the storyboard's table to 0.04 s, scene time:
#   01 MUMMY "Khaana kha liya, beta?" 9.85-11.35 | 02 BETA (off) "Abhi" 12.01-12.51 "nahi..." 12.85-13.87
#   03 BETA gulp 15.13-15.27, "Mummy," 15.79-16.31, "woh..." 16.57-17.01, "shaam ko..." 17.41-18.45, "main..." 18.79-19.35
#   04 MUMMY "Arre," 19.71-20.17 "koi baat nahi, beta..." 20.55-21.73 "busy the na tum." 22.27-23.31 "Sab theek hai." 23.87-24.55
#   05 MUMMY "Achha..." 25.93-27.43, soft laugh 27.53-28.15, "ye peeche kya chhupa rahe ho?" 28.47-30.17
#   06 BETA breath 31.59-31.83, "Happy birthday... Mummy." 32.57-33.71 (-4 dB baked in the beat file)
#   07 MUMMY laugh 34.69-34.95, "Thank you," 35.21-35.91, "thank you" 36.17-36.85, "beta!" 36.93-37.17
# Lip flap: states.json = scripts/lipflap.py on voice-src.wav (voice time; frame 0 = LEAD), the beat 05 laugh capped at 2
#   (.venv-voice/bin/python scripts/lipflap.py video-p2/s7/voice-src.wav 30 --cap 17.95 18.55 2 > video-p2/s7/states.json),
#   gated to the ON-SCREEN speaker's windows; mouth0 everywhere else.
# SAD / quiet mode: no stickers, no pops, sine easing only, every shot one whole-panel push (max 1.10); pose changes are
# drawn panels joined by hard swaps (start == end) or face-only dissolves. The card art (front composite, inside words)
# and the v3 CROPS are baked by make_art.py. The clock hands are our own SVG on the blank dial (P1 s8.html recipe), 11:55.
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
P1 = ROOT.parent / "everyday-ai-mummy-birthday-hi"
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, BASE_CSS, FW, FH, frame_db, frame_db2, gate_flap, gate_flap2, gate_flap3

SID = "s7v9"
SHIFT = 3.50                  # v5 time - SHIFT = v6 time (from d1 on)
HAND = 5.40                   # the new opening ends; v5 8.90 (d1) resumes
IMG = ROOT / "video/assets/img"
# trim (2026-10-08, TRIM-10S #1 + #15, Sourabh approved): her POVs lf (the dome on the tiles) and po (the full plate) are
# dropped, her worry face cuts straight to ws; every later time, LEAD and the card section move -TRIM. S7_TRIM=0 = v9 exactly.
TRIM = float(__import__('os').environ.get('S7_TRIM', '1.70'))
# FILLER-CUT.md #13, #14 (version five, FILLER=1): ws 1.20 -> 0.85 and d1's lead-in before her first word -0.35 (the voice
# and every later time -0.70); the leftover 0.35 s hold of the cut two-step (INS 31.30) removed: h3 1.40 -> 1.05, the card
# section from gv on -0.35. Pauses before Arre (1.00) and Achha (1.29), every line and pc stay.
FILLER = __import__('os').environ.get('FILLER') == '1'
EXTRA, WSCUT, H3CUT = (0.70, 0.35, 0.35) if FILLER else (0.0, 0.0, 0.0)
# V3 (2026-10-08, Sourabh; two-b unchanged without V3): with SINGLE the opening is one held d1; its silent lead before
# "Khaana kha liya, beta?" -1.50 (her line 1.65 s in: the door-fling sound at 0.00 and more than 1.0 s before her line kept)
V3 = __import__('os').environ.get('V3') == '1' and FILLER and __import__('os').environ.get('SINGLE') == '1'
if V3: EXTRA = round(EXTRA + 1.50, 2)
BASE = round(4.30 + TRIM + EXTRA, 2)  # v5 8.90 (d1) -> v7 4.60: the opening without O6 (trim: 2.90)
# inserted holds, v5 scene time (each sits in silence between approved beats; the voice gets the same silence)
INS = [(19.53, 1.00, "her pause before Arre (after main... ends 19.35, Arre 19.71)"),
       (31.30, 0.35, "the step to 1.00 s (in the digital silence before his breath, which starts at 31.39)"),
       (34.50, 0.56, "v8: the give holds after Mummy. (33.71) before the take and her laugh (34.69)")]
def Ms(t5):   # a start time (or an instant): holds AT t5 are before it
    return round(t5 - BASE + sum(d for a, d, _ in INS if t5 >= a - 1e-9), 3)
def Me(t5):   # an end time: a hold starting exactly at t5 comes after it
    return round(t5 - BASE + sum(d for a, d, _ in INS if t5 > a + 1e-9), 3)
def Minv(t):  # v7 -> v5 time, None inside an inserted hold
    off = -BASE; prev = -1e9
    for a, d, _ in INS:
        if t < a + off: return t - off if t - off >= prev else None
        if t < a + off + d: return None
        off += d; prev = a
    return t - off
END5 = 48.65                  # (v7) not used for the end in v8: DUR is the section's end
INS = [x for x in INS if not (H3CUT and abs(x[0] - 31.30) < 1e-6)]
# V3B (2026-10-08, Sourabh: 'his mouth moves when he is not saying anything; remove the pause'): his stalled line keeps
# "Abhi" 0.35 s "nahi..." as it is (already a short hesitation); the 1.31 s silence after "nahi..." (with a faint breath)
# is cut to 0.33 s before the gulp, and the gulp -> "Mummy," gap 0.53 -> 0.31 s: two cuts in true silence (negative holds,
# v5 voice time), S7 -1.20 s. The lip flap is gated on his real voice (p2lib.gate_flap).
V3B = V3 and __import__('os').environ.get('V3B') == '1'
if V3B:
    INS = sorted(INS + [(14.02, -0.98, "V3B: the silence after nahi... (and its faint breath) to 0.33 s before the gulp"),
                        (15.33, -0.22, "V3B: gulp -> Mummy, 0.53 -> 0.31 s")])
SEC = round(27.00 - TRIM - EXTRA + (sum(d for a, d, _ in INS if d < 0) if V3B else 0.0), 2)  # v8: section t 0.00 = v7 27.00 (d3 ends); trim: 25.30
# tight (2026-10-08, version four): after her reply, her POV of the card (pc) 3.00 -> 2.20 (the thumb 1.35 -> 0.95 in) and the
# hug (hg, the peak) 3.50 -> 2.90 (eyes open 2.30 -> 1.80 in: 1.80 s closed, 1.10 open); the clock, foley and the piano's
# return follow. S7_TIGHT=0 = the v9 trim section.
TIGHT = __import__('os').environ.get('S7_TIGHT', '1') == '1'
PC0 = 9.10; PC_D, HG_D = (2.20, 2.90) if TIGHT else (3.00, 3.50); HG0 = round(PC0 + PC_D, 2); SEND = round(HG0 + HG_D, 2)   # section times
TH0 = 0.95 if TIGHT else 1.35; EYES = 1.80 if TIGHT else 2.30
LEAD, DUR = round(9.59 - BASE, 2), round(SEC + SEND - H3CUT, 2)   # 5.29 (voice-src 0.00), 42.60; trim: 3.59, 40.90

# ---- STAND-INS: art not made yet (image limit). While the real file is missing from media/art, the shot uses the stand-in.
# When the real one lands (and make_art.py has copied/cropped it), it is used automatically; then delete its line here.
STANDIN = {}   # empty since 2026-10-06 late: untie, press, press-up, pov-thumb, palm-close2 all drawn (ART-MAP "the last five edits")
# ---- the v3 framing fix by CROP (ART-MAP "S7 v3 framing fix by CROP"): hd box x, y, width (9:16), the SAME box for a family
OTS2C = (160, 470, 920)
CROP = {n: OTS2C for n in ("ots2", "ots2-v4", "ots2-down-v4", "ots2-offer-v4", "ots2-offer-hb-v4", "ots2-take", "ots2-recog-soft",
                           "ots2-press-v4", "ots2-press-up-v4")}      # "ots2" = the mouth set's frame (MOUTH below)
CROP["two-step-v4"] = (240, 620, 960)
POVC = (264, 420, 960)          # pov-him and pov-grin: ONE box (the rhyme), him head to knees, closer than the two-step
for n in ("pov-him", "pov-grin"): CROP[n] = POVC
PALMC = (220, 400, 1000)        # palm-v4 / v4b / v4c: one box, both people bigger than in the two-step (never wider)
for n in ("palm-v4", "palm-v4b", "palm-v4c"): CROP[n] = PALMC
CROP["hide-v4"] = (0, 0, 950)   # drops the rug strip left below y 1690 (ART-MAP)

def real(n): return (ROOT / f"media/art/p2s7-{n}-hd.png").exists()
# the closer HIM (2026-10-08, approved by Sourabh: a medium shot, a framing exception): with S7_HELD=1 every "him" / "him-up"
# shot (the held stalled sorry h1, the caught look-up h3) uses p2s7-him-med / -med-up and the mouth set p2s7-him-med.
HIM_MED = __import__('os').environ.get('S7_HELD') == '1' and (IMG / 'p2/p2s7-him-med.png').exists()
def pan(n):
    if HIM_MED and n in ('him', 'him-up'): return f"p2/p2s7-{n.replace('him', 'him-med')}"
    """panel path for a p2s7 name, through the stand-in map"""
    if n in STANDIN and not real(n): n = STANDIN[n]
    return f"p2/p2s7-{n}"
ACTIVE_STANDINS = {k: v for k, v in STANDIN.items() if not real(k)}

def cpt(n, x, y):
    """hd panel px -> px of the cropped panel as make_art.py saves it (1440 wide)"""
    if n not in CROP: return (x, y)
    cx, cy, w = CROP[n]; f = 1440 / w
    return (round((x - cx) * f), round((y - cy) * f))

# ---- shot table, v3 scene time (STORYBOARD-v3). Each row:
# (sid, panel, t0, t1, (scale from, to), view centre from, to [panel px of the file in assets], base mouth key or None,
#  [(pose panel, t0, t1, mouth key or None)] layers: t0 == t1 is a HARD swap, else a dissolve, cool grade, note)
FACE = {"door": (670, 800), "mum": (775, 850), "mumeye": (770, 815), "him": (830, 770), "himeye": (828, 735)}
if HIM_MED: FACE.update({"him": (800, 1460), "himeye": (805, 1425)})   # the medium-shot panel (measured by the art agent)   # v8: him at adult scale (regenerated 2026-10-08)   # v7 late: the new him / him-up art; the doorway family face centre (670, 800) (ChatGPT combined redo)
KNOCK_C = (700, 730)                          # between the fist back and the knuckles on the door, p2s7-knock-* hd px
KNOCK = [("back", 1.20), ("hit", 1.75), ("back", 2.00), ("hit", 2.45), ("back", 2.70)]
HITS = [t for k, t in KNOCK if k == "hit"]
SB_C0, SB_C1 = (800, 900), (1198, 700)        # stepback: between him and the door -> the lit gap (dooropen-braid gap x 1182..1214)
O2_EYE = cpt("ots2", 835, 840); O2_FACE = cpt("ots2", 840, 880); O2_CHIN = cpt("ots2", 840, 960)   # her face in the ots2 family
O2_CARD = cpt("ots2", 820, 1150)              # between her face and the card at her chest
TS_HIM, TS_MID = cpt("two-step-v4", 500, 1100), cpt("two-step-v4", 760, 1100)
PH_C = cpt("pov-him", 735, 1075)                # between his face and the card
PG_C = cpt("pov-grin", 722, 1000)               # his grin, the card still in frame
PC_C, PT_C = (720, 1430), (552, 1529)
HUG_C = (900, 930)                              # (creator: the hug was cut) the WHOLE (wider, redrawn) hug panel, between her face (860, 780) and the card (960, 1120)
THUMB2 = (420, 1500)                            # v9: between the card's middle and her thumb tip (205, 1475) on the redrawn pov-thumb           # pov-card: the drawing; the drawn boy's face (no crop)
PM_C = cpt("palm-v4", 710, 760)                 # between their faces
HI_C = cpt("hide-v4", 330, 1060)   # two-step: on him, then between them
D2_C0 = FACE["door"]; D2_C1 = (FACE["door"][0] - 40, FACE["door"][1] + 40)
SHOTS = [
    ("ck", "p1/s8a-clock",         0.00,  1.20, (1.03, 1.06), (801, 840), (801, 840), None, [], .10, "the hall clock, 11:55"),
    ("kc", "p2/p2s7-knock-back",   1.20,  3.45, (1.03, 1.06), KNOCK_C, KNOCK_C, None, [], 0, "the knock: back, hit, back, hit, then the held silence"),
    ("pl", "p2/p2s1-pillow",       3.45,  4.30, (1.00, 1.04), (620, 1350), (620, 1350), None, [], .10, "her side: the phone face down"),
    ("dp", pan("dupatta"),         4.30,  5.90, (1.00, 1.04), (700, 1000), (700, 1000), None, [], .06, "the dupatta pulled on, eyes closed, one breath"),
    ("sb", pan("stepback"),        5.90,  8.90, (1.00, 1.08), SB_C0, SB_C1, None, [(pan("dooropen-braid"), 7.70, 8.10, None)], .06,
     "he waits mid-hall; the latch; the door opens a hand's width (her braid in the gap)"),
    ("d1", pan("door-v4"),            8.90, 11.88, (1.00, 1.04), FACE["door"], FACE["door"], "door", [], .04, "the put-on smile; Khaana kha liya, beta?"),
    ("m1", pan("mum-hand-v4"),       11.88, 15.05, (1.00, 1.03), FACE["mumeye"], FACE["mumeye"], None, [], .03, "listening: Abhi... nahi..."),
    ("h1", pan("him"),            15.05, 17.35, (1.00, 1.05), FACE["him"], FACE["him"], "him", [], .06, "the gulp; Mummy, woh..."),
    ("m2", pan("mum-hand-v4"),       17.35, 21.75, (1.00, 1.05), FACE["mum"], FACE["mum"], "mum", [], .03, "LONG HOLD 1: shaam ko... main... / Arre, koi baat nahi, beta..."),
    ("h2", pan("him"),            21.75, 22.95, (1.07, 1.10), FACE["him"], FACE["him"], None, [], .06, "her kindness lands on him"),
    ("m3", pan("mum-hand-v4"),       22.95, 24.60, (1.02, 1.04), FACE["mumeye"], FACE["mumeye"], "mum", [], .03, "...tum. Sab theek hai."),
    ("d2", pan("door-concern-v4"), 24.60, 27.30, (1.00, 1.04), D2_C0, D2_C1, None,
     [(pan("door-tease-v4"), 25.89, 25.89, "tease"), (pan("door-notice-v4"), 26.55, 26.55, "notice")], .04,
     "concern held 1.29 s, then the bright Achha..., then her eyes drop to his hidden hand"),
    ("hi", pan("hide-v4"),        27.30, 28.36, (1.00, 1.06), HI_C, HI_C, None, [], .04, "INSERT: his hand presses the card out of sight (her laugh)"),
    ("d3", pan("door-tease-v4"),     28.36, 30.30, (1.04, 1.06), D2_C1, D2_C1, "tease", [], .04, "ye peeche kya chhupa rahe ho?"),
    # ---- v4 tail (STORYBOARD-v4 from 30.30, the DECIDED fallback at 31.75 / 32.55)
    ("h3", pan("him"),            30.30, 31.10, (1.07, 1.09), FACE["himeye"], FACE["himeye"], None, [(pan("him-up"), 30.70, 30.70, None)], .06, "caught; he looks up (held 0.40)"),
    ("ts", pan("two-step-v4"),    31.10, 31.75, (1.00, 1.04), TS_HIM, TS_MID, None, [], .04, "the step to arm's length, the card lifted to his chest"),
    ("ph", pan("pov-him"),        31.75, 32.55, (1.00, 1.03), PH_C, PH_C, None, [], .03, "HER POV: the photo come alive, his breath only (fallback, no flap)"),
    ("of", pan("ots2-offer-v4"),  32.55, 34.50, (1.00, 1.04), O2_EYE, O2_EYE, None, [(pan("ots2-offer-hb-v4"), 33.05, 33.60, None)], .03,
     "LONG HOLD 2: Happy birthday... Mummy. over her face (as approved); her face moves"),
    ("tk", pan("ots2-take"),      34.50, 35.15, (1.04, 1.05), O2_EYE, O2_EYE, None, [], .03, "the take, same camera: four hands, her closed smile (her laugh)"),
    ("o2", pan("ots2-v4"),        35.15, 38.15, (1.00, 1.04), O2_FACE, O2_FACE, "ots2", [(pan("ots2-down-v4"), 37.45, 37.45, None)], .03,
     "Thank you, thank you beta! bright; then her eyes go down to the card"),
    ("pc", pan("pov-card"),       38.15, 39.35, (1.00, 1.04), PC_C, PC_C, None, [], 0, "THE CARD FRONT: the viewer first (the held note)"),
    ("rc", pan("ots2-recog-soft"), 39.35, 41.55, (1.00, 1.03), O2_EYE, O2_EYE, None, [], .03, "LONG HOLD 3: recognition, moved not alarmed; the one silence"),
    ("pt", pan("pov-thumb"),      41.55, 43.05, (1.03, 1.06), PC_C, PT_C, None, [], 0, "her thumb on the drawn boy's face"),
    ("pr", pan("ots2-press-v4"),  43.05, 45.25, (1.00, 1.04), O2_CHIN, O2_CHIN, None, [(pan("ots2-press-up-v4"), 44.25, 44.25, None)], .03,
     "the card to her heart; she holds back tears; her eyes lift to him (hard swap 44.25)"),
    ("pm", pan("palm-v4b"),       45.25, 48.65, (1.00, 1.05), PM_C, PM_C, None, [], .04,
     "THE PALM: palm-v4b held (her palm on his cheek, his face and small shy smile visible); the v4 -> v4b dissolve ghosted her hand and bangles, so dropped"),
    ("pv", pan("palm-v4c"),       48.65, 49.25, (1.05, 1.06), PM_C, PM_C, None, [], .04, "the hand-back: four hands on the card, his eyes up to her"),
    ("pg", pan("pov-grin"),       49.25, 51.45, (1.00, 1.04), PG_C, PG_C, None, [], .03, "THE GRIN: the photo, grown up, smiling; hard cut to S8"),
]
# ---- v7: drop the v5 opening (ck, kc, pl, dp, sb) and the tail (pv hand-back, pg grin), map the rest through Ms/Me,
# put the grin (unchanged row, new times) after "Happy birthday... Mummy." (of), before the take (tk)
# ---- v7 (creator, 2026-10-07 late): WHOEVER SPEAKS IS ON SCREEN (reactions only in pauses or the last part of a line).
# v5 times here. (1) his "Abhi... nahi..." (12.01 to 13.87) was on her listening face (m1): now on HIM (ha, his mouth set),
# her listening face in the pause after it (m1 14.10 to 15.05). (2) his "shaam ko... main..." (17.41 to 19.35) was on her
# (m2): h1 now runs to 19.53, her face from the pause (the 1.00 s hold) through "Arre... busy the na tum. Sab theek hai."
# (3) h2 (his face during her "busy the na tum") is cut; m2 and m3 are one shot on mum-hand-v4.
def _row(sid): return next(r for r in SHOTS if r[0] == sid)
_m1, _h1, _m2 = _row("m1"), _row("h1"), _row("m2")
_new = []
for r in SHOTS:
    if r[0] == "m1":
        _new.append(("ha", pan("him"), 11.88, 14.10, (1.00, 1.03), FACE["him"], FACE["him"], "him", [], .06, "HIM: Abhi... nahi... (on screen, his mouth set)"))
        _new.append(("m1", _m1[1], 14.10, 15.05, (1.00, 1.03), _m1[5], _m1[6], None, [], _m1[9], "her listening face in the pause after his nahi..."))
    elif r[0] == "h1": _new.append(r[:3] + (19.52,) + r[4:10] + ("the gulp; Mummy, woh... shaam ko... main... (all on him)",))
    elif r[0] == "m2": _new.append(("m2", _m2[1], 19.52, 24.60, (1.00, 1.05), FACE["mum"], FACE["mum"], "mum", [], _m2[9], "the pause (1.00 s), then Arre, koi baat nahi, beta... busy the na tum. Sab theek hai."))
    elif r[0] in ("h2", "m3"): continue
    else: _new.append(r)
SHOTS = _new
_PG = next(s for s in SHOTS if s[0] == "pg")
SHOTS = [(s[0], s[1], Ms(s[2]), Me(s[3])) + s[4:8] + ([(l[0], Ms(l[1]), Ms(l[2]), l[3]) for l in s[8]],) + s[9:]
         for s in SHOTS if s[0] not in ("ck", "kc", "pl", "dp", "sb", "pv", "pg")]
_k = [s[0] for s in SHOTS].index("tk")
SHOTS.insert(_k, ("pg", _PG[1], Me(34.50), Ms(34.50)) + _PG[4:8] + ([],) + (_PG[9], "THE GRIN (moved, v7): the photo, grown up, smiling, the card still in his hands; she takes it next"))
DFACE = FACE["door"]                                   # her face on the door-v4 family (door-worry / -down / -v4-open are edits of it)
OPENING = [
    ("wo", "p2/p2s7-door-worry", 0.00, 1.70, (1.00, 1.03), DFACE, DFACE, None, [("p2/p2s7-door-down", 1.10, 1.10, None)], .04,
     "O1 + O2: the door flung open, worried and breathless, dupatta slipped; E5 hard swap 1.10: her eyes drop to his feet"),
    ("lf", "p2/p2s6-floor-pov", 1.70, 2.50, (1.04, 1.07), (700, 1450), (700, 1450), None, [], .04, "O3 HER POV: the dome upside down on the tiles, her door open, her lamp light across the floor (REVIEW-1 #1)"),
    ("po", "p2/p2s6-open", 2.50, 3.40, (1.00, 1.05), (680, 1340), (1000, 1380), None, [], .04, "O4 HER POV: the full plate, kheer untouched, both katli: he has not eaten"),
    ("ws", "p2/p2s7-door-worry", 3.40, 4.60, (1.00, 1.04), DFACE, DFACE, None, [("p2/p2s7-door-v4-open", 3.70, 4.20, None)], .04,
     "O5: the worry softens into the tired small smile (face-only dissolve 3.70 to 4.20 to E3 = door-v4's own face)"),
]   # v7: O6 (cv, the dome put back on) is CUT: the lid stays fallen
if TRIM:   # lf and po dropped; ws (and its face-only dissolve) moves up by their 1.70 s
    _w = next(r for r in OPENING if r[0] == "ws"); _d = round(_w[2] - OPENING[0][3], 2)
    OPENING = [OPENING[0], _w[:2] + (round(_w[2] - _d, 2), round(_w[3] - _d, 2)) + _w[4:8] + ([(l[0], round(l[1] - _d, 2), round(l[2] - _d, 2), l[3]) for l in _w[8]],) + _w[9:]]
    assert abs(_d - TRIM) < 1e-6, (_d, TRIM)
    # the jump-cut fix (2026-10-08, v9 trim review): wo and ws are the SAME panel (p2s7-door-worry); ws now starts on wo's
    # end framing (scale 1.03, same centre) and carries the push on to 1.05, so the cut plays as her eyes lifting on a
    # still background (a whole-panel scale on the same view centre, nothing warped). S7_WSFIX=0: the v9 trim framing (1.00 -> 1.04).
    if __import__('os').environ.get('S7_WSFIX', '1') == '1':
        _wo, _ws = OPENING
        assert _wo[1] == _ws[1] and _wo[6] == _ws[5], (_wo, _ws)
        OPENING = [_wo, _ws[:4] + ((_wo[4][1], round(_wo[4][1] + 0.02, 2)),) + _ws[5:]]
# ---- v8: the card section replaces everything after d3 (PLAN option B shot list, v7 time = SEC + section t)
GV_C = (730, 800)                                   # give-v8: between his face (450, 760) and hers (about 1010, 730)
GIVE_HIM = (520, 800)                               # v9: the push ends on him
T = lambda t: round(SEC + t - (H3CUT if t >= 1.40 - 1e-6 else 0.0), 2)   # (FILLER: h3 ends 1.05, the section after it -0.35)
SECTION = [
    ("h3", pan("him"), T(0.00), T(1.40), (1.00, 1.04), FACE["himeye"], FACE["himeye"], None, [(pan("him-up"), T(0.60), T(0.60), None)], .06, "caught, then he looks up (hard swap)"),
    ("gv", "p2/p2s7-give-v8", T(1.40), T(4.40), (1.00, 1.05), GV_C, GIVE_HIM, "give", [], .04,
     "he holds the card OUT; breath, then Happy birthday... Mummy. on his face (the push moves onto him)"),
    ("tk", pan("ots2-take"), T(4.40), T(5.70), (1.04, 1.05), O2_EYE, O2_EYE, None, [], .03, "four hands, she takes it (her small laugh)"),
    ("o2", pan("ots2-v4"), T(5.70), T(9.10), (1.00, 1.04), O2_FACE, O2_FACE, "ots2", [(pan("ots2-down-v4"), T(8.10), T(8.10), None)], .03,
     "Thank you, thank you beta! bright; then her eyes to the card"),
    ("pc", pan("pov-card"), T(PC0), T(HG0), (1.00, 1.05), PC_C, THUMB2, None, [(pan("pov-thumb"), T(PC0 + TH0), T(PC0 + TH0 + 0.30), None)], 0,
     "HER POV: the card front; her thumb comes to rest on its lower-left front (0.30 s crossfade on the move); the push follows it; true silence"),
    ("hg", "p2/p2s7-hug-v8", T(HG0), T(SEND), (1.00, 1.04), HUG_C, HUG_C, None, [("p2/p2s7-hug-v8b", T(HG0 + EYES), T(HG0 + EYES), None)], .03,
     "THE PEAK (a cut): the card hugged to her heart, eyes closed, deeply moved; hard swap 14.40: her eyes open; the piano returns"),
]
_cut = [s[0] for s in SHOTS].index("h3")
SHOTS = SHOTS[:_cut] + SECTION
SHOTS = OPENING + SHOTS
if WSCUT:   # ws ends 0.35 sooner; d1 starts there (its lead-in before her first word is 0.35 shorter)
    _wsr = SHOTS[len(OPENING) - 1]; SHOTS[len(OPENING) - 1] = _wsr[:3] + (round(_wsr[3] - WSCUT, 2),) + _wsr[4:]
    _d1 = SHOTS[len(OPENING)]; SHOTS[len(OPENING)] = _d1[:2] + (round(_wsr[3] - WSCUT, 2),) + _d1[3:]
assert abs(SHOTS[len(OPENING)][2] - (4.60 - TRIM - WSCUT)) < 1e-6, SHOTS[len(OPENING)]
assert all(abs(a[3] - b[2]) < 1e-6 for a, b in zip(SHOTS, SHOTS[1:])), [(a[0], a[3], b[2]) for a, b in zip(SHOTS, SHOTS[1:]) if abs(a[3] - b[2]) > 1e-6]
# a stand-in layer identical to its base (press-up on press, palm-close2 on palm-close) is dropped, not swapped to itself
SHOTS = [s[:8] + ([l for l in s[8] if l[0] != s[1]],) + s[9:] for s in SHOTS]
# HELD (2026-10-08, Sourabh's rule: emotional beats = fewer frames, each held long; S7_HELD=1). Voice, its gaps, the card beats
# and every flap window keep their times; only cuts go: (1) "Abhi... nahi...", her listening cutaway and "Mummy, woh... shaam ko...
# main..." become ONE held single on HIM (his stalled sorry; same panel and mouth set as before); (2) concern -> "Achha..." -> the
# card-hiding insert -> "ye peeche kya chhupa rahe ho?" become ONE held shot on HER (the door-concern push carried on, the drawn
# tease / notice faces swapping on it, tease back for her question); (3) her POV card insert goes: her face holds at the card
# (o2, eyes down) until the hug. The opening (wo/ws, one framing since the ws fix), d1, m2 and the card section beats stay.
if __import__("os").environ.get("S7_HELD") == "1":
    _r = {x[0]: x for x in SHOTS}
    NOPC = __import__("os").environ.get("S7_HELD_NOPC") == "1"   # (four-e) her POV of the card dropped; default (Sourabh, four-f): pc back, 2.20 s
    _new = []
    for x in SHOTS:
        sid = x[0]
        if sid in ("m1", "h1", "hi", "d3") or (sid == "pc" and NOPC): continue
        if sid == "ha":
            h1 = _r["h1"]
            _new.append(("h1", h1[1], x[2], h1[3], (1.00, 1.03) if HIM_MED else (1.00, 1.06), FACE["him"], FACE["him"], "him", [], h1[9],
                         "HELD: Abhi... nahi... / the pause / the gulp; Mummy, woh... shaam ko... main... (all on him, one slow push)"))
        elif sid == "d2":
            d3 = _r["d3"]
            _new.append(("d2", x[1], x[2], d3[3], (1.00, 1.06), D2_C0, D2_C1, None, x[8] + [(pan("door-tease-v4"), d3[2], d3[2], "tease")], x[9],
                         "HELD: concern 1.29 s, Achha..., her laugh, her eyes drop to his hidden hand, then tease again: ye peeche kya chhupa rahe ho?"))
        elif sid == "o2" and NOPC:
            _new.append(x[:3] + (_r["pc"][3],) + x[4:10] + ("HELD: Thank you, thank you beta! then her eyes stay down on the card until the hug",))
        else: _new.append(x)
    if HIM_MED: _new = [x[:4] + ((1.00, 1.02),) + x[5:] if x[0] == "h3" else x for x in _new]   # gentle on the medium shot (no head crop)
    # SINGLE (2026-10-08, Sourabh: one drawing per shot; only a slow push and the speaker's flap; no mid-shot swaps between
    # different drawings). The opening (wo eyes drop, ws soft smile, d1) is ONE held d1 (door-v4, her own talking panel and
    # mouth set; mouth closed until her line); d2 holds the tease face (her two lines "Achha..." and "ye peeche kya chhupa
    # rahe ho?" are on it, flap on both); o2 holds her thank-you face (no eyes-down swap); pc is the clean card front (no
    # thumb crossfade); hg holds the hug with eyes closed. h3's look-up stays (the same drawing, eyes patched: approved).
    if __import__("os").environ.get("SINGLE") == "1":
        _o = []
        for x in _new:
            if x[0] in ("wo", "ws"): continue
            if x[0] == "d1": x = (x[0], x[1], 0.0, x[3], (1.00, 1.04)) + x[5:8] + ([],) + x[9:10] + ("SINGLE: her put-on smile held from the door flung open through Khaana kha liya, beta? (one push)",)
            elif x[0] == "d2": x = (x[0], pan("door-tease-v4"), x[2], x[3], x[4], x[5], x[6], "tease", [], x[9], "SINGLE: the tease face held: concern 1.29 s, Achha..., her laugh, ye peeche kya chhupa rahe ho?")
            elif x[0] in ("o2", "hg"): x = x[:8] + ([],) + x[9:]
            elif x[0] == "pc": x = x[:6] + (x[5],) + x[7:8] + ([],) + x[9:]   # the push stays on the card centre (no move to the thumb)
            _o.append(x)
        _new = _o
    SHOTS = _new
    assert all(abs(a[3] - b[2]) < 1e-6 for a, b in zip(SHOTS, SHOTS[1:]))
START = {s[0]: s[2] for s in SHOTS}
KBACK, KHIT = "p2/p2s7-knock-back", "p2/p2s7-knock-hit"

# lip flap: per mouth set, (mouth dir, face box hd px as in its box.json, crop key or None, the speaker's windows in scene s, max state)
MOUTH0 = {"door":   ("p2s7-door", (490, 630, 360), None, [(9.85, 11.35)], 2),
         "mum":    ("p2s7-mum",  (570, 640, 380), None, [(19.72, 20.16), (20.56, 21.72), (22.28, 23.30), (23.86, 24.54)], 2),
         "him":    ("p2s7-him",  (690, 640, 260), None, [(12.01, 12.51), (12.85, 13.87), (15.79, 16.31), (16.57, 17.03), (17.41, 18.45), (18.79, 19.35)], 3),   # v7: Abhi... nahi... and shaam ko... main... on him too   # v7 late: the new mouth set on the new him
         "tease":  ("p2s7-door-tease", (490, 630, 360), None, [(25.94, 27.27), (28.46, 30.18)], 2),
         "notice": ("p2s7-door-notice", (490, 630, 360), None, [(25.94, 27.27)], 2),
         "ots2":   ("p2s7-ots2", (640, 700, 400), "ots2", [(35.17, 35.91), (36.17, 36.85), (36.93, 37.17)], 3),
         "give":   ("p2s7-give-v8", (330, 620, 260), None, [(32.57, 33.71)], 3)}   # v8: his "Happy birthday... Mummy." on his own face
if HIM_MED: MOUTH0["him"] = ("p2s7-him-med",) + ((560, 1180, 420),) + MOUTH0["him"][2:]   # box.json of the medium-shot set
MOUTH = {k: (a, b, c, [(Ms(x), Me(y)) for x, y in w], m) for k, (a, b, c, w, m) in MOUTH0.items()}   # v7 windows
# v7 late (art redone: the doorway family with the diagonal dupatta, the new him): a mouth set is used only if its closed
# mouth still matches the panel it is drawn on (mean RGB difference inside the mouth's opaque area <= 12; the sets that
# match score 5 to 10). The old door / door-tease / door-notice sets score 67 to 68 on the redrawn faces: no flap there
# (face-only swaps stay) until new sets are made on the new faces.
MOUTH_ON = {"door": "p2s7-door-v4", "tease": "p2s7-door-tease-v4", "notice": "p2s7-door-notice-v4", "mum": "p2s7-mum-hand-v4",
            "ots2": "p2s7-ots2-v4", "him": "p2s7-him-med" if HIM_MED else "p2s7-him", "give": "p2s7-give-v8"}
FIT = {}
def _fits(k):
    try: from PIL import Image, ImageChops, ImageStat
    except ImportError: return True        # (music_v7.py imports this file under a venv without PIL: it only needs the time map)
    d = ROOT / f"media/art/mouths/{MOUTH[k][0]}"; x, y, sz = MOUTH[k][1]
    if not all((d / f"mouth{i}.png").exists() for i in range(4)): FIT[k] = None; return False   # a set still being made
    m = Image.open(d / "mouth0.png").convert("RGBA").resize((sz, sz))
    p = Image.open(ROOT / f"media/art/{MOUTH_ON[k]}-hd.png").convert("RGB").crop((x, y, x + sz, y + sz))
    mask = m.split()[3].point(lambda v: 255 if v > 200 else 0)
    st = ImageStat.Stat(ImageChops.difference(m.convert("RGB"), p).convert("L"), mask)
    FIT[k] = round(st.mean[0], 1); return FIT[k] <= (22 if MOUTH[k][0] == "p2s7-him-med" else 12)   # him-med: 19.8 by this measure (its own fit err 14.9; the edge of the closed mouth's soft alpha), checked by eye on the render
def _ok(k):
    d = ROOT / f"media/art/mouths/{MOUTH[k][0]}"
    if (d / "box.json").exists() and not _fits(k): return False

    return (d / "mouth3.png").exists() and (d / "box.json").exists() and json.load(open(d / "box.json"))["box"] == list(MOUTH[k][1])
MOUTH_OK = {k: _ok(k) for k in MOUTH}
if not all(MOUTH_OK.values()): print("NO FLAP (mouth set missing or not matching the panel):", {k: FIT.get(k) for k, ok in MOUTH_OK.items() if not ok}, file=sys.stderr)
ST = json.load(open(HERE / "states.json"))["states"]

def flap_states(key, t0, t1):
    wins, cap = MOUTH[key][3], MOUTH[key][4]; out = []
    for k in range(round((t1 - t0) * 30)):
        t = t0 + k / 30; t5 = Minv(t); f = round((t5 - 9.59) * 30) if t5 is not None else -1   # voice frame (v5 LEAD 9.59)
        on = any(a - 1 / 30 <= t < b for a, b in wins) and 0 <= f < len(ST)
        out.append(min(ST[f], cap) if on else 0)
    if V3B:   # gate on his/her real voice (the mix's gain windows applied), one frame = one voice frame
        en = []
        for k in range(len(out)):
            t5 = Minv(t0 + k / 30); f = round((t5 - 9.59) * 30) if t5 is not None else -1
            en.append(VOICE_DB[f] if 0 <= f < len(VOICE_DB) else None)
        if __import__('os').environ.get('V3D') == '1':   # v3d: word-smooth (open on the word's onset frame, never close inside a word)
            en2 = []
            for k in range(len(out)):
                t5 = Minv(t0 + k / 30); f = round((t5 - 9.59) * 30) if t5 is not None else -1
                en2.append(VOICE_DB2[f] if 0 <= f < len(VOICE_DB2) else None)
            out, _w = gate_flap3(out, en2)
        elif __import__('os').environ.get('GATE2') == '1':   # v3c: the stricter rule; blips logged for the report
            out, rm = gate_flap2(out, en); BLIPS.extend((round(t0 + i / 30, 3), round(t0 + j / 30, 3)) for i, j in rm)
        else: out = gate_flap(out, en)
    return out
BLIPS = []
VOICE_DB = frame_db(HERE / "voice-src.wav", gains=[(2.288, 9.950, -3.0), (2.35, 3.12, 7.4), (25.02, 27.80, -2.0)]) if V3B else []
VOICE_DB2 = frame_db2(HERE / "voice-src.wav", gains=[(2.288, 9.950, -3.0), (2.35, 3.12, 7.4), (25.02, 27.80, -2.0)]) if __import__('os').environ.get('V3D') == '1' else []

_H = {}
def panel_h(panel):
    if panel not in _H:
        from PIL import Image
        _H[panel] = Image.open(IMG / f"{panel}.png").size[1]
    return _H[panel]

def view(panel, s, c):
    """translate (x, y) for transformOrigin 0 0 and scale s, the panel point c centred, clamped to the frame"""
    h = panel_h(panel); sc, ox, oy = fit(h)
    X, Y = c[0] * sc - ox, c[1] * sc - oy
    x = min(0, max(FW - FW * s, FW / 2 - s * X)); y = min(0, max(FH - FH * s, FH / 2 - s * Y))
    return round(x, 1), round(y, 1)

_USED = set()
def img(src, extra=""):
    if src in _USED and (IMG / f"{src}.png").exists():      # lint duplicate_media_discovery_risk: door-worry is drawn in O1 and O5
        return f'<div class="panel" style="position:absolute;inset:0;background:url(assets/img/{src}.png) center/cover no-repeat"{extra}></div>'
    _USED.add(src)
    if not (IMG / f"{src}.png").exists():
        return f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;display:flex;align-items:center;justify-content:center">MISSING {src}</div>'
    return f'<img class="panel" src="assets/img/{src}.png" alt=""{extra} />'

def mouths(pre, key, panel):
    name, (x, y, sz), ck, _, _ = MOUTH[key]
    if ck:                                                  # the face box moved by the crop
        cx, cy, w = CROP[ck]; f = 1440 / w; x, y, sz = (x - cx) * f, (y - cy) * f, sz * f
    s, ox, oy = fit(panel_h(panel)); L, T, S = x * s - ox, y * s - oy, sz * s
    return "".join(f'<img class="mouth" id="s7v9-{pre}m{k}" src="assets/img/mouths/{name}/mouth{k}.png" style="left:{L:.1f}px;top:{T:.1f}px;width:{S:.1f}px;height:{S:.1f}px;opacity:{1 if k == 0 else 0}" alt="" />' for k in range(4))

# ---- the clock (shot 1): P1 s8.html's own SVG (ticks, numerals, shadowed hands), hands set to 11:55
def clock_svg():
    src = (P1 / "video/compositions/s8.html").read_text()
    a = src.index('<div class="hdsp" style="width:1440px;height:2592px'); b = src.index("</svg>", a) + len("</svg>")
    svg = src[a:b] + "\n  </div>"
    svg = svg.replace("s8-", "s7-")
    svg = re.sub(r"<!-- hour hand: 11:05[^>]*-->", "<!-- hour hand: 11:55 = 357.5 degrees (visibly short of the 12); minute hand: 330 degrees (on the 11) -->", svg)
    svg = svg.replace("translate(801 840) rotate(332.5)", "translate(801 840) rotate(357.5)")
    svg = svg.replace("translate(801 840) rotate(30)", "translate(801 840) rotate(330)")
    assert "rotate(357.5)" in svg and "rotate(330)" in svg
    return svg
TICKS = [0.25, 1.10]                                      # the second hand's two steps (6 degrees each, from :20)

def build():
    shots = []
    for sid, panel, t0, t1, sc, c0, c1, mset, layers, cool, note in SHOTS:
        body = [img(panel)]
        if mset and MOUTH_OK[mset]: body.append(mouths(sid, mset, panel))          # base mouths UNDER every pose layer
        for k, (pose, a, b, lm) in enumerate(layers):
            inner = mouths(f"{sid}d{k}", lm, pose) if lm and MOUTH_OK[lm] else ""
            mask = ""
            if False and sid == "hg":   # (v8: the hug panels differ from press-v4 only in the face: face-only dissolves
                sc_, ox_, oy_ = fit(panel_h(pose)); fx, fy = sc_ * O2_FACE[0] - ox_, sc_ * O2_FACE[1] - oy_
                g = f"radial-gradient(ellipse 150px 190px at {fx:.0f}px {fy:.0f}px, #000 70%, transparent 100%)"
                mask = f"-webkit-mask-image:{g};mask-image:{g};"
            if sid in ("ws", "wo"):   # wo (2026-10-07 night): p2s7-door-down predates the fallen dome on door-worry: face-only swap keeps the floor. REVIEW-1 #9c: the dissolve to door-v4-open is FACE ONLY (the dupattas differ: double edge)
                fx, fy = fit(panel_h(pose))[0] * DFACE[0] - fit(panel_h(pose))[1], fit(panel_h(pose))[0] * DFACE[1] - fit(panel_h(pose))[2]
                g = f"radial-gradient(ellipse 125px 165px at {fx:.0f}px {fy - 20:.0f}px, #000 70%, transparent 100%)"
                mask = f"-webkit-mask-image:{g};mask-image:{g};"
            body.append(f'<div id="s7v9-{sid}d{k}" style="position:absolute;inset:0;opacity:0;{mask}">{img(pose)}{inner}</div>')
        if sid == "po":   # REVIEW-1 #4: her door is open: the same warm lamp spill as cv (from the right edge)
            body.append('<div class="glow" style="background:linear-gradient(270deg, rgba(255,170,95,.62) 0%, rgba(255,160,85,.30) 45%, rgba(255,150,80,.06) 85%)"></div>')
        if cool: body.append(f'<div class="cool" style="opacity:{cool}"></div>')
        body.append('<div class="vig"></div>')
        shots.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f}: {note} -->\n<div class="shot" id="s7v9-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s7v9-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")

    move, poses, flaps = [], [], []
    for sid, panel, t0, t1, (a, b), c0, c1, mset, layers, cool, note in SHOTS:
        xa, ya = view(panel, a, c0); xb, yb = view(panel, b, c1)
        move.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "0px 0px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: {xa}, y: {ya} }});')
        move.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {xb}, y: {yb}, duration: {t1 - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});')
        for k, (pose, da, db, lm) in enumerate(layers):
            if db - da < 1e-6: poses.append(f'  set0(P("{sid}d{k}"), {{ opacity: 0 }}); tl.set(P("{sid}d{k}"), {{ opacity: 1 }}, {da:.3f});')
            else: poses.append(f'  set0(P("{sid}d{k}"), {{ opacity: 0 }}); tl.to(P("{sid}d{k}"), {{ opacity: 1, duration: {db - da:.3f}, ease: "sine.inOut" }}, {da:.3f});')
            if lm and MOUTH_OK[lm]: flaps.append([f"{sid}d{k}", t0, flap_states(lm, t0, t1)])
        if mset and MOUTH_OK[mset]: flaps.append([sid, t0, flap_states(mset, t0, t1)])
    shots_js = [[s[0], s[2], s[3]] for s in SHOTS]

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s7/make_s7v9.py (edit there). v8: the card section (PLAN option B) from 27.00. v7: opening 0 to 4.60, then v5 from 8.90 through Ms/Me (holds inserted), grin before the take, ends on the palm. {DUR} s; S7 0.00 = the end of S5; the approved voice at {LEAD} s.
  // SAD / quiet: sine easing only, no pops, no stickers; hard cuts; pose changes are drawn panels (hard swaps, face-only dissolves).
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (all <= 1.10)
{chr(10).join(move)}


  // ---- drawn poses: hard swaps and face-only dissolves
{chr(10).join(poses)}

  // ---- lip flap: only the on-screen speaker, only on her or his own words; mouth0 otherwise
  const FLAPS = {json.dumps(flaps)};
  FLAPS.forEach(([s, t0, st]) => {{
    const el = [0, 1, 2, 3].map((k) => P(s + "m" + k));
    el.forEach((e, k) => set0(e, {{ opacity: k === 0 ? 1 : 0 }}));
    let prev = 0;
    st.forEach((v, f) => {{ if (v === prev) return; el.forEach((e, k) => tl.set(e, {{ opacity: k === v ? 1 : 0 }}, t0 + f / 30)); prev = v; }});
    el.forEach((e, k) => tl.set(e, {{ opacity: k === 0 ? 1 : 0 }}, t0 + st.length / 30));
  }});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s7v9-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
.mouth {{ position: absolute; display: block; }}
</style>
<div id="s7v9-root" data-composition-id="s7v9" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s7v9.html"
    out.write_text(html)
    (ROOT / "video/specs").mkdir(exist_ok=True); (ROOT / "video/specs/s7v9.json").write_text(json.dumps({"duration": DUR}) + "\n")
    print("wrote", out, len(html), "bytes;", sum(len(f[2]) for f in flaps), "flap frames")
    if ACTIVE_STANDINS: print("STAND-INS active:", ", ".join(f"{k} -> {v}" for k, v in ACTIVE_STANDINS.items()))

# ---- foley.txt (the cue format of s5/mix.sh: time file gain [src_start src_dur] [filter]); scene time (STORYBOARD-v3 SOUND LIST)
S7S = "video-p2/s7/sfx"
CLOCK_G, TICK_G = float(__import__("os").environ.get("CLOCK_G", "0.03")), 0.06
KNOCK_G = (0.085, 0.077)
KNOCK_BODY_G = (0.185, 0.167)     # sfx/knock-body.wav (peak -20 dBFS) -> -34.7 dBFS: 10 dB under the tap's measured peak (-24.7 at 0.085)
CLOCK_B, CLOCK_C = T(PC0), T(HG0)   # v8: the tick ON the cut to her POV of the card; true silence through it; back at -6 dB on the hug
CLOCK_A = round(CLOCK_B - int(CLOCK_B - (4.85 - TRIM - EXTRA)), 2)   # once a second from the hand-over, on CLOCK_B's grid (trim: the same ticks, -1.70)
CLOCK_UP = (T(6.10), T(9.10), 1.413)                  # review-3 #6: the last ticks +3 dB so their stop is felt
CARD_G = float(__import__("os").environ.get("CARD_G", "0.125"))   # once a second 4.35 .. 39.35 (that tick ON the cut), silence, back at -6 dB
FOLEY0 = [  # (time, file, gain, extra, note)   v5 scene time
    (HITS[0], "P1/media/sfx/knock.mp3", KNOCK_G[0], "", "KNOCK 1: knuckles on her door, on the hit frame (P1's knuckle knock)"),
    (HITS[0], f"{S7S}/knock-body.wav", KNOCK_BODY_G[0], "", "its wooden body (review-2 issue 8), same onset"),
    (HITS[1], "P1/media/sfx/knock.mp3", KNOCK_G[1], "", "KNOCK 2, a little softer"),
    (HITS[1], f"{S7S}/knock-body.wav", KNOCK_BODY_G[1], "", "its wooden body, 10 percent softer"),
    (4.03, "P1/media/sfx/swish-soft.mp3", 0.04, "0 0.15 1500", "the phone set face down on the pillow (soft cloth)"),
    (4.40, "P1/media/sfx/swish-soft.mp3", 0.05, "0 0.49 2500", "the dupatta pulled round her shoulders"),
    (5.05, "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.49 1200", "a breath in (no voice)"),
    (7.62, "video-p2/s3/sfx/latch-soft.wav", 6.3, "", "her door latch, heard from his side in the silence"),
    (7.72, "P1/media/sfx/door-creak.mp3", 0.03, "0 1.13 2000", "the door opens a hand's width: a very soft creak, low-passed"),
    (7.75, f"{S7S}/door-swing.wav", 1.0, "", "soft low air as it swings"),
    (27.40, "P1/media/sfx/paper-rustle.mp3", 0.03, "0 0.10 hp1200", "his thumb presses the card behind his back (under her laugh)"),
    (31.12, "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.15 600", "his slide on the tile as he steps up: one felt scuff"),
    (34.55, "P1/media/sfx/paper-fold-crease.mp3", CARD_G, "0 0.12 hp600", "the stiff card between their fingers (card stock, audible)"),
    (34.70, f"{S7S}/bangle.wav", 3.0, "", "her bangles, one touch as she takes it"),
    (43.07, "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.12 1500", "the card meets her chest (cloth)"),
    (43.07, "P1/media/sfx/paper-fold-crease.mp3", 0.03, "0 0.06", "and a hint of card"),
    (43.65, "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.12 800", "a swallow, felt (cloth band only)"),
    (45.40, f"{S7S}/bangle.wav", 3.0, "", "her bangles at the palm"),
    (48.70, "P1/media/sfx/paper-fold-crease.mp3", round(CARD_G * 0.6, 4), "0 0.12 hp600", "the card back into his hands, softer"),
]
S6S = "video-p2/s6/sfx"
FOLEY = [  # v6: the new opening (STORYBOARD s6s8 'S7 NEW OPENING' sound column), then v5's rows from d1 on, minus SHIFT
    (0.00, f"{S6S}/door-fling.wav", 2.2, "", "O1: the door thrown open (s7 door-swing sped up 1.6x) + a soft stopper thud at 0.12"),
    (0.30, "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.49 1200", "O1: her breath (the v5 dupatta breath recipe)"),
    (-1.0 if V3 else 1.60, "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.40 1200", "O2: a quiet breath as her eyes drop (REVIEW-1 #14: no 2.2 s of digital zero)"),
    (-1.0 if V3 else round(3.80 - TRIM, 2), "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.49 1000", "O5: her soft breath out (0.40 into ws)"),
] + [(Ms(t), f, g, ex, n) for t, f, g, ex, n in FOLEY0 if 8.90 - 1e-6 <= t < 30.30] + [   # v8: v5 rows up to the section, then the section's own
    (T(1.45), "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.15 600", "gv: his slide on the tile as he steps to arm's length"),
    (T(4.45), "P1/media/sfx/paper-fold-crease.mp3", CARD_G, "0 0.12 hp600", "tk: the stiff card between their fingers"),
    (T(4.60), f"{S7S}/bangle.wav", 3.0, "", "tk: her bangles as she takes it"),
    (T(HG0 + 0.05), "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.12 1500", "hg: the card meets her chest (cloth)"),
    (T(HG0 + 0.05), "P1/media/sfx/paper-fold-crease.mp3", 0.03, "0 0.06", "hg: a hint of card"),
    (T(HG0 + 1.10), "P1/media/sfx/swish-soft.mp3", 0.02, "0 0.40 1000", "hg: her breath out as her eyes close"),
]
def write_foley():
    L = ["# GENERATED by make_s7v9.py (edit FOLEY / CLOCK_G there). Part 2 S7 v9 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# The house is asleep: every sound small and real. No room tone, no fan, no creak but the door's, nothing on the card front or thumb.",
         f"# The hall clock: tick and tock at 0.25 and 1.10 (gain {TICK_G}); then once a second {CLOCK_A:.2f} to {CLOCK_B:.2f} (gain {CLOCK_G},",
         f"# low-passed 1.5 kHz; the {CLOCK_B:.2f} tick ON the cut to her recognition), THE ONE SILENCE to {CLOCK_C:.2f} (1.5 s), then -6 dB."]
    t, k = CLOCK_A, 0
    while t < DUR - 0.05:
        if t <= CLOCK_B + 1e-6 or t >= CLOCK_C - 1e-6:
            g = CLOCK_G if t <= CLOCK_B + 1e-6 else round(CLOCK_G / 2, 4)
            if CLOCK_UP[0] - 1e-6 <= t <= CLOCK_UP[1] + 1e-6: g = round(g * CLOCK_UP[2], 4)
            # the source's click starts 0.100 s into the 0.40 / 0.90 trims (measured): trimmed from 0.495 / 0.995 so it sounds ON the grid
            L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {g} {'0.495' if k % 2 == 0 else '0.995'} 0.205 1500")
        t = round(t + (1.5 if abs(t - CLOCK_B) < 1e-6 else 1.0), 2); k += 1
    for t, f, g, ex, note in FOLEY:
        if t < 0: continue   # (V3: her breaths before the line go with the shorter lead)
        L.append(f"# {note}"); L.append(f"{t:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley-v9.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    elif "--crops" in sys.argv: print(json.dumps(CROP))
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    elif "--ins" in sys.argv: print(" ".join(f"{a - 9.59:.3f}:{d}" for a, d, _ in INS))   # voice-src time : seconds
    else: build(); write_foley(); print("wrote foley-v9.txt;", " ".join(f"{s[0]}:{s[2]:.2f}" for s in SHOTS), "end", DUR)
