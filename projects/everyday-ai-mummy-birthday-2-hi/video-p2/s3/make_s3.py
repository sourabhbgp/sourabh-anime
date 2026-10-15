# Generates video/compositions/s3.html AND video-p2/s3/foley.txt (part 2, S3: the hall almirah, in a hurry; silent).
#   python3 video-p2/s3/make_s3.py          (python3 make_s3.py --dur prints the scene length for the shell scripts)
# 2026-10-05 (Sourabh): no time stamp, no whisper (his inner voice ends S2). New start: he comes out into the hall in a
# HURRY, lost for a beat (looks left, looks right), his eyes land on the almirah, he goes straight to it, opens it
# quietly; the search in a hurry (inserts about 0.6 s, quicker push); the boxes and the pull keep their pace (the stop
# is the contrast). Every time comes from CUTS (durations); foley cue times are tied to the shots and written out here.
# Spec: video-p2/s3/STORYBOARD.md (art list in ../s2/STORYBOARD.md). Panel px of the 1440 wide HD panel, converted to
# frame px by p2lib. New art: copy the HD panel into video/assets/img/p2/ under its name, then set ORIGIN (and glows)
# for it; a missing base panel renders as a labelled dark card, a missing second pose is left out.
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import ell, glow, quad_frame, label_html, label_size, BASE_CSS

SID = "s3"
PANEL_H = {"p2s3-alm-palm": 2557, "p2s3-alm-open": 2557, "p2s3-torch": 2564, "p2s3-ins-cards": 2575,
           "p2s3-ins-paper": 2583, "p2s3-ins-bags": 2596, "p2s3-boxes": 2560, "p2s3-pull": 2560, "p2s3-take": 2601,
           "p2s3-door-ajar": 2606, "p2s3-door-closing": 2606, "p2s3-door-shut": 2606}   # new panels: read from the file
PLACEHOLDER = set()
IMG = ROOT / "video/assets/img/p2"

# (shot, base panel, duration, [(second drawn pose, swap time from the shot's start)]). Poses are hard swaps on the
# same push (dissolves ghosted: see-through doors and hands), never a warp of part of a still.
# v7 (2026-10-07, STORY v7): before the hall, he searches HIS OWN room in a hurry (under the bed, under the mattress,
# under the desk), then stands lost; then the hall and the almirah as v6. V=6 in the environment rebuilds v6 exactly.
import os
V7 = os.environ.get("V", "9") != "6"
V10 = os.environ.get("S3_HELD") == "1"   # S3 v10 "held" TEST (2026-10-08): S3_HELD=1 (the default stays v9; not V=: the join scripts use $V)
# v8 (2026-10-08, TRIM-10S, Sourabh approved): "sl" (lost in his room) and "l" (eyes land on the almirah) dropped: the desk
# search cuts straight to "k" (hurry to the almirah, hand on the handle); inserts "d" (gift paper) and "e" (bags) dropped,
# "c" (wedding cards) stays; their foley rows go with them. 14.40 -> 11.20. V=7 rebuilds v7 exactly.
# v9 (2026-10-08, version four): "h" (his door far down the hall, ajar / closing / shut) dropped with its latch foley: "g"
# (he takes his box) hard cuts to S4. 11.20 -> 9.80. V=8 rebuilds v8.
V8 = os.environ.get("V", "9") not in ("6", "7")
V9 = os.environ.get("V", "9") not in ("6", "7", "8")
DROP = ({"sl", "l", "d", "e"} if V8 else set()) | ({"h"} if V9 else set())
ROOM = [
    ("sb", "p2s3-search-bed",      1.00, []),   # on his knees, looking under his bed
    ("sm", "p2s3-search-mattress", 1.00, []),   # lifts the mattress corner, looks under it
    ("sd", "p2s3-search-desk",     1.00, []),   # crouched, under his desk, a drawer pulled
    ("sl", "p2s3-search-lost",     1.20, []),   # stands in the middle of his room, lost
] if V7 else []
CUTS = ROOM + [
    ("l", "p2s3-see-alm", 0.80, []) if V7 else   # v7: the hall is just "his eyes land on the almirah" (he was already lost in his room)
    ("l", "p2s3-lost-left", 1.80, [("p2s3-lost-right", 0.55), ("p2s3-see-alm", 1.15)]),  # out in the hall, lost: one way, the other, eyes land on the almirah
    ("k", "p2s3-hurry",     0.90, []),                          # straight to it
    ("a", "p2s3-alm-open",  1.40, []),   # hard cut from hurry (hand on the handle): the door already easing open, eyes on her door
                                         # (alm-palm dropped 2026-10-05: palm on the closed door after hurry was a backstep; 0.6 s trimmed)
    ("b", "p2s3-torch",     0.90, []),                          # torch on, pushing things aside
    ("c", "p2s3-ins-cards", 0.60, []),                          # insert: wedding cards
    ("d", "p2s3-ins-paper", 0.60, []),                          # insert: gift paper ironed flat
    ("e", "p2s3-ins-bags",  0.60, []),                          # insert: polythene triangles
    ("f", "p2s3-boxes",     1.80, [("p2s3-pull", 1.10)]),       # the two boxes, "Neha" and "Sourabh"; he stops; pulls HIS out
    ("g", "p2s3-take",      1.20, []),                          # he takes his box, Neha's stays
    ("h", "p2s3-door-ajar", 1.40, [("p2s3-door-closing", 0.45), ("p2s3-door-shut", 0.75)]),  # ajar, closing, shut on the latch; hard cut to S4
]
CUTS = [r for r in CUTS if r[0] not in DROP]
# v10 "held" (2026-10-08, Sourabh's test: part 1 held one frame longer with a slow push, the sound carrying it; part 2 cuts
# every 1.2 s). Four held shots, one slow continuous push each, no pose swap except f's pull (the same framing):
# his room search (sm, the mattress: his face readable), the almirah door easing open (a), the wedding cards (c: S5's
# "Shaadi card ka safed hissa lo" needs them seen), the two boxes and his pull (f), hard cut to S4 (his box on his rug).
if V10:
    FILLER = __import__("os").environ.get("FILLER") == "1"   # FILLER-CUT.md #1 to #4 (2026-10-08, version five): sm 2.00 -> 1.30, a 2.00 -> 1.50, c 1.40 -> 1.00, f 2.20 -> 1.80 (pull 1.30 -> 0.95)
    CUTS = [("sm", "p2s3-search-mattress", 1.30 if FILLER else 2.00, []), ("a", "p2s3-alm-open", 1.50 if FILLER else 2.00, []), ("c", "p2s3-ins-cards", 1.00 if FILLER else 1.40, []),
            ("f", "p2s3-boxes", 1.80 if FILLER else 2.20, [("p2s3-pull", 0.95 if FILLER else 1.30)])]
    # SINGLE (2026-10-08, Sourabh): one drawing per shot; the wedding-cards insert out, the take (g: he stands with his box,
    # the phone torch on, leaving with it) back: mattress -> almirah -> the two boxes (no pull swap) -> take -> S4
    if __import__("os").environ.get("SINGLE") == "1":
        CUTS = [CUTS[0], CUTS[1], ("f", "p2s3-boxes", 1.40, []), ("g", "p2s3-take", 1.60, [])]
SHOTS, SECOND, START = [], {}, {}
_t = 0.0
for sid, panel, d, poses in CUTS:
    SHOTS.append((sid, panel, round(_t, 2), round(_t + d, 2))); START[sid] = round(_t, 2)
    if poses: SECOND[sid] = [(p_, round(_t + o, 2)) for p_, o in poses]
    _t += d
DUR = round(_t, 2)
# pose panels redrawn a few px off the base (and different heights, so a different cover crop): a whole-panel
# translate/scale that lands the background on the base pose's (frame px, measured on wall, ceiling and floor: lost-right
# err 6.9 -> 4.1, see-alm 5.4 -> 3.6; the rest is redraw). Whole panel, never part of it.
POSE_XFORM = {"p2s3-lost-right": (-8, -1, 1.001), "p2s3-see-alm": (0, 13, 1.0)}
LIGHT_OUT = 0.50                           # h: warm to cool under his door after the swap

MOVES = {"sb": (1.00, 1.05), "sm": (1.00, 1.05), "sd": (1.00, 1.05), "sl": (1.00, 1.04), "l": (1.00, 1.04), "k": (1.00, 1.05), "a": (1.00, 1.06), "b": (1.00, 1.05), "c": (1.00, 1.06), "d": (1.00, 1.06), "e": (1.00, 1.06),
         "f": (1.00, 1.06), "g": (1.00, 1.04), "h": (1.04, 1.10)}   # h: closer on his door (review: too small)
GUTTER = {"sb", "sm", "sd", "sl", "l", "k", "a", "b", "c", "d", "e", "f", "g", "h"}   # l, k: 3 to 4 px white slivers on two edges (measured)   # slivers: ART-MAP list plus torch R, paper R, bags L (measured on the render)
# transform origin in PANEL px: a between him and her door, b the beam on the shelf, f on the Sourabh slip's right
# corner (the art draws that slip out to frame x 973, past the 940 safe line, and the panel's full width is already in
# frame, so no crop can pull it in; an origin on that corner keeps the push from carrying it any further right),
# h his door far down the hall
ORIGIN = {"sb": (560, 1400), "sm": (420, 880), "sd": (740, 1260), "sl": (500, 740),   # v7 room shots: his face (measured on the panels)
          "l": (760, 1050), "k": (1060, 950), "a": (950, 1150),   # l between him and the almirah; k his face at the almirah
           "b": (1120, 1350), "c": (720, 1290), "d": (720, 1290), "e": (720, 1300),
          "f": (1298, 1615), "g": (900, 1150), "h": (703, 1000)}
DRIFT = {"c": (0, -8), "d": (12, 0), "e": (-10, 0), "g": (8, 0)}   # frame px: the hand's direction (cards up, paper right, bags left); g toward her door
EASE = {} if V10 else {"sb": "sine.out", "sm": "sine.out", "sd": "sine.out", "c": "sine.out", "d": "sine.out", "e": "sine.out", "b": "sine.out", "k": "sine.out"}   # the hurried shots start quick (no overshoot); rest sine.inOut
# review r2 fault 3: the bottom shelf (the two boxes, blank slips) out of the torch beam in the inserts, so the find
# is a surprise: a dark gradient inside the push (it rides the picture). (frame y where it starts, y where it is full)
if V10: MOVES.update({"sm": (1.03, 1.09), "a": (1.03, 1.09), "c": (1.03, 1.08), "f": (1.03, 1.09)})   # v10: one slow push each (max 1.10)
SHELF_DARK = {"c": (1420, 1545), "d": (1390, 1490), "e": (1450, 1610)}

# light lines (screen-blend glows, steady): her door's warm line (shots a and h), his door's cool line (h, shut pose,
# fades up after the swap). PANEL px ellipses (cx, cy, rx, ry, rgb, alpha, ring)
HER_LINE = {"l": [(1230, 1760, 110, 70, "255,190,120", .40, False)], "k": [(1330, 1730, 110, 70, "255,190,120", .40, False)],
            "a": [(1235, 1810, 110, 70, "255,190,120", .40, False)],          # the diagonal line drawn at her door
            "h": [(1290, 2150, 110, 250, "255,190,120", .40, False)]}
HIS_LINE = [(703, 1272, 85, 12, "170,200,255", .60, False)]           # under his far door (shut pose)
# shot h: his door area lifted (a brightness copy of the panel through a soft radial mask: light, not a warp)
DOOR_LIFT = (703, 950, 330, 560, 1.45)     # centre, radii (PANEL px), CSS brightness at the centre
HIS_WARM = (703, 1275, 92, 6)              # the ajar pose's warm line (centre, half width, half height, PANEL px), painted
                                           # over the cool line at the swap and faded out: the light going out

# blank paper slips on the box lids, PANEL px [TL, TR, BR, BL], the slight natural tilt (-3 and +2 deg) included.
# None = no label (shot g: only if a slip is over about 30 px and readable in the art)
SLIPS = {
    "f": [("Neha", [(540, 1445), (820, 1495), (740, 1600), (448, 1540)]),
          ("Sourabh", [(1018, 1548), (1298, 1615), (1240, 1730), (938, 1655)])],
    "g": None,   # the art: his box's slip is hidden against his chest and Neha's on the shelf is about 30 frame px: no text
}
# labels on a second pose, by panel (the same font size as the base pose: same hand, same pen). p2s3-pull: MEASURE the
# slips on the panel (his box is drawn pulled forward, so its slip has moved); None = copy the base pose's quads
POSE_SLIPS = {"p2s3-pull": [("Neha", [(538, 1446), (820, 1497), (740, 1596), (448, 1539)]),
                           ("Sourabh", [(936, 1690), (1279, 1769), (1202, 1902), (846, 1806)])]}   # his slip drawn forward

def img(src, extra=""):
    if not present(src):   # art not in yet: a labelled dark card so the timing can be checked
        return (f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;'
                f'display:flex;align-items:center;justify-content:center">MISSING {src}</div>')
    return f'<img class="panel" src="assets/img/p2/{src}.png" alt=""{extra} />'

def present(panel):
    return (IMG / f"{panel}.png").exists()

def panel_h(panel):
    if panel not in PANEL_H:
        try:
            from PIL import Image
            PANEL_H[panel] = Image.open(IMG / f"{panel}.png").size[1]
        except Exception:
            PANEL_H[panel] = 2560
    return PANEL_H[panel]

def build():
    shots, notes = [], []
    poses = {sid: [(p_, t) for p_, t in v if present(p_)] for sid, v in SECOND.items()}
    for sid, v in SECOND.items():
        for p_, _ in v:
            if not present(p_): notes.append(f"MISSING ART {p_}.png: pose left out of shot {sid}")
    for sid, panel, t0, t1 in SHOTS:
        h = panel_h(panel); body = [img(panel)]
        if sid == "b":   # the far door's warm line painted out (her lit door is beside the almirah): make_masks.py
            body.append(img("p2s3-torch-noline"))
        if sid == "h":
            cx, cy, rx, ry, br = DOOR_LIFT; X, Y, RX, RY = ell(h, cx, cy, rx, ry)
            mk = f"radial-gradient(ellipse {RX:.0f}px {RY:.0f}px at {X:.0f}px {Y:.0f}px, #000 0%, rgba(0,0,0,.6) 45%, rgba(0,0,0,0) 100%)"
            lift = lambda p_: img(p_, f' style="filter:brightness({br});-webkit-mask-image:{mk};mask-image:{mk}"')
            body.append(lift(panel))
        fs = None
        if SLIPS.get(sid):
            words = [w for w, _ in SLIPS[sid]]; quads = [quad_frame(h, q) for _, q in SLIPS[sid]]
            fs, n = label_size(quads, words); notes += [f"shot {sid} " + x for x in n]
            for (w, _), q in zip(SLIPS[sid], quads):
                body.append(label_html(SID, f"{sid}-{w.lower()}", w, q, fs))
        for k, (two, _) in enumerate(poses.get(sid, [])):
            xf = POSE_XFORM.get(two)
            inner = (img(two, f' style="transform-origin:0 0;transform:translate({xf[0]}px,{xf[1]}px) scale({xf[2]})"') if xf else img(two)) + (lift(two) if sid == "h" else "")
            if two in POSE_SLIPS and fs is not None:
                for w, q in (POSE_SLIPS[two] or SLIPS[sid]):
                    inner += label_html(SID, f"{sid}{k}-{w.lower()}", w, quad_frame(panel_h(two), q), fs)
            body.append(f'<div id="s3-{sid}two{k or ''}" style="position:absolute;inset:0;opacity:0">{inner}</div>')
        if sid in SHELF_DARK:
            y0, y1 = SHELF_DARK[sid]
            body.append(f'<div style="position:absolute;inset:0;background:linear-gradient(180deg, rgba(4,5,12,0) {y0}px, '
                        f'rgba(4,5,12,.62) {(y0 + y1) / 2:.0f}px, rgba(4,5,12,.95) {y1}px, rgba(4,5,12,.97) 1920px)"></div>')
        if sid in HER_LINE:
            body.append(f'<div class="glow" style="background:{glow(h, HER_LINE[sid])}"></div>')
        if sid == "h":
            body.append(f'<div class="glow" id="s3-hcool" style="opacity:0;background:{glow(h, HIS_LINE)}"></div>')
            X, Y, RX, RY = ell(h, *HIS_WARM)
            body.append(f'<div id="s3-hwarm" style="position:absolute;opacity:0;left:{X - RX:.0f}px;top:{Y - RY:.0f}px;width:{2 * RX:.0f}px;height:{2 * RY:.0f}px;filter:blur(1.5px);'
                        f'background:linear-gradient(90deg, rgba(255,172,72,0) 0%, rgba(255,172,72,.95) 12%, rgba(255,180,80,1) 50%, rgba(255,172,72,.95) 88%, rgba(255,172,72,0) 100%);'
                        f'box-shadow:0 -6px 16px rgba(255,170,80,.35)"></div>')
        body.append('<div class="cool" style="opacity:.22"></div><div class="vig"></div>')
        ph = " PLACEHOLDER" if panel in PLACEHOLDER else ""
        shots.append(f'<!-- {sid}: {panel}{ph} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s3-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s3-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")

    move_lines = []
    for sid, panel, t0, t1 in SHOTS:
        a, b = MOVES[sid]
        if sid in GUTTER: a = max(a, 1.03); b = max(b, a + 0.03)
        X, Y, _, _ = ell(panel_h(panel), *ORIGIN[sid], 0, 0); dx, dy = DRIFT.get(sid, (0, 0))
        move_lines.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "{X:.0f}px {Y:.0f}px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: 0, y: 0 }});')
        move_lines.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {dx}, y: {dy}, duration: {t1 - t0:.2f}, ease: "{EASE.get(sid, 'sine.inOut')}" }}, {t0:.2f});')
    dis_lines = []
    for sid, pl in poses.items():
        for k, (_, ts) in enumerate(pl):
            n = f"{sid}two{k or ''}"
            dis_lines.append(f'  set0(P("{n}"), {{ opacity: 0 }}); tl.set(P("{n}"), {{ opacity: 1 }}, {ts});')
    shots_js = [[sid, t0, t1] for sid, _, t0, t1 in SHOTS]
    _, h0 = SECOND["h"][0] if "h" in SECOND else (None, 0.0); h1 = (SECOND["h"][-1][1] + LIGHT_OUT) if "h" in SECOND else 0.0   # the light goes out from the closing pose (9.75) to past the latch: no warm flash back at the shut swap

    HJS = (f'''  // the light under his door goes out: warm held at the swap, fading as the cool line comes up
  set0(P("hcool"), {{ opacity: 0 }}); tl.to(P("hcool"), {{ opacity: 1, duration: {h1 - h0:.2f}, ease: "sine.inOut" }}, {h0});
  set0(P("hwarm"), {{ opacity: 0 }}); tl.set(P("hwarm"), {{ opacity: 1 }}, {h0});
  tl.to(P("hwarm"), {{ opacity: 0, duration: {h1 - h0:.2f}, ease: "sine.inOut" }}, {h0});
''') if "h" in SECOND else ""
    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s3/make_s3.py (edit there). Silent scene, {DUR} s; S3 0.00 = reel S1 37.90.
  // Sad mode: sine easing only, no pops; hard cuts, hard pose swaps (l: lost left, right, sees the almirah; k: to it;
  // a: palm, open; inserts in a hurry; f: boxes, pull; take; h: door ajar, closing, shut on the latch).
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (scale <= 1.10); the second pose rides the same push
{chr(10).join(move_lines)}

  // ---- two drawn poses, hard-swapped on the same push (never a warp of part of a still)
{chr(10).join(dis_lines)}
{HJS}
  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s3-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
</style>
<div id="s3-root" data-composition-id="s3" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s3.html"
    out.write_text(html)
    print("wrote", out, len(html), "bytes")
    for n in notes: print("  label", n)

# ---- foley.txt (mix_silent.sh format: time file gain [src_start src_dur] [filter]), cue times from the shots
CLOCK_G = 0.0105
FOLEY = ([  # v7 room search (quick, quiet: Mummy is awake): Kenney CC0 cloth, our synth thump and breath, Commons PD drawer
    ("sb", 0.06, "P1/media/sfx/make/kenney/kenney_rpg-audio/Audio/cloth3.ogg", 0.025, "", "bed sheet lifted (cloth3, -29)"),
    ("sb", 0.50, "video-p2/s3/sfx/breath-hurry.wav", 1.4, "", "his quick breath under the bed (-32)"),
    ("sm", 0.55, "video-p2/s3/sfx/mattress-thump.wav", 1.35, "", "mattress corner dropped back (-28)"),
    ("sd", 0.10, "P1/media/sfx/drawer-open.mp3", 0.03, "0 0.60 lp2500", "desk drawer pulled (-29)"),
    ("sl", 0.25, "video-p2/s3/sfx/breath-lost.wav", 1.3, "", "his breath out, lost (-31)"),
] if V7 else []) + [  # (shot, offset from its start or None for absolute, file, gain, extra, note)
    ("b", -0.06, "video-p2/s3/sfx/torch-click.wav", 0.8, "", "phone torch on, 2 frames BEFORE the cut to the lit torch (-32 dBFS)"),
    ("c", 0.08, "P1/media/sfx/paper-rustle.mp3", 0.022, "0 0.30 hp500", "wedding cards riffle (-29)"),
    ("d", 0.08, "P1/media/sfx/paper-fold-crease.mp3", 0.028, "0 0.25", "gift paper slide (-29.5)"),
    ("e", 0.08, "video-p2/s3/sfx/poly-crinkle.wav", 1.0, "", "polythene crinkle (-29)"),
    ("f", 1.15, "video-p2/s3/sfx/box-slide.wav", 0.8, "", "his box slides out on the pull (-30)"),
    ("g", 0.35, "P1/media/sfx/paper-rustle.mp3", 0.016, "0 0.30 lp3000", "the loose things settle on the lid (-29)"),
    ("h", 0.75, "video-p2/s3/sfx/latch-soft.wav", 1.0, "", "his door's latch on the shut pose, held: almost no sound (-37)"),
]
if V10:   # v10: the sound carries the held shots (all our own / free files already in the project; no ElevenLabs)
    FOLEY = [
        ("sm", 0.08, "P1/media/sfx/make/kenney/kenney_rpg-audio/Audio/cloth3.ogg", 0.025, "", "the bed sheet / mattress corner lifted (Kenney CC0 cloth3)"),
        ("sm", 0.45, "video-p2/s3/sfx/breath-hurry.wav", 1.4, "", "his quick breath as he looks under it (synth)"),
        ("sm", 1.00 if FILLER else 1.55, "video-p2/s3/sfx/mattress-thump.wav", 1.35, "", "the corner dropped back (synth)"),
        ("a", 0.10, "video-p2/s3/sfx/latch-soft.wav", 3.0, "", "the almirah door released, held quiet (synth latch)"),
        ("a", 0.25, "P1/media/sfx/door-creak.mp3", 0.02, "0 1.13 1500", "the door easing open: a very soft low creak (S7's door recipe, quieter)"),
        ("a", 0.90 if FILLER else 1.10, "video-p2/s3/sfx/breath-lost.wav", 1.3, "", "his breath out, eyes on her door (synth)"),
        ("c", 0.10, "P1/media/sfx/paper-rustle.mp3", 0.022, "0 0.30 hp500", "wedding cards riffle"),
        ("f", 1.00 if FILLER else 1.35, "video-p2/s3/sfx/box-slide.wav", 0.8, "", "his box slides out on the pull"),
    ]
    if __import__("os").environ.get("SINGLE") == "1":   # no pull on screen: the box comes off the shelf on the cut to the take
        FOLEY = [r for r in FOLEY if r[0] not in ("c", "f")] + [
            ("g", 0.00, "video-p2/s3/sfx/box-slide.wav", 0.6, "", "his box off the shelf, on the cut (the slide, softer)"),
            ("g", 0.35, "P1/media/sfx/paper-rustle.mp3", 0.016, "0 0.30 lp3000", "the loose things settle on the lid"),
            ("g", 0.70, "media/sfx/clang/step-slide.wav", 0.35, "", "a soft slide step, carrying it (S6's tiptoe pad, lower)"),
            ("g", 1.25, "media/sfx/clang/step-slide.wav", 0.30, "", "and another"),
        ]
def write_foley():
    L = ["# GENERATED by make_s3.py (edit FOLEY / CLOCK_G there). Part 2 S3 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# Levels are peaks measured on mix-nomusic.wav (review r2 fault 5). No footsteps (slides on tile would be loud), no",
         "# handle or squeak (Sourabh 2026-10-05: they broke the flow), no room tone. The music bed (music.py) runs under it all.",
         f"# Hall clock on S2's grid (x.25 trims sound on x.35), tick and tock alternating, gain {CLOCK_G} (just audible over the bed)"]
    t = 0.25; n = 0
    while t < DUR - 0.05:
        L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {CLOCK_G} {'0.40' if n % 2 == 0 else '0.90'} 0.30"); t = round(t + 1, 2); n += 1
    for sid, o, f, g, ex, note in FOLEY:
        if sid in DROP: continue   # v8: the dropped shots' sounds go with them
        L.append(f"# {note}"); L.append(f"{START[sid] + o:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--hall" in sys.argv: print(f"{START[next(k for k in ('l', 'k', 'a') if k in START)]:.2f}")   # the first hall shot (sound-v3/room.py)
    else: build(); write_foley(); print("wrote foley.txt;", " ".join(f"{s_}:{a_:.2f}" for s_, _, a_, _ in SHOTS), "end", DUR)
