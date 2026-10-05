# Generates video/compositions/s4.html AND video-p2/s4/foley.txt (part 2, S4: the box, in his room; silent).
#   python3 video-p2/s4/make_s4.py          (python3 make_s4.py --dur prints the scene length for the shell scripts)
# Spec: video-p2/s4/STORYBOARD.md (8 shots, 16.20 s). Sad mode: sine easing only, no pops, no stickers, no stamp.
# Every time comes from CUTS (durations); foley cue times are tied to the shots. The text on her slips, the photo
# composite and the card's lettering are baked into the panels by make_art.py (multiply onto the drawn paper), so they
# ride every push and every dissolve as part of the picture. Panel px of the 1440 wide HD panel, converted by p2lib.
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import ell, glow, BASE_CSS

SID = "s4"
IMG = ROOT / "video/assets/img/p2"

# (shot, base panel, duration, [(second pose, offset from the shot's start, kind, length)]). kind: "dis" a dissolve
# (the pose fades in over `length`; kept to 0.15 s: the 0.4 and 0.5 s storyboard dissolves showed two see-through
# hands and a doubled card mid-way, review of s4-v1 draft, so the change reads as a quick smear, centred on the old midpoint), "swap" a hard swap, "blink" on for `length` then off. Never a warp of part of a still.
CUTS = [
    ("u", "p2s4-untie",     1.80, []),                                              # unties the string, lifts the lid
    ("b", "p2s4-ins-box",   2.40, [("p2s4-ins-elephant", 1.30, "dis", 0.15)]),      # the boat ("Class 1"), then the elephant ("Class 3")
    ("p", "p2s4-ins-photo", 1.90, []),                                              # the photo (S1's lock screen); the card in its sleeve below
    ("s", "p2s4-ins-photo", 1.30, []),                                              # v2: close insert of the same panel on her slip
                                                                                    # "Sourabh ka pehla card, Class 2" (Claude: it must read)
    ("c", "p2s4-ins-card",  1.80, []),                                              # he opens it: HOLD 1.0 on the words
    ("f", "p2s4-face2",     4.00, [("p2s4-face-blink2", 1.30, "blink", 0.133),      # his face, deep emotion: HOLD 2.5 (eyes squeezed shut once)
                                   ("p2s4-face-mouth2", 2.05, "dis", 0.15)]),       # the back of his hand to his mouth, held 1.8 s
                                   # (v4, Sourabh: the chest hug with his own photo read wrong: removed)
    ("i", "p2s4-idea2",     1.60, [("p2s4-idea-set2", 0.90, "swap", 0)]),            # eyes on the pile; the idea arrives
    ("g", "p2s4-ins-glue",  1.20, [("p2s4-ins-glue-crack", 0.65, "swap", 0)]),      # the dried glue stick snaps
    ("ph", "p2s4-phone2",   1.00, []),                                              # phone to silent, brightness down
]
SHOTS, POSES, START = [], {}, {}
_t = 0.0
for sid, panel, d, poses in CUTS:
    SHOTS.append((sid, panel, round(_t, 2), round(_t + d, 2))); START[sid] = round(_t, 2)
    if poses: POSES[sid] = [(p_, round(_t + o, 3), k, ln) for p_, o, k, ln in poses]
    _t += d
DUR = round(_t, 2)

MOVES = {"u": (1.00, 1.04), "b": (1.00, 1.05), "p": (1.00, 1.04), "s": (1.62, 1.68), "c": (1.00, 1.03), "f": (1.00, 1.06),
         "i": (1.00, 1.04), "g": (1.00, 1.03), "ph": (1.00, 1.03)}
GUTTER = {"u", "f", "i", "ph"}     # the four HIM panels: 3 to 4 px white slivers (ART-MAP): start at 1.03
# transform origin in PANEL px: u the box, b between the two slips, p the photo's face, c the words, f his face,
# i between him and the pile, g the glue stick, ph the phone
ORIGIN = {"u": (720, 1800), "b": (690, 1390), "p": (726, 735), "s": (733, 1272), "c": (720, 1010), "f": (710, 1110),
          "i": (900, 1300), "g": (560, 1000), "ph": (790, 1250)}
DRIFT = {"i": (-22, 0)}            # frame px over the shot: the push goes where he looks (the pile, at his right)
# shot p: in the last 0.8 s the eye is led down toward the sleeve slip (the whole panel eases 24 frame px up), then the
# cut-in to shot s, the slip close (an insert: no character, so its scale is exempt from the 1.10 framing cap)
P_LEAD = (0.8, -24)
COOL = {"u": .22, "f": .22, "i": .22, "ph": .22, "b": .14, "p": .12, "s": .12, "c": .12, "g": .14}   # S2's room grade; the
                                   # inserts a little warmer (the photo and the card are the warmest things in S4)
# light lines: his shut door's cool line (u, i), screen-blend glows (cx, cy, rx, ry, rgb, alpha, ring), PANEL px
DOOR_LINE = {"u": [(861, 1106, 70, 14, "170,200,255", .45, False)], "i": [(843, 945, 70, 14, "170,200,255", .45, False)]}
# shot ph: the phone screen faces him: a soft cool-white glow on his face, chin and thumb; down 60 percent at 15.55
SCREEN = [(720, 1110, 190, 210, "190,215,255", .22, False), (790, 1300, 130, 120, "190,215,255", .28, False)]
INSERT_CLOSE = {"s"}
DIM_AT, DIM_LEN, DIM_TO = 0.35, 0.30, 0.40

def img(src, extra=""):
    if not (IMG / f"{src}.png").exists():
        return (f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;'
                f'display:flex;align-items:center;justify-content:center">MISSING {src}</div>')
    return f'<img class="panel" src="assets/img/p2/{src}.png" alt=""{extra} />'

_H = {}
def panel_h(panel):
    if panel not in _H:
        from PIL import Image
        _H[panel] = Image.open(IMG / f"{panel}.png").size[1]
    return _H[panel]

def build():
    shots = []
    for sid, panel, t0, t1 in SHOTS:
        h = panel_h(panel); body = [img(panel)]
        for k, (two, *_r) in enumerate(POSES.get(sid, [])):
            body.append(f'<div id="s4-{sid}two{k}" style="position:absolute;inset:0;opacity:0">{img(two)}</div>')
        if sid in DOOR_LINE:
            body.append(f'<div class="glow" style="background:{glow(h, DOOR_LINE[sid])}"></div>')
        if sid == "ph":
            body.append(f'<div class="glow" id="s4-phglow" style="background:{glow(h, SCREEN)}"></div>')
        body.append(f'<div class="cool" style="opacity:{COOL[sid]}"></div><div class="vig"></div>')
        shots.append(f'<!-- {sid}: {panel} {t0:.2f} to {t1:.2f} -->\n<div class="shot" id="s4-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s4-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div></div>")

    move_lines = []
    for sid, panel, t0, t1 in SHOTS:
        a, b = MOVES[sid]
        if sid in GUTTER: a = max(a, 1.03); b = max(b, a + 0.03)
        X, Y, _, _ = ell(panel_h(panel), *ORIGIN[sid], 0, 0); dx, dy = DRIFT.get(sid, (0, 0))
        ok = " /* framing-ok */" if sid in INSERT_CLOSE else ""
        move_lines.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "{X:.0f}px {Y:.0f}px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: 0, y: 0 }});{ok}')
        move_lines.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {dx}, duration: {t1 - t0:.2f}, ease: "sine.inOut" }}, {t0:.2f});{ok}')
        if sid == "p":
            ln, py = P_LEAD
            move_lines.append(f'  tl.to(P("{sid}kb"), {{ y: {py}, duration: {ln:.2f}, ease: "sine.inOut" }}, {t1 - ln:.2f});')
    pose_lines = []
    for sid, pl in POSES.items():
        for k, (_, ts, kind, ln) in enumerate(pl):
            n = f"{sid}two{k}"
            pose_lines.append(f'  set0(P("{n}"), {{ opacity: 0 }});')
            if kind == "dis":
                pose_lines.append(f'  tl.to(P("{n}"), {{ opacity: 1, duration: {ln:.2f}, ease: "sine.inOut" }}, {ts:.3f});')
            elif kind == "swap":
                pose_lines.append(f'  tl.set(P("{n}"), {{ opacity: 1 }}, {ts:.3f});')
            else:   # blink: on, then off
                pose_lines.append(f'  tl.set(P("{n}"), {{ opacity: 1 }}, {ts:.3f}); tl.set(P("{n}"), {{ opacity: 0 }}, {ts + ln:.3f});')
    t_ph = START["ph"]
    shots_js = [[sid, t0, t1] for sid, _, t0, t1 in SHOTS]

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s4/make_s4.py (edit there). Silent scene, {DUR} s; S4 0.00 = the end of S3.
  // Sad mode: sine easing only, no pops; hard cuts; pose changes are drawn panels (dissolves, swaps, a blink).
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- hard cuts
  const SHOTS = {json.dumps(shots_js)};
  SHOTS.forEach(([s, t0], i) => {{ set0(P(s), {{ opacity: i === 0 ? 1 : 0 }}); if (i > 0) {{ tl.set(P(SHOTS[i - 1][0]), {{ opacity: 0 }}, t0); tl.set(P(s), {{ opacity: 1 }}, t0); }} }});

  // ---- one slow whole-panel move per shot (scale <= 1.10); the second poses ride the same push
{chr(10).join(move_lines)}

  // ---- drawn poses: dissolves (the elephant changes hands; the hand to his mouth), hard swaps, the blink
{chr(10).join(pose_lines)}

  // ---- the phone's glow on his face: steady, then brightness down
  set0(P("phglow"), {{ opacity: 1 }}); tl.to(P("phglow"), {{ opacity: {DIM_TO}, duration: {DIM_LEN}, ease: "sine.inOut" }}, {t_ph + DIM_AT:.2f});

  tl.set({{}}, {{}}, DUR);
  window.__timelines[SID] = tl;
}})();'''

    html = f'''<!doctype html>
<html><head><meta charset="UTF-8" /></head><body>
<template>
<style>
[id="s4-root"] {{ position: absolute; inset: 0; }}
{BASE_CSS}
</style>
<div id="s4-root" data-composition-id="s4" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s4.html"
    out.write_text(html)
    print("wrote", out, len(html), "bytes")

# ---- foley.txt (mix_silent.sh format: time file gain [src_start src_dur] [filter]), cue times from the shots
# The hall clock through his SHUT door: S3's tick grid unbroken (S3 ticks on x.25 from 0.25, S3's last at DUR - 0.95,
# tick and tock alternating), half S3's gain and low-passed: the door is between us and the clock.
S3_CLOCK_G = 0.0105
CLOCK_G = round(S3_CLOCK_G / 2, 4)
S4S = "video-p2/s4/sfx"; S3S = "video-p2/s3/sfx"
FOLEY = [  # (shot, offset from its start, file, gain, extra, note)
    ("u", 0.45, f"{S4S}/string-slide.wav", 1.0, "", "cotton string pulled through its knot (-42 at source)"),
    ("u", 1.40, f"{S3S}/box-slide.wav", 0.5, "0 0.25 1500", "box lid lifted off"),
    ("b", 0.00, "P1/media/sfx/paper-rustle.mp3", 0.014, "0 0.30 hp800", "paper boat lifted (dry, light paper; the rustle peaks 0.15 in, at 1.95)"),
    ("b", 1.30, f"{S4S}/clay-tick.wav", 1.0, "", "clay elephant lifted off the cardboard"),
    ("p", 0.00, "P1/media/sfx/paper-fold-crease.mp3", 0.006, "0.10 0.25", "stiff photo print lifted (the crease peaks at 4.25)"),
    ("s", 0.45, f"{S3S}/poly-crinkle.wav", 0.5, "", "plastic sleeve touched (his thumb near the slip)"),
    ("c", 0.00, "P1/media/sfx/paper-open.mp3", 0.008, "0.42 0.21", "the card opened (an old fold; the file's open at 0.50, so it lands at 7.05)"),
    ("f", 2.20, "P1/media/sfx/swish-soft.mp3", 0.008, "0 0.45 2000", "cloth whisper: his hand comes up to his mouth"),
    ("i", 0.85, "P1/media/sfx/swish-soft.mp3", 0.008, "0 0.45 1500", "a breath in, as cloth only (no voice)"),
    ("g", 0.10, f"{S4S}/cap-pull.wav", 1.0, "", "glue stick cap pulled"),
    ("g", 0.35, f"{S4S}/glue-twist.wav", 1.0, "", "twist"),
    ("g", 0.65, f"{S4S}/glue-snap.wav", 1.0, "", "the dried stick snaps (just audible over the bed)"),
    ("ph", 0.25, f"{S4S}/switch-click.wav", 1.0, "", "phone side switch to silent (just audible)"),
]
def s3_dur():
    return float(subprocess.run(["python3", str(ROOT / "video-p2/s3/make_s3.py"), "--dur"], capture_output=True, text=True, check=True).stdout)

def write_foley():
    d3 = s3_dur()
    n3 = int((d3 - 0.05 - 0.25) // 1) + 1               # ticks S3 laid (0.25, 1.25, ... < DUR - 0.05)
    t = round(0.25 + n3 - d3, 2); n = n3                 # the next one on the grid, in S4 time
    L = ["# GENERATED by make_s4.py (edit FOLEY / CLOCK_G there). Part 2 S4 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# Every sound small and real, at the edge of hearing. No room tone, no footsteps, no voice. The bed (music.py) runs under it.",
         f"# Hall clock through his shut door: S3's grid continued (S3 {d3:.2f} s, {n3} ticks), gain {CLOCK_G}, low-passed 1.2 kHz"]
    while t < DUR - 0.05:
        L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {CLOCK_G} {'0.40' if n % 2 == 0 else '0.90'} 0.30 1200"); t = round(t + 1, 2); n += 1
    for sid, o, f, g, ex, note in FOLEY:
        L.append(f"# {note}"); L.append(f"{START[sid] + o:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    else: build(); write_foley(); print("wrote foley.txt;", " ".join(f"{s_}:{a_:.2f}" for s_, _, a_, _ in SHOTS), "end", DUR)
