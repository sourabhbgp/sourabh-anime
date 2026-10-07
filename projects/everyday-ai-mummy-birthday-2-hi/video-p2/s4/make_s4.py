# Generates video/compositions/s4.html, video/specs/s4.json AND video-p2/s4/foley.txt (part 2, S4 v5: the box, the
# photo, the memory). python3 make_s4.py --dur prints the scene length; --start <shot> a shot's start; --times all.
# Spec: video-p2/s4/STORYBOARD-v5.md (16 shots, 23.30 s). Sad mode: sine easing only, no pops, no stickers.
# Every time comes from CUTS (durations); foley cue times are tied to the shots. Text, the print front, the old card
# and the print back are baked into the panels by make_art.py; shot 4's print is a separate 2x overlay (print-ov.json)
# so the push into the grin stays sharp, and it ends MATCHED to the full-frame photo of shot 5 (same grin place, size
# and angle: the push also rolls the camera by the print's tilt).
import json, math, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE.parent))
from p2lib import ell, glow, fit, BASE_CSS

SID = "s4"
IMG = ROOT / "video/assets/img/p2"
OV = json.loads((HERE / "print-ov.json").read_text())

# (shot, base panel, duration, [(second pose, offset from the shot's start, kind, length)]). kind: "dis" a dissolve
# (kept to 0.15 s, centred on the storyboard's midpoint: longer dissolves showed see-through hands, v1 review), "swap"
# a hard swap, "blink" on for `length` then off. Never a warp of part of a still.
CUTS = [
    ("u",   "p2s4-untie",          1.80, []),                                         # 1 unties the string (v4)
    ("b",   "p2s4-ins-box",        2.40, [("p2s4-ins-elephant", 1.30, "dis", 0.15)]), # 2 boat, elephant, her slips (v4)
    ("p",   "p2s4-ins-photo-noslip", 1.20, []),                                       # 3 the print lifted; the old card in its sleeve
    ("pr",  "p2s4-print",          2.20, []),                                         # 4 the print in his hands: the push into the grin
    ("x1",  "p2s4-photo",          0.50, []),                                         # 5 the exact photo, grey (matched dissolve in)
    ("fh",  "p2s4-fb-hold",        1.30, []),                                         # 6 the photo comes alive: she aims the camera
    ("x2",  "p2s4-photo",          0.60, []),                                         # 7 THE CLICK: white frames, the photo, grey
    ("ft",  "p2s4-fb-take",        0.80, []),                                         # 8 she holds his card, moved
    ("fg",  "p2s4-fb-hug",         1.40, []),                                         # 9 she hugs the card (hard cut)
    ("pq",  "p2s4-print",          0.90, []),                                         # 10 back to now (grey dip), colour
    ("bk",  "p2s4-print-back",     2.00, []),                                         # 11 the back: her words; his voice
    ("p2",  "p2s4-ins-photo-noslip", 1.30, []),                                       # 12 what she kept: the card in its sleeve
    ("x3",  "p2s4-photo",          0.70, []),                                         # 13 CONTRAST A: that boy's grin, colour
    ("f",   "p2s4-face2",          3.60, [("p2s4-face-blink2", 0.75, "blink", 0.133), # 14 CONTRAST B: his face (v4 panels)
                                          ("p2s4-face-mouth2", 1.375, "dis", 0.15)]),
    ("i",   "p2s4-idea2",          1.60, [("p2s4-idea-set2", 0.90, "swap", 0)]),      # 15 the idea (v4)
    ("ph",  "p2s4-phone2",         1.00, []),                                         # 16 phone to silent (v4)
]
SHOTS, POSES, START = [], {}, {}
_t = 0.0
for sid, panel, d, poses in CUTS:
    SHOTS.append((sid, panel, round(_t, 2), round(_t + d, 2))); START[sid] = round(_t, 2)
    if poses: POSES[sid] = [(p_, round(_t + o, 3), k, ln) for p_, o, k, ln in poses]
    _t += d
DUR = round(_t, 2)
END = {s: t1 for s, _, _, t1 in SHOTS}
# cross-shot dissolves: (shot, fade from, fade to): the shot fades in over the one before, which is hidden at the end
XIN = {"x1": (7.45, 7.75)}   # take -> hug is a HARD cut at 10.80: the 0.4 s dissolve showed two see-through boys (v5 check)
VIS = {s: (XIN[s][0] if s in XIN else t0, t1) for s, _, t0, t1 in SHOTS}
for s, (a, b) in XIN.items():
    prev = SHOTS[[x[0] for x in SHOTS].index(s) - 1][0]; VIS[prev] = (VIS[prev][0], b)
VIS["pr"] = (VIS["pr"][0], 7.60)   # shot 4's push ends at the dissolve's midpoint (held to 7.75 under it)
LEAD = 13.20                       # the inner voice file from 0.00 here
VOICE_END = 19.40                  # its last word ends 19.15
GREY = (7.10, 7.60)                # shot 4: the print (only) turns grey, the .mem vignette comes in
MEM_DIP = (12.05, 12.20, 12.40)    # back to now: grey dip in, cut at its peak, out (S1 recipe, 0.15 in, 0.20 out)
CLICK = 9.40                       # the white frames (two at 30 fps: 1, then 0.5)

FB = {"x1", "fh", "x2", "ft", "fg"}            # the memory: .shot.grey + .mem, no night grade
PHOTO = {"x1", "x2", "x3"}
MOVES = {"u": (1.00, 1.04), "b": (1.00, 1.05), "p": (1.00, 1.04), "x1": (1.00, 1.02), "fh": (1.00, 1.04),
         "x2": (1.02, 1.03), "ft": (1.00, 1.03), "fg": (1.00, 1.04), "pq": (1.10, 1.04), "bk": (1.05, 1.11),
         "p2": (1.04, 1.08), "x3": (1.12, 1.15), "f": (1.00, 1.06), "i": (1.00, 1.04), "ph": (1.00, 1.03)}
GUTTER = {"u", "f", "i", "ph"}     # HIM panels: 3 to 4 px white slivers (ART-MAP): start at 1.03
INSERT_OK = {"pr", "bk", "x3"}     # inserts / the photo itself: `/* framing-ok */`
# transform origin in PANEL px (photo shots: s6-photo px)
GP = OV["grin_photo"]
ORIGIN = {"u": (720, 1800), "b": (690, 1390), "p": (726, 735), "x1": tuple(GP), "fh": (400, 1400), "x2": tuple(GP),
          "ft": (900, 1060), "fg": (820, 830), "pq": tuple(OV["grin_panel"]), "bk": tuple(OV["back_words_panel"]),
          "p2": (760, 1610), "x3": (GP[0], GP[1] + 10), "f": (710, 1110), "i": (900, 1300), "ph": (790, 1250)}
DRIFT = {"i": (-22, 0), "p2": (0, -22)}   # frame px over the shot (p2: the eye goes down from the print to the sleeve)
COOL = {"u": .22, "b": .14, "p": .12, "pr": .12, "pq": .12, "bk": .12, "p2": .12, "f": .22, "i": .22, "ph": .22}
DOOR_LINE = {"u": [(861, 1106, 70, 14, "170,200,255", .45, False)], "i": [(843, 945, 70, 14, "170,200,255", .45, False)]}
SCREEN = [(720, 1110, 190, 210, "190,215,255", .22, False), (790, 1300, 130, 120, "190,215,255", .28, False)]
DIM_AT, DIM_LEN, DIM_TO = 0.35, 0.30, 0.40

_H = {}
def panel_wh(panel):
    if panel not in _H:
        import struct
        with open(IMG / f"{panel}.png", "rb") as fh_:
            fh_.read(16); _H[panel] = struct.unpack(">II", fh_.read(8))
    return _H[panel]

def to_fr(panel, x, y):
    w, h = panel_wh(panel); s, ox, oy = fit(h, w); return x * s - ox, y * s - oy

# ---- shot 4's matched push: scale S and roll R (deg) so the print's grin lands on the full-frame photo's grin
S4 = 1.0 / OV["photo_to_panel_scale"] * (fit(panel_wh("p2s4-photo")[1], panel_wh("p2s4-photo")[0])[0] / fit(OV["panel_h"])[0])
ROLL = -OV["angle_deg"]
def _match_origin():
    fg = to_fr("p2s4-print", *OV["grin_panel"]); P = to_fr("p2s4-photo", *GP)
    c, s = math.cos(math.radians(ROLL)), math.sin(math.radians(ROLL))
    A = [[1 - S4 * c, S4 * s], [-S4 * s, 1 - S4 * c]]                  # I - S R
    b = [P[0] - S4 * (c * fg[0] - s * fg[1]), P[1] - S4 * (s * fg[0] + c * fg[1])]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    return ((b[0] * A[1][1] - A[0][1] * b[1]) / det, (A[0][0] * b[1] - b[0] * A[1][0]) / det)
O4 = _match_origin()

def covered(panel, O, sc, rot, dx=0, dy=0):
    """True if the 1080 x 1920 frame stays inside the transformed panel"""
    w, h = panel_wh(panel); s, ox, oy = fit(h, w); x0, y0, x1, y1 = -ox, -oy, w * s - ox, h * s - oy
    c, sn = math.cos(math.radians(-rot)), math.sin(math.radians(-rot))
    for X, Y in ((0, 0), (1080, 0), (1080, 1920), (0, 1920)):
        u, v = X - O[0] - dx, Y - O[1] - dy; u, v = (c * u - sn * v) / sc, (sn * u + c * v) / sc
        if not (x0 - 0.5 <= u + O[0] <= x1 + 0.5 and y0 - 0.5 <= v + O[1] <= y1 + 0.5): return False
    return True

def img(src, extra=""):
    if not (IMG / f"{src}.png").exists():
        return (f'<div class="panel" style="position:absolute;inset:0;background:#141826;color:#8892b0;font:700 48px sans-serif;'
                f'display:flex;align-items:center;justify-content:center">MISSING {src}</div>')
    return f'<img class="panel" src="assets/img/p2/{src}.png" alt=""{extra} />'

def print_ov(sid, grey=False):
    x0, y0, x1, y1 = OV["box"]; L, T = to_fr("p2s4-print", x0, y0); s = fit(OV["panel_h"])[0]
    st = f"position:absolute;left:{L:.3f}px;top:{T:.3f}px;width:{(x1 - x0) * s:.3f}px;height:{(y1 - y0) * s:.3f}px"
    if grey: st += ";filter:grayscale(.9) brightness(.78) contrast(.88);opacity:0"
    return f'<img id="s4-{sid}{"ovg" if grey else "ov"}" src="assets/img/p2/p2s4-print-ov.png" alt="" style="{st}" />'

def build():
    shots = []
    for sid, panel, t0, t1 in SHOTS:
        _, h = panel_wh(panel); body = [img(panel)]; outer = []
        for k, (two, *_r) in enumerate(POSES.get(sid, [])):
            body.append(f'<div id="s4-{sid}two{k}" style="position:absolute;inset:0;opacity:0">{img(two)}</div>')
        if panel == "p2s4-print":
            body.append(print_ov(sid))
            if sid == "pr": body.append(print_ov(sid, grey=True))
        if sid in DOOR_LINE:
            body.append(f'<div class="glow" style="background:{glow(h, DOOR_LINE[sid])}"></div>')
        if sid == "ph":
            body.append(f'<div class="glow" id="s4-phglow" style="background:{glow(h, SCREEN)}"></div>')
        if sid in COOL: body.append(f'<div class="cool" style="opacity:{COOL[sid]}"></div><div class="vig"></div>')
        if sid in FB: outer.append('<div class="mem"></div>')
        if sid == "pr": outer.append('<div class="mem" id="s4-prmem" style="opacity:0"></div>')
        cls = "shot grey" if sid in FB else "shot"
        shots.append(f'<!-- {sid}: {panel} {VIS[sid][0]:.2f} to {VIS[sid][1] if sid != "pr" else 7.75:.2f} -->\n<div class="{cls}" id="s4-{sid}" style="opacity:{1 if sid == SHOTS[0][0] else 0}"><div class="kb" id="s4-{sid}kb">\n  '
                     + "\n  ".join(body) + "\n</div>" + "".join(outer) + "</div>")

    move_lines, warn = [], []
    for sid, panel, t0, t1 in SHOTS:
        v0, v1 = VIS[sid]
        if sid == "pr":
            ok = " /* framing-ok */"
            move_lines.append(f'  gsap.set(P("prkb"), {{ transformOrigin: "{O4[0]:.2f}px {O4[1]:.2f}px" }}); set0(P("prkb"), {{ scale: 1.00, rotation: 0, x: 0, y: 0 }});{ok}')
            move_lines.append(f'  tl.to(P("prkb"), {{ scale: {S4:.4f}, rotation: {ROLL:.3f}, duration: {v1 - v0:.2f}, ease: "sine.inOut" }}, {v0:.2f});{ok}')
            for k in range(11):
                u = k / 10
                if not covered(panel, O4, 1 + (S4 - 1) * u, ROLL * u): warn.append(f"pr uncovered at progress {u:.1f}")
            continue
        a, b = MOVES[sid]
        if sid in GUTTER: a = max(a, 1.03); b = max(b, a + 0.03)
        X, Y = to_fr(panel, *ORIGIN[sid]); dx, dy = DRIFT.get(sid, (0, 0))
        for sc, ddx, ddy in ((a, 0, 0), (b, dx, dy)):
            if not covered(panel, (X, Y), sc, 0, ddx, ddy): warn.append(f"{sid} uncovered at scale {sc}")
        ok = " /* framing-ok */" if sid in INSERT_OK else ""
        move_lines.append(f'  gsap.set(P("{sid}kb"), {{ transformOrigin: "{X:.0f}px {Y:.0f}px" }}); set0(P("{sid}kb"), {{ scale: {a:.2f}, x: 0, y: 0 }});{ok}')
        move_lines.append(f'  tl.to(P("{sid}kb"), {{ scale: {b:.2f}, x: {dx}, y: {dy}, duration: {v1 - v0:.2f}, ease: "sine.inOut" }}, {v0:.2f});{ok}')
    if warn: print("COVERAGE WARNINGS:", "; ".join(warn), file=sys.stderr)
    pose_lines = []
    for sid, pl in POSES.items():
        for k, (_, ts, kind, ln) in enumerate(pl):
            n = f"{sid}two{k}"
            pose_lines.append(f'  set0(P("{n}"), {{ opacity: 0 }});')
            if kind == "dis":
                pose_lines.append(f'  tl.to(P("{n}"), {{ opacity: 1, duration: {ln:.2f}, ease: "sine.inOut" }}, {ts:.3f});')
            elif kind == "swap":
                pose_lines.append(f'  tl.set(P("{n}"), {{ opacity: 1 }}, {ts:.3f});')
            else:
                pose_lines.append(f'  tl.set(P("{n}"), {{ opacity: 1 }}, {ts:.3f}); tl.set(P("{n}"), {{ opacity: 0 }}, {ts + ln:.3f});')
    t_ph = START["ph"]
    # visibility: [shot, on time, off time, fade-in length]
    vis = []
    for sid, _, t0, t1 in SHOTS:
        on = XIN[sid][0] if sid in XIN else t0
        off = END[sid]
        nxt = [x for x in SHOTS if x[2] == t1]
        if nxt and nxt[0][0] in XIN: off = XIN[nxt[0][0]][1]
        if sid == "pr": off = XIN["x1"][1]
        vis.append([sid, on, round(off, 2), round(XIN[sid][1] - XIN[sid][0], 2) if sid in XIN else 0])

    JS = f'''window.__timelines = window.__timelines || {{}};
(function () {{
  // generated by video-p2/s4/make_s4.py (edit there). S4 v5, {DUR} s; S4 0.00 = the end of S3.
  // Sad mode: sine easing only, no pops; hard cuts, one cross-dissolve (the matched print -> photo).
  const SID = "{SID}", DUR = {DUR};
  const P = (n) => document.querySelector('[id="' + SID + "-" + n + '"]');
  const tl = gsap.timeline({{ paused: true }});
  const set0 = (el, v) => {{ gsap.set(el, v); tl.set(el, v, 0); }};

  // ---- shot visibility: hard cuts, or a fade in over the shot before (which is hidden when the fade ends)
  const VIS = {json.dumps(vis)};
  VIS.forEach(([s, on, off, fade], i) => {{
    set0(P(s), {{ opacity: i === 0 ? 1 : 0 }});
    if (i > 0) {{ if (fade > 0) tl.to(P(s), {{ opacity: 1, duration: fade, ease: "sine.inOut" }}, on); else tl.set(P(s), {{ opacity: 1 }}, on); }}
    if (off < DUR) tl.set(P(s), {{ opacity: 0 }}, off);
  }});

  // ---- one slow whole-panel move per shot; shot 4 one push + roll into the grin (matched to shot 5's photo)
{chr(10).join(move_lines)}

  // ---- drawn poses: dissolves, swaps, the blink
{chr(10).join(pose_lines)}

  // ---- shot 4: the print (only) turns grey and the memory vignette comes in
  set0(P("provg"), {{ opacity: 0 }}); tl.to(P("provg"), {{ opacity: 1, duration: {GREY[1] - GREY[0]:.2f}, ease: "sine.inOut" }}, {GREY[0]:.2f});
  set0(P("prmem"), {{ opacity: 0 }}); tl.to(P("prmem"), {{ opacity: 1, duration: {GREY[1] - GREY[0]:.2f}, ease: "sine.inOut" }}, {GREY[0]:.2f});

  // ---- the click: two white frames (30 fps), then the photo
  set0(P("flash"), {{ opacity: 0 }}); tl.set(P("flash"), {{ opacity: 1 }}, {CLICK - 0.005:.3f}); tl.set(P("flash"), {{ opacity: 0.5 }}, {CLICK + 0.025:.3f}); tl.set(P("flash"), {{ opacity: 0 }}, {CLICK + 0.055:.3f});

  // ---- back to now: a grey dip (S1 recipe)
  set0(P("dip"), {{ opacity: 0 }});
  tl.to(P("dip"), {{ opacity: 1, duration: {MEM_DIP[1] - MEM_DIP[0]:.2f}, ease: "sine.inOut" }}, {MEM_DIP[0]:.2f});
  tl.to(P("dip"), {{ opacity: 0, duration: {MEM_DIP[2] - MEM_DIP[1]:.2f}, ease: "sine.inOut" }}, {MEM_DIP[1]:.2f});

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
.shot.grey {{ filter: grayscale(.9) brightness(.78) contrast(.88); }}   /* S1 / part 1 S7 memory look */
.mem {{ position: absolute; inset: 0; background: radial-gradient(ellipse 640px 1020px at 50% 46%, rgba(40,40,44,0) 52%, rgba(30,30,34,.62) 100%); }}
.dip {{ position: absolute; inset: 0; background: #4A4D54; opacity: 0; }}
</style>
<div id="s4-root" data-composition-id="s4" data-width="1080" data-height="1920">
<div class="stage">
{chr(10).join(shots)}
<div class="dip" id="s4-dip"></div>
<div id="s4-flash" style="position:absolute;inset:0;background:#fff;opacity:0"></div>
</div></div>
<script>
{JS}
</script>
</template></body></html>
'''
    out = ROOT / "video/compositions/s4.html"
    out.write_text(html)
    (ROOT / "video/specs").mkdir(exist_ok=True); (ROOT / "video/specs/s4.json").write_text(json.dumps({"duration": DUR}) + "\n")
    print("wrote", out, len(html), "bytes; shot 4 push", f"{S4:.4f}", "roll", f"{ROLL:.2f}", "origin", f"{O4[0]:.1f},{O4[1]:.1f}")

# ---- foley.txt (mix_silent.sh format: time file gain [src_start src_dur] [filter]), cue times from the shots
S3_CLOCK_G = 0.0105
CLOCK_G = round(S3_CLOCK_G / 2, 4)
CLOCK_OFF = (7.60, 12.20)   # the memory is daytime, not this house tonight: no hall clock
S4S = "video-p2/s4/sfx"; S3S = "video-p2/s3/sfx"
FOLEY = [  # (shot, offset from its start, file, gain, extra, note)
    ("u", 0.45, f"{S4S}/string-slide.wav", 1.0, "", "cotton string pulled through its knot (-42 at source)"),
    ("u", 1.40, f"{S3S}/box-slide.wav", 0.5, "0 0.25 1500", "box lid lifted off"),
    ("b", 0.00, "P1/media/sfx/paper-rustle.mp3", 0.014, "0 0.30 hp800", "paper boat lifted (the rustle peaks 0.15 in, at 1.95)"),
    ("b", 1.30, f"{S4S}/clay-tick.wav", 1.0, "", "clay elephant lifted off the cardboard"),
    ("p", 0.00, "P1/media/sfx/paper-fold-crease.mp3", 0.006, "0.10 0.25", "stiff photo print lifted (the crease peaks at 4.25)"),
    ("x2", 0.00, f"{S4S}/shutter.wav", 1.0, "", "her little camera: the click (synth, about -36 dBFS)"),
    ("fg", 0.05, "P1/media/sfx/swish-soft.mp3", 0.012, "0 0.45 1500", "cloth: the hug"),
    ("bk", 0.02, "P1/media/sfx/paper-fold-crease.mp3", 0.008, "0.10 0.14", "the print flicked over"),
    ("p2", 0.80, f"{S3S}/poly-crinkle.wav", 0.5, "", "plastic sleeve touched"),
    ("f", 1.30, "P1/media/sfx/swish-soft.mp3", 0.008, "0 0.45 2000", "cloth whisper: his hand comes up to his mouth"),
    ("i", 0.85, "P1/media/sfx/swish-soft.mp3", 0.008, "0 0.45 1500", "a breath in, as cloth only (no voice)"),
    ("ph", 0.25, f"{S4S}/switch-click.wav", 1.0, "", "phone side switch to silent (just audible)"),
]
def s3_dur():
    return float(subprocess.run(["python3", str(ROOT / "video-p2/s3/make_s3.py"), "--dur"], capture_output=True, text=True, check=True).stdout)

def write_foley():
    d3 = s3_dur()
    n3 = int((d3 - 0.05 - 0.25) // 1) + 1
    t = round(0.25 + n3 - d3, 2); n = n3
    L = ["# GENERATED by make_s4.py (edit FOLEY / CLOCK_G there). Part 2 S4 foley: time file gain [src_start src_dur] [filter]",
         "# (scene time; P1 = part 1 project dir; filter: a number = low-pass Hz, hpN = high-pass, lpN = low-pass).",
         "# Every sound small and real, at the edge of hearing. No room tone. The voice is in voice.wav (mix.sh), the bed in music.wav.",
         f"# Hall clock through his shut door: S3's grid continued (S3 {d3:.2f} s, {n3} ticks), gain {CLOCK_G}, low-passed 1.2 kHz;",
         f"# none from {CLOCK_OFF[0]} to {CLOCK_OFF[1]} (the memory), the grid unbroken after it"]
    while t < DUR - 0.05:
        if not (CLOCK_OFF[0] <= t < CLOCK_OFF[1]):
            L.append(f"{t:<6.2f} P1/media/sfx/clock-tick.mp3 {CLOCK_G} {'0.40' if n % 2 == 0 else '0.90'} 0.30 1200")
        t = round(t + 1, 2); n += 1
    for sid, o, f, g, ex, note in FOLEY:
        L.append(f"# {note}"); L.append(f"{START[sid] + o:<6.2f} {f} {g} {ex}".rstrip())
    (HERE / "foley.txt").write_text("\n".join(L) + "\n")

if __name__ == "__main__":
    if "--dur" in sys.argv: print(f"{DUR:.2f}")
    elif "--start" in sys.argv: print(f"{START[sys.argv[sys.argv.index('--start') + 1]]:.2f}")
    elif "--times" in sys.argv: print(json.dumps({"start": START, "dur": DUR, "lead": LEAD, "voice_end": VOICE_END}))
    elif "--lead" in sys.argv: print(f"{LEAD:.2f}")
    else: build(); write_foley(); print("wrote foley.txt;", " ".join(f"{s_}:{a_:.2f}" for s_, _, a_, _ in SHOTS), "end", DUR)
