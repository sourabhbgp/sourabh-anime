# Generates video/compositions/s2.html (part 2, S2: his room, 11:10 pm, his own face; silent). Run from anywhere:
#   python3 video-p2/s2/make_s2.py
# Spec: video-p2/s2/STORYBOARD.md, fixes from REVIEW-r2.md (v3, 2026-10-05). Every shot time, panel, move, glow and
# overlay position lives in the tables below (panel px of the 1440 wide HD panel, converted to frame px by p2lib).
# Light layers and masks: video-p2/s2/make_masks.py (phone spill, glass mask). Art drop-ins (video/assets/img/p2/):
#   p2s2-reflect-guilty  first reflected face (falls back to p2s2-reflect)
#   p2s2-reflect-blink   4 frames between guilty and down (skipped if missing)
#   p2s2-door-look2      shot 4, he looks toward the door (falls back to p2s2-door-look)
# v3 structure (review fault 4: the monitor is drawn on the panels' own right edge in shots 1 and 2, no push under
# 1.10 brings it into clear frame): he presses the button in shot 2, and on the click we CUT to the glass, still lit
# pale blue, centred in frame; it dies 0.10 s later and his reflection appears in the black glass.
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
IMG = ROOT / "video/assets/img/p2"
sys.path.insert(0, str(HERE.parent))
from p2lib import fit, ell, glow, BASE_CSS

SID, DUR = "s2", 11.90                    # v5: + his inner voice (media/voice/s2/approved/thought.wav at VOICE_AT, mix.sh)
has = lambda n: (IMG / f"{n}.png").exists()

def ph(n):
    from struct import unpack
    with open(IMG / f"{n}.png", "rb") as f:
        f.read(16); w, h = unpack(">II", f.read(8))
    assert w == 1440, (n, w)
    return h

GUILTY = "p2s2-reflect-guilty" if has("p2s2-reflect-guilty") else "p2s2-reflect"
BLINK = "p2s2-reflect-blink" if has("p2s2-reflect-blink") else None
DOWN = "p2s2-reflect-down"
DOOR = "p2s2-door-look2" if has("p2s2-door-look2") else "p2s2-door-look"

# shots: id, panel, start, end
SWITCH_CUT = 1.92                          # cut to the glass on the click (button 1.80, its click reads at about 1.81)
SHOTS = [
    ("a", "p2s2-walk",   0.00, 1.40),      # he comes in mid-step (continues S1's walk), plants at 0.80, head down
    ("b", "p2s2-switch", 1.40, SWITCH_CUT),# bent at the desk, finger on the tower's button: the click at 1.80
    ("c", GUILTY,        SWITCH_CUT, 6.95),# the glass, still lit; it dies; his face; blink; eyes down; "Kya karoon... kuch samajh nahi aa raha."
    ("d", DOOR,          6.95, DUR),       # cut in the pause: he turns to the door over "Baarah bajne wale hain... Almari mein dekhta hoon"; the push carries us to the doorway (the next cut is the hall)
]
WALK_STEP, WALK_PLANT = "p2s2-walk-step", 0.80
DOOR_STEP, DOOR_STEP_AT = "p2s2-door-step", 11.15   # v6: after his last word (11.10) he steps toward the door (hard swap, room identical)   # mid-step pose first, the planted pose from 0.80 (the step sound there)
SCREEN_OFF, SWITCH_D = 2.02, 0.12          # the glass goes from pale blue to black (a switch, not a dissolve)
SPILL_D = 0.20                             # the screen's blue light on the desk and his hair dies over 0.2 s
DARKER = 0.08                              # exposure drop once the blue light is gone
BLINK_T = (3.85, 3.98)                     # guilty -> blink (4 frames) -> down; without blink art: hard swap at 3.85

MOVES = {"a": (1.03, 1.06), "b": (1.05, 1.08), "c": (1.03, 1.10), "d": (1.03, 1.10)}
GUTTER = {"a", "b", "c", "d"}              # slivers: walk R+B, switch R+B, reflect L+T, door-look L+T (measured)
# transform origin in PANEL px. a, b: about 130 px frame inside the right and bottom edges, so the push carries the
# white slivers out (an origin ON the edge would keep them) while the monitor stays where it is drawn; b's push lifts
# the desk up. c at the BOTTOM so the push lifts the face-down phone up out of the caption zone; d on the doorway.
ORIGIN = {"a": (1260, 2380), "b": (1260, 2380), "c": (780, 2606), "d": (800, 880)}   # d: the doorway beyond his turned head (door-look2)
DRIFT = {}

# monitor screen quads (shots a, b: the lit pale blue screen through media/art/screens/ masks)
SCREEN = {"p2s2-walk", "p2s2-switch"}
# the lit screen's blue light, screen blend, PANEL px (cx, cy, rx, ry, rgb, alpha, ring)
MON_GLOW = {
    "a": [(1340, 1160, 330, 520, "150,190,255", .30, False), (1250, 1420, 260, 140, "150,190,255", .22, False)],  # wall + desk by the monitor: "it is still on"
    "b": [(980, 1110, 230, 250, "150,190,255", .42, False), (1090, 1620, 170, 150, "150,190,255", .34, False),
          (1340, 1160, 330, 520, "150,190,255", .34, False)],
    "c": [(640, 1700, 620, 230, "150,190,255", .30, False), (110, 1500, 260, 420, "150,190,255", .26, False),
          (640, 980, 760, 640, "150,190,255", .12, False)],   # keyboard + desk, his hair and shoulder, the room
}
# ---- the black glass (review fault 2): the reflection drawn in the art is pulled to about 60 percent over #05070C,
# cooled, desaturated, softened 0.8 px; one faint diagonal sheen fixed to the panel; the eyes kept the brightest
GLASS_MASK = "p2s2-reflect-scr"
GLASS_FILTER = "blur(0.8px) saturate(.5) brightness(.92)"
GLASS_BLACK = .40                          # #05070C over the glass: reflection at about 60 percent
GLASS_COOL = .30                           # #4A5E92 colour blend inside the glass (lit by the hall light)
SHEEN = "linear-gradient(48deg, rgba(255,255,255,0) 52%, rgba(255,255,255,.035) 58%, rgba(255,255,255,.065) 63%, rgba(255,255,255,.035) 68%, rgba(255,255,255,0) 74%)"
# eye catch per pose (screen blend over the treated glass), PANEL px; measured on the art
EYES = {"p2s2-reflect": [(750, 980), (890, 1010)], "p2s2-reflect-guilty": [(750, 985), (890, 1010)],
        "p2s2-reflect-blink": [], DOWN: [(755, 1000), (885, 1030)]}   # blink: lids closed, no catch
EYE_GLINT = .16
# the face-down phone lights for a second: cool white spill on the desk (make_masks.py), brighter for 0.3 s, settles
PHONE_GLOW = [(4.60, 1.00, 0.15), (4.90, 0.70, 0.20), (5.45, 0.00, 0.40)]   # at, to opacity, over
STAMP = None                               # Sourabh 2026-10-05: no time stamps after S1 (was "11:10 pm")
STAMP_TOP, STAMP_LEFT = 1330, 80           # beside the face-down phone (review fault 5), not on the glass
STAMP_T = (4.60, 0.40, 7.00, 0.40)

def img(src, extra=""):
    return f'<img class="panel" src="assets/img/p2/{src}.png" alt=""{extra} />'

def masked(style, mask=GLASS_MASK):
    m = (f'-webkit-mask-image:url(assets/img/p2/{mask}.png);mask-image:url(assets/img/p2/{mask}.png);'
         '-webkit-mask-size:cover;mask-size:cover;-webkit-mask-position:center;mask-position:center')
    return f'<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;{style};{m}"></div>'

def glass_pose(src, h, vis, pid):
    # one reflected pose: the panel, its treated copy inside the glass (a background div, not a second <img>: hyperframes
    # lint duplicate_media_discovery_risk), the eye catch
    eyes = EYES.get(src, EYES["p2s2-reflect"])
    spots = [(x, y, 58, 30, "225,235,255", EYE_GLINT, False) for x, y in eyes]
    return (f'<div id="s2-{pid}" style="position:absolute;inset:0;opacity:{vis}">{img(src)}'
            + masked(f"background:url(assets/img/p2/{src}.png) center/cover no-repeat;filter:{GLASS_FILTER}")
            + f'<div class="glow" style="background:{glow(h, spots)}"></div></div>')

def build():
    shots = []
    for sid, panel, t0, t1 in SHOTS:
        h = ph(panel); body = []
        if sid == "a":
            body.append(img(panel))
            if has(WALK_STEP): body.append(img(WALK_STEP, ' id="s2-astep" style="opacity:1"'))
        elif sid == "c":
            body.append(glass_pose(panel, h, 1, "cg"))
            if BLINK: body.append(glass_pose(BLINK, h, 0, "cblink"))
            body.append(glass_pose(DOWN, h, 0, "cdown"))
            body.append(masked(f"background:#4A5E92;mix-blend-mode:color;opacity:{GLASS_COOL}"))
            body.append(masked(f"background:#05070C;opacity:{GLASS_BLACK}"))
            body.append(masked(f"background:{SHEEN}"))
            # the screen still lit at the cut: pale blue fill inside the glass, dies at SCREEN_OFF
            body.append(f'<div id="s2-clit" style="position:absolute;inset:0">'
                        + masked("background:radial-gradient(ellipse 62% 58% at 48% 44%, #9CB6E4 0%, #7E9BD0 55%, #5F7BB2 100%);opacity:.92")
                        + "</div>")
            body.append(img("p2s2-reflect-phoneglow", ' id="s2-cphone" style="opacity:0;mix-blend-mode:screen"'))
        else:
            body.append(img(panel))
            if sid == "d" and has(DOOR_STEP): body.append(img(DOOR_STEP, ' id="s2-dstep" style="opacity:0"'))
        if panel in SCREEN:   # the monitor: our blank pale blue glow through the screen mask
            s, ox, oy = fit(h)
            body.append(f'<div class="hdsp" style="width:1440px;height:{h}px;transform:translate({-ox:.2f}px,{-oy:.2f}px) scale({s:.6f})">'
                        f'<div class="mwrap" style="-webkit-mask-image:url(assets/img/p2/{panel}-scr.png);mask-image:url(assets/img/p2/{panel}-scr.png)">'
                        f'<div class="mfill"></div><div class="mnoise"></div></div></div>')
        if sid in MON_GLOW:
            body.append(f'<div class="glow" id="s2-{sid}mglow" style="background:{glow(h, MON_GLOW[sid])}"></div>')
        body.append('<div class="cool" style="opacity:.22"></div><div class="vig"></div>')
        if sid in ("c", "d"):
            body.append(f'<div class="dark" id="s2-{sid}dark" style="opacity:{0 if sid == "c" else DARKER}"></div>')
        shots.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s2-{sid}" style="opacity:{1 if sid == "a" else 0}"><div class="kb" id="s2-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")

    move_lines = []
    for sid, panel, t0, t1 in SHOTS:
        a, b = MOVES[sid]
        if sid in GUTTER: a = max(a, 1.03); b = max(b, a + 0.03)
        X, Y, _, _ = ell(ph(panel), *ORIGIN[sid], 0, 0); dx, dy = DRIFT.get(sid, (0, 0))
        move_lines.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "{X:.0f}px {Y:.0f}px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: 0, y: 0 }});')
        move_lines.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {dx}, y: {dy}, duration: {t1 - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});')
    shots_js = [[sid, t0, t1] for sid, _, t0, t1 in SHOTS]
    si, sd, so, sod = STAMP_T
    stamp_js = (f'''  // ---- time stamp (stage level, outside the push): in, a 4 px upward drift over its life, out
  set0(P("stamp"), {{ opacity: 0, y: 0 }});
  tl.to(P("stamp"), {{ opacity: 1, duration: {sd}, ease: "sine.inOut" }}, {si});
  tl.to(P("stamp"), {{ y: -4, duration: {so + sod - si:.2f}, ease: "none" }}, {si});
  tl.to(P("stamp"), {{ opacity: 0, duration: {sod}, ease: "sine.inOut" }}, {so});''' if STAMP else "")
    stamp_div = f'<div class="stamp" id="s2-stamp" style="top:{STAMP_TOP}px;opacity:0">{STAMP}</div>' if STAMP else ""
    phone_js = "\n".join(f'  tl.to(P("cphone"), {{ opacity: {o}, duration: {d}, ease: "sine.inOut" }}, {t});' for t, o, d in PHONE_GLOW)
    if BLINK:
        swap_js = (f'  set0(P("cblink"), {{ opacity: 0 }}); tl.set(P("cblink"), {{ opacity: 1 }}, {BLINK_T[0]}); tl.set(P("cblink"), {{ opacity: 0 }}, {BLINK_T[1]});\n'
                   f'  set0(P("cdown"), {{ opacity: 0 }}); tl.set(P("cdown"), {{ opacity: 1 }}, {BLINK_T[1]});')
    else:
        swap_js = f'  set0(P("cdown"), {{ opacity: 0 }}); tl.set(P("cdown"), {{ opacity: 1 }}, {BLINK_T[0]});'

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s2/make_s2.py (edit there). Silent scene, {DUR} s; S2 0.00 = reel S1 29.70 (v12; v11 43.10, v10 44.30, v9 53.20, v8 47.20, v7 49.20).
  // Sad mode: sine easing only, no pops; hard cuts between shots, hard pose swaps on the same push in c.
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (scale <= 1.10)
{chr(10).join(move_lines)}

  // ---- shot a: he arrives mid-step (S1 ends on his walk), the planted pose from {WALK_PLANT}
  const ds = P("dstep"); if (ds) {{ set0(ds, {{ opacity: 0 }}); tl.set(ds, {{ opacity: 1 }}, {DOOR_STEP_AT}); }}
  const st = P("astep"); if (st) {{ set0(st, {{ opacity: 1 }}); tl.set(st, {{ opacity: 0 }}, {WALK_PLANT}); }}

  // ---- shot c: the glass is still lit at the cut; at {SCREEN_OFF} it goes black, its blue light dies, the room drops darker
  set0(P("clit"), {{ opacity: 1 }}); set0(P("cmglow"), {{ opacity: 1 }}); set0(P("cdark"), {{ opacity: 0 }});
  tl.to(P("clit"), {{ opacity: 0, duration: {SWITCH_D}, ease: "sine.out" }}, {SCREEN_OFF});
  tl.to(P("cmglow"), {{ opacity: 0, duration: {SPILL_D}, ease: "sine.out" }}, {SCREEN_OFF});
  tl.to(P("cdark"), {{ opacity: {DARKER}, duration: {SPILL_D}, ease: "sine.out" }}, {SCREEN_OFF});

  // ---- shot c: he meets his own eyes, blinks, cannot hold it (drawn face edits, hard-swapped on the same push)
{swap_js}
  // the face-down phone lights for a second: cool light spills on the desk round it
  set0(P("cphone"), {{ opacity: 0 }});
{phone_js}

{stamp_js}
  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s2-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
[id="s2-stamp"] {{ left: {STAMP_LEFT}px; }}
</style>
<div id="s2-root" data-composition-id="s2" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
{stamp_div}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s2.html"
    out.write_text(html)
    print("wrote", out, len(html), "bytes;", "poses:", GUILTY, BLINK, DOWN, DOOR)

if __name__ == "__main__":
    build()
