# Generates video/compositions/s6.html and video-p2/s6/foley.txt (part 2, S6 NEW: the crash, from his side; STORY v7).
#   python3 video-p2/s6/make_s6.py [--dur | --line | --sync]
# Plan: video-p2/s6s8/STORYBOARD.md "S6 NEW" (art names as delivered: s6s8/make_art.py PANELS). Art goes into
# video/assets/img/p2 through s6s8/make_art.py (real art wins; a missing panel becomes a labelled placeholder).
# Change from the storyboard: the clang-to-line gap is the hook's (S1 v13 storyboard: clang 13.10, her line 14.70 =
# 1.60 s, decision 7), and her take L is 1.29 s of speech (not 1.8), so shot 9's sounds sit at the measured times and
# S6 is 9.20 s (storyboard 9.40).
# SAD / quiet mode, no stickers, no lip flap (her line is through a shut door). Nothing cut from a panel moves except
# the falling dome (a separate object sprite cut from p2s6-bump, over p2s6-open: the hook C spoon rig pattern).
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "s6s8"))
import scenelib as L
from p2lib import glow

SID = "s6"
# FILLER-CUT.md #10 to #12 (version five, FILLER=1): the desk shot dk dropped (tp opens S6), the knock hesitation kn 1.50 -> 1.10,
# the clang -> her line gap 1.60 -> 1.00 (fl 0.90 -> 0.60; lamp, steps, latch follow the line). 9.20 -> 7.20. FILLER=0 = draft11.
import os
FILLER = os.environ.get("FILLER") == "1"
OFS = 1.00 if FILLER else 0.0      # the dk shot
# V3D (2026-10-08, Sourabh): the hall walk (tp: he tiptoes toward camera with the covered plate) goes too: S5's last shot cuts
# straight to his fingers setting the plate down by her door (st); the tiptoe pads go with it
V3D = FILLER and os.environ.get('V3D') == '1'
if V3D: OFS = round(OFS + 1.30, 2)
KNC = 0.40 if FILLER else 0.0      # the knock hold
CLANG = round(5.50 - OFS - KNC, 2)                     # the dome hits the tiles (shot 8 cut); music stops dead here
GAP = 1.00 if FILLER else 1.60                       # clang -> her line onset, as the S1 v13 hook (14.70 - 13.10)
LINE_AT = round(CLANG + GAP, 2)            # 7.10: media/voice/s1x/approved/beta-kya-hua.wav (take L) speech 0.00 to 1.29
LINE_END = round(LINE_AT + 1.29, 2)        # 8.39
LAMP = round(LINE_END + 0.16, 2) # 8.55: her lamp clicks on; the line under her door turns warm
STEPS = round(LAMP + 0.15, 2)    # 8.70 and 8.88 (the two slaps are in one file, 0.18 s apart)
LATCH = round(STEPS + 0.35, 2)   # 9.05
DUR = round(LATCH + 0.15, 2)   # draft11 9.20 (latch 9.05 + 0.15)
BUMP = round(4.40 - OFS - KNC, 2)                      # REVIEW-1 #6: knock -> bump insert (was knock 2.90-4.10, E1 4.10-4.70, bump 4.70)

DOME = (920, 863)                # p2s6-dome-sprite.png px; drawn at 0.5625 (0.75 panel fit x 0.75 to sit on p2s6-open's plate)
DS = 0.5625; DW, DH = DOME[0] * DS, DOME[1] * DS
D0 = (255, 915)                  # sprite centre, frame px (kb space): half off the plate's near edge, tilted as in bump
FALL = (round(5.10 - OFS - KNC, 2), 0.40, -130, 1500, -25)   # at, duration, dx, dy (centre leaves the frame bottom), rotation (deg, up to 25)

SHOTS = [  # (sid, panel, t0, t1, (s0, s1), centre from, centre to [panel px], layers [(panel, t0, t1)], cool, note)
    # 2026-10-07 late night: the tiptoe shot RESTORED with the new art (he walks toward camera down the hall, both hands
    # under the plate, the card tucked at his hip): desk 1.00, tiptoe 1.30, set-down 0.60
    ("dk", "p2s6-desk",       0.00, 1.00, (1.00, 1.04), (750, 1150), (750, 1150), [], .06, "A1: at his desk, lifting her domed plate with both hands"),
    ("tp", "p2s6-tiptoe",     1.00, 2.30, (1.00, 1.04), (900, 1250), (900, 1250), [], .04, "A2: he tiptoes down the hall toward us, the plate in both hands, the card at his hip"),
    ("st", "p2s6-setdown2",   2.30, 2.90, (1.00, 1.04), (1000, 1100), (1000, 1100), [], .04, "A4 v2: INSERT his fingers under the plate rim set it down (cool night light, drawn)"),
    ("kn", "p2s6-knock",      2.90, BUMP, (1.00, 1.05), (950, 950), (950, 950), [], .04,
     "A3: fist raised, a breath, the hesitation (held)"),
    ("bp", "p2s6-bump",       BUMP, 5.10, (1.00, 1.04), (620, 1150), (620, 1150), [], .04, "B1: INSERT his arm catches the dome as he shifts the card; it tilts off the plate"),
    ("op", "p2s6-open",       5.10, CLANG, (1.00, 1.02), (680, 1340), (680, 1340), [], .04, "B2 + dome sprite: THE SLOW FALL past the chest edge"),
    ("fl", "p2s6-floor-dome", CLANG, 6.40, (1.02, 1.04), (850, 1450), (850, 1450), [], .04, "B3: CLANG, the dome upside down by his slides (whole-frame jolt)"),
    ("fz", "p2s6-freeze",     6.40, DUR, (1.00, 1.06), (900, 900), (900, 900), [], .04,
     "E2: FROZEN, eyes squeezed; her line through the door; lamp click, the door line warms; steps; latch"),
]
if FILLER:   # dk out; every row from tp moves -1.00, kn ends at BUMP; fl ends 0.60 after the clang
    _r = []
    for x in SHOTS:
        if x[0] == "dk" or (V3D and x[0] == "tp"): continue
        a, b = round(x[2] - OFS, 2), round(x[3] - OFS, 2)
        if x[0] == "kn": b = BUMP
        if x[0] in ("bp",): a, b = BUMP, round(FALL[0], 2)
        if x[0] == "op": a, b = round(FALL[0], 2), CLANG
        if x[0] == "fl": a, b = CLANG, round(CLANG + 0.60, 2)
        if x[0] == "fz": a, b = round(CLANG + 0.60, 2), DUR
        _r.append(x[:2] + (a, b) + x[4:])
    SHOTS = _r
    assert SHOTS[0][2] == 0 and all(abs(p[3] - q[2]) < 1e-6 for p, q in zip(SHOTS, SHOTS[1:])), SHOTS
# REVIEW-1 #12: the warm light on the VISIBLE floor at the chest's left foot (the door line itself is hidden by the chest)
WARM = [(1075, 1652, 46, 30, "255,170,90", .80, False), (1060, 1790, 110, 40, "255,170,90", .55, False),
        (990, 1810, 230, 70, "255,160,80", .25, False)]   # p2s6-freeze px

def extras():
    h = L.panel_h("p2s6-freeze")
    html = {
        "op": [f'<img class="sprite" id="s6-dome" src="assets/img/p2/p2s6-dome-sprite.png" alt="" '
               f'style="width:{DW:.0f}px;height:{DH:.0f}px;left:{D0[0] - DW / 2:.0f}px;top:{D0[1] - DH / 2:.0f}px;transform-origin:50% 50%" />'],
        # REVIEW-1 #3 is now in the art (p2s6-setdown2 is drawn in cool light): the code grade is gone
        "fz": [f'<div class="glow" id="s6-warm" style="opacity:0;background:{glow(h, WARM)}"></div>'],
    }
    at, d, dx, dy, rot = FALL
    js = f'''  // ---- the slow fall: the dome sprite only (an object falling, not part of a still warped); ease-in, up to 25 degrees
  set0(P("dome"), {{ x: 0, y: 0, rotation: 0 }});
  tl.to(P("dome"), {{ x: {dx}, y: {dy}, rotation: {rot}, duration: {d}, ease: "sine.in" }}, {at});
  // ---- the clang: whole-frame jolt, 3 frames (+6, -6, 0 px), the whole panel
  set0(P("flj"), {{ y: 0 }}); tl.set(P("flj"), {{ y: 6 }}, {CLANG}); tl.set(P("flj"), {{ y: -6 }}, {CLANG + 1 / 30:.3f}); tl.set(P("flj"), {{ y: 0 }}, {CLANG + 2 / 30:.3f});
  // ---- her lamp clicks on behind the door: the line under it crossfades blue -> warm (light only, no geometry)
  set0(P("warm"), {{ opacity: 0 }}); tl.to(P("warm"), {{ opacity: 1, duration: 0.20, ease: "sine.inOut" }}, {LAMP});'''
    return html, js

S6S = "video-p2/s6/sfx"; CL = "media/sfx/clang"
FOLEY = [  # (time, file, gain, extra, note)
    (0.20 - OFS, "P1/media/sfx/paper-rustle.mp3", 0.012, "0 0.22 hp800", "paper: the card shifted behind his back"),
    (0.60 - OFS, "video-p2/s9/sfx/spoon-clink.wav", 0.18, "0 0.15 2500", "plate lift: a soft steel touch"),
    (round(1.35 - OFS, 2), f"{CL}/step-slide.wav", 0.45, "", "slide pad (tiptoe), very low"),
    (round(1.90 - OFS, 2), f"{CL}/step-slide.wav", 0.40, "", "slide pad (tiptoe), very low"),
    (round(2.55 - OFS, 2), f"{CL}/spoon-tink-muffled.wav", 0.15, "", "the plate set down on the wood, soft (REVIEW-1 #9: 0.8 -> 0.15, it peaked near the clang)"),
    (round(3.10 - OFS, 2), "P1/media/sfx/swish-soft.mp3", 0.03, "0 0.49 1200", "his breath in (the S7 v5 breath recipe, no voice)"),
    (BUMP + 0.05, f"{S6S}/dome-scrape.wav", 1.0, "", "the dome's rim scrapes off the plate"),
    (CLANG, f"{S6S}/clang-near-s6.wav", 0.42, "", "CLANG: the hook's own render, beside him (unfiltered), the loudest sound. 1.0 -> 0.19 (-14.4 dB): at 1.0 the join's voice/foley gain (+16.2 dB) put it at +11 dBFS and the limiter took 12.6 dB off (one flat tone); now its peak is about -3 dBFS before the limiter, un-limited (video-p2/s6s8/gr_check.py). Review 2: +4 dB (0.19 -> 0.30) on clang-near-s6.wav (strike 3 dB down in the file), so the body is +4 dB, the strike +1 dB. Review 3 (still 2 LU under the hook): strike -6 dB in the file, 0.42: body +3 dB more, strike peak unchanged"),
    (LAMP, "video-p2/s3/sfx/torch-click.wav", 6.2, "0 0.12 1200", "her lamp switch, through the door (low-passed like her line; REVIEW-1 #12: 0.7 -> 6.2, about -28 dBFS)"),
    (STEPS, f"{CL}/footsteps-chappal-2.wav", 1.0, "", "two quick chappal steps inside her room"),
    (LATCH, f"{CL}/latch-soft.wav", 4.0, "", "her latch"),
]

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--line" in sys.argv: print(f"{LINE_AT:.2f}")
    elif "--clang" in sys.argv: print(f"{CLANG:.2f}")
    elif "--walk" in sys.argv: print(f"{max(0.90 - OFS, -0.10):.2f}")   # (V3D: he is already in the hall at the cut)   # he leaves his room (room.py: his room -> the hall)
    elif "--sync" in sys.argv: L.sync_render(SID, DUR, HERE / "mix.wav", HERE / "render")
    else:
        h, js = extras()
        L.build(SID, DUR, SHOTS, h, js, "S6 0.00 = the end of S5 v2 (hard cut from the finished-card close-up).")
        L.write_foley(HERE / "foley.txt", [r for r in FOLEY if r[0] >= 0], "make_s6.py; S6 scene time")   # (FILLER: the dk shot's paper and plate sounds go with it)
        print("shots:", " ".join(f"{s[0]}:{s[2]:.2f}" for s in SHOTS), "end", DUR, "| line", LINE_AT, "lamp", LAMP, "steps", STEPS, "latch", LATCH)
