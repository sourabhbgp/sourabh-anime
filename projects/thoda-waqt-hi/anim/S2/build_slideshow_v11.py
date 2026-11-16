"""Thoda Waqt S2 v11 (2026-11-17) = v10b with FAR FEWER blinks (Sourabh: "too many; blink when a change of frame needs
it"). Plan: anim/blinks/PLAN-v2.md. Only s2_blinks.EVENTS changed: the one slow blink in shot 3 and lids shut across
the two face-on-face soft cuts (16.70, 20.17). Picture otherwise identical to v10; audio S2-FINAL-v10b.wav (no reprise).

Thoda Waqt S2 v10 (2026-11-17) = v9 with the 14 to 16 join rebuilt (Sourabh on v9, 0:22 to 0:23: S2-14c then S2-16a
showed the SAME pose at two positions, so he seemed to slide closer to her):
- S2-14c and its in-betweens (14b > 14c, the touch) are dropped from the cut. 14a > her hand rises (in-betweens) > 14b,
  then an 8-frame soft cut at 20.17 straight to S2-16a: a CLOSER CAMERA, not a slide. 16a comes in about 1.34 times
  bigger than shot 6 ends (shot 6 pushes 1.06 to 1.14, shot 7 runs 1.18 to 1.30 on 16a, centred on the pair), framed on the pair, NOT
  registered head on head. Her hand lands on his shoulder across the cut (fingers_let_go 20.26); 16a holds her hand on
  his shoulder and his loose hands through the swallow 22.71 to the lean (24.29), which is as v9.
- Blinks (anim/blinks/S2, s2_blinks.install): 10 blinks on S2-12a/b, 13a, 14a, 16a, 16c; only the eyes change.
- QA-v9 decisions (orchestrator, keep it simple; Sourabh dislikes the in-betweens): the head lift is ONE clean hard
  step 11b > 11c at 7.79 (no in-betweens); the door half-open is a HARD swap 11a > 11b on the creak 5.00 (no dissolve,
  no ghost through the door); the door full-open has ONE face (13b's) for all of shot 4, the leaf strips from the
  drawn in-betweens eased (a1 14.125 for 3 fr, a2 14.25 for 2 fr, 13b 14.333; work/door10.py); the hand rise drops r50
  (14a > r40 19.25 > 14b 19.375); the lean part 1 drops l40/l50 (a clean cut on the action 16a > 16b at 24.458, on
  the head_to_shoulder sound); the lean part 2 (l50, l85), the sobs and the lip flap stay.
- Audio: audio/S2/S2-FINAL-v10.wav (mix_s2_v10.py + foley_v10.py: the QA sync fixes, each sound on its picture).

v9 notes:
Thoda Waqt S2 v9 (2026-11-17) = v8b + ALL step-2 patches (Sourabh approved):
1. Mom's lip flap at the door ("Raat bhar soya nahi?") on S2-11b: step2/lipsync/states.json (24 fps frames from 132),
   mouths 1..3 pasted on the graded S2-11b (plates/win/S2-11b-m1..3.png; state 0 = the plate's own closed mouth).
2. Drawn in-betweens as HARD swaps on twos (step2/README.md table; the v8 dissolves at these moves are removed):
   head lift 11b > h17 7.625 > h50 7.708 > h83 7.792 > 11c 7.875; her hand 14a > r40 19.25 > r50 19.333 > 14b 19.417;
   hand settles + his fingers 14b > 20.083 > 20.167 > 14c 20.25; the lean 16a > l40 24.292 > l50 24.375 > 16b 24.458
   > l50 24.792 > l85 24.875 > 16c 24.958.
3. His crying shoulders in S2-16c from the video model (anim/S2/sobs, approved): per frame from 24.75 the scheduled
   model drawing (sobs/work/final-schedule.json) inside its body mask, laid on the window-corrected S2-16c.
4. The one-outside-view layer covers the new pictures too (work/window/build_window_step2.py).
Audio: S2-FINAL-reprise.wav (approved scene audio + the scratch reprise), as v8/v8b.

v8b notes:
Thoda Waqt S2, animation Step 1 (the slideshow) v8b (Sourabh 2026-11-17): v8 with ONE OUTSIDE VIEW in every window.
A build-time layer (work/window/build_window.py -> plates/win/): S2-16a/b/c show S2-14a's view through their own bars
(mapped through the grille); S2-11a/b/c, S2-12b and S2-12a are colour-graded to it. The board frames are untouched.
Same audio as v8.

v8 notes:
Thoda Waqt S2, animation Step 1 (the slideshow) v8 (Sourabh 2026-11-17): v7's picture, unchanged, with the SCRATCH
music: audio/S2/S2-FINAL-reprise.wav (mix_s2_reprise.py: the reference reel's Snehithane reprise on top of the no-rain
mix; private, not licensed; the final music is done in Edits at the very end). S2-slideshow-v8.mp4 was made by
putting this audio on v7's video stream (the picture is identical); a re-render with this builder gives the same.

v7 notes:
Thoda Waqt S2, animation Step 1 (the slideshow) v7 (Sourabh 2026-11-17).

- The rain-free frames (board/frames: S2-11a/b/c, 12b, 14a/b/c, 16a/b/c redrawn without rain outside the window;
  her door-edge hand removed in 11b and 11c). S2-12a still registers in the new S2-12b at the same box (0.967).
- The door S2-13a to S2-13b no longer dissolves (a ghost door): HARD swaps through two drawn in-betweens,
  13a > a1 (two thirds open) > a2 (a thin strip) > 13b, 3 frames each around the hinge beat 14.26: a1 at 14.125,
  a2 at 14.25, 13b at 14.375. The in-betweens are board/work/S2-13a1.png and S2-13a2.png with their corridor-ceiling
  paste patch repaired from S2-13a/13b's own ceiling (work/fix_door_ceiling.py -> plates/S2-13a1-fix.png, -a2-fix).
- Everything else as v6 (match cut from Scene 1 v10, no-rain audio).

v6 notes:
Thoda Waqt S2, animation Step 1 (the slideshow) v6 (Sourabh 2026-11-17).

- Scene 1 v10's last shot is 1.75 s longer: the cut is at Scene 1's 36.42 (Scene 2 time 0 is still the cut). Its push
  is slower (5.5% a second) with the SAME end framing (1.24), so S2-10 starts on the same registered box; the turn
  starts from 5.5% a second.
- Audio: S2-FINAL-norain.wav (audio/S2/mix_s2_norain.py): no rain bed, sparse after-rain drips thinning to none by
  12 s, Scene 1's music picked up at 36.42 and fading over 3 s.

v5 notes:
Thoda Waqt S2, animation Step 1 (the slideshow) v5: v4 made GENTLE (Sourabh 2026-11-17: "too fast and too much").

- Scene 1 v9 zooms in only to 1.24 at the cut (about 9.9% a second). The cut lands on S2-10 at that framing: box
  (9.54, 5.36, 71.06), zoom 1.407, registered on v9's frame 832 by edge correlation over the hair (work/r5/ov1.jpg).
- Shot 1 turns the 9.9% a second zoom in round (0.5 s) into a zoom out of about 8% a second, easing over its last
  second to 4% a second at zoom 1.10 at the soft cut into S2-11a. Audio unchanged (R2-fade3).

v4 notes (the same design, faster numbers):

- Scene 1 v8's last shot zooms steadily IN to his hair (zoom 1.65 on S1-08c4q at the cut 34.67, about 23% a second).
- The cut lands on S2-10 at the SAME hair framing: box (18.23, 5.36, 53.40) of S2-10, zoom 1.873, registered on
  Scene 1 v8's frame 832 (the crown whorl, the hair outline and the ear within about 1% of the frame; edge-correlation
  fit, work/r4/ov1.jpg). S2-10 is the Real-ESRGAN x2 plate (plates/S2-10-x2.png), sharp at this zoom.
- Motion across the cut: Scene 1 moves IN at 23% a second, its zoom focus at the top centre of the screen. Shot 1
  carries that in-motion for its first instant and turns it round smoothly (cosine, 0 to 0.5 s) into the ZOOM OUT to
  the room, about 19% a second (the mirror of the zoom in), easing over its last second to about 4% a second at the
  soft cut into S2-11a (3.55), whose pull back (1.10 to 1.00) continues as before. No still frame, no hard reversal.
- Audio: S2-FINAL-R2-fade3.wav (audio/S2/mix_s2_fade3.py: R2 with Scene 1's ring-out fading over 3 s from the cut).
Shots 2 to 7 are v3's (= v2's) unchanged.

v3 notes (Round 3, replaced by the above for shot 1):

Round 3 (ANIM-BRIEF-S2.md): a graphic match cut keeps the subject's place, size and pose AND the camera's motion.
- Registration: S2-10's first box (5.73, 5.46, 86.14) puts its head outline on Scene 1 v6's last frame (34.67): hair
  sides within about 0.5% of the frame, fringe about 1%, crown about 2% (S2-10's hair is drawn taller). Collar and
  shoulders sit about 4 to 5% lower in S2-10 (its neck is drawn longer): no camera box can fix that, only an art edit.
  Fit by landmarks (work/r3/landmarks.jpg), checked on an edge overlay (work/r3/ov_head-edges.png).
- Motion: Scene 1 ends on a creep IN of 0.0075 zoom a second at zoom 1.0189 (0.74% a second), its box clamped to the
  plate's top-left corner, so the picture grows away from the screen's top-left. Shot 1 continues exactly that: the
  same corner anchor, the same rate, to 1.2 s; then the speed eases through zero (cosine, 1.2 to 2.4 s) into the pull
  back, about 5% a second, to zoom 1.07 at the soft cut. No still frames, no hard reversal.
- Audio: S2-FINAL-R2-nomusic.wav (Scene 1's music fades over 1 s after the cut, then no music).

v2 changes: (1) the zoom out from his eyes is calm: one steady move 3.00 to 2.30 in S2-12b's frame (5.5% a second,
was 18%); the face comes in the second S2-12b shot. (2) Her steps no longer play over her standing still: after the
door opens fully, a soft cut back to HIS face (S2-12b, slow push: he hears her coming) through her steps, then a soft
cut to S2-14a on she_sits (16.86); the v1 dissolve is gone. The head lift S2-11c stays (the peak moment, never
dropped): 13 changes, one per 2.37 s, a little over the 2.5 s guide by the orchestrator's call. (3) Audio: --audio (default the music
proposal S2-FINAL-M1.wav; M2/M3 copies are the same video with the audio swapped).

v1 notes below still hold.

Scope (Sourabh 2026-11-16, ANIM-BRIEF-S2.md "CHANGED"): the same as Scene 1's version A slideshow. No lip sync, no
in-betweens, no motion design (no rain, shadows or layers). Built on build_slideshow_vA.py's method:
- plain sRGB mixing; soft cuts of 6 to 8 frames for same-moment angle changes; one dissolve with meaning (16.3: she
  crosses the room); pose swaps on locked drawings (edits of one plate), never within 0.5 s of a join, except the
  head lift that runs into the cut on action (as Scene 1's fall);
- every camera moves through its joins (no stop and start); pushes about 2 to 3.5% a second; the deliberate moves are
  the opening pull back (1.20 to 1.00) and the zoom out from his eyes (S2-12a/12b);
- times come from audio/S2/timing.json BEATS (its "cuts" list is from before the frame changes).

S2-12a is a sharp redrawn crop of S2-12b: registered by normalised cross-correlation (work/reg.py, score 0.989) at
the box (43.04, 22.73, 34.98) of S2-12b. Shot 3 uses one tall canvas: S2-12b scaled 2.86 times with S2-12a pasted at
its native size on that box (feathered edge), so the zoom out runs from the sharp eyes to the face with no swap.

Writes timing-shots-v10.json and S2-slideshow-v10.mp4 (1080x1920, 24 fps, H.264 + AAC, --audio, default R2-fade3).
Run (.venv-parler):  python build_slideshow_v10.py [--json-only] [--fps 30] [--still T] [--strip T0 T1 DIR]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FRAMES = PROJ / "board" / "frames"
AUDIO = None  # set after arg() below


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


W, H = 1080, 1920
RFPS = int(arg("--fps", 24))
AUDIO = PROJ / "audio/S2" / arg("--audio", "S2-FINAL-v10b.wav")
FR = 1 / 24                      # timing unit: joins and swaps are written in 24 fps frames
OUT = HERE / arg("--out", "S2-slideshow-v11.mp4" if RFPS == 24 else f"S2-slideshow-v11-{RFPS}fps.mp4")
tj = json.load(open(PROJ / "audio/S2/timing.json"))
BEAT = tj["beats"]
SCENE_END = tj["total"]          # 30.763
FULL = [0.0, 0.0, 100.0, 100.0]


def zoom(box):
    return 100.0 / box[2]


def at_zoom(z, cx, cy):
    """Box at zoom z centred on (cx, cy) percent, clamped inside the plate."""
    w = 100.0 / z
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def aim(p, z, target):
    """Box at zoom z that puts plate point p on screen point target (percent), clamped."""
    w = 100.0 / z
    return [min(max(p[0] - target[0] * w / 100, 0.0), 100 - w), min(max(p[1] - target[1] * w / 100, 0.0), 100 - w),
            w, w]


def centre(box):
    return box[0] + box[2] / 2, box[1] + box[3] / 2


def screen(p, box):
    return (p[0] - box[0]) / box[2] * 100, (p[1] - box[1]) / box[3] * 100


# ---- joins: (centre, length s, kind, why)
JOINS = [
    (3.55, 6 * FR, "soft", "same moment, further back and behind him; 11a fully in at 3.675, before her steps stop "
                           "outside the shut door (3.70)"),
    (BEAT["his_turn"], 6 * FR, "cut on action", "his turn 8.36: the cut lands on his eyes"),
    (12.90, 8 * FR, "soft", "his look, then who he looks at; her face fully in at 13.07 (her_face 12.96)"),
    (15.06, 8 * FR, "soft", "the door is fully open; back to HIM as her steps come (first step 14.76, the cut "
                            "14.89 to 15.23): he hears her coming. 0.5 s clear of the door swap (ends 14.39)"),
    (16.70, 8 * FR, "soft", "she sits: 14a fully in on she_sits 16.87 (the bed creak)"),
    (20.17, 8 * FR, "soft", "v10: a cut to a CLOSER camera (about 1.36 times bigger, framed on the pair, not "
                            "registered): her rising hand (14b) lands on his shoulder in 16a across the cut "
                            "(fingers_let_go 20.26); 16a fully in at 20.34"),
]
T = [0.0] + [c for c, *_ in JOINS] + [SCENE_END]
XDS = {round(c, 3): x for c, x, *_ in JOINS}


def xd(t):
    return XDS.get(round(t, 3), 0.0)


def vis(start, end, first=False, last=False):
    return (start if first else start - xd(start) / 2), (end if last else end + xd(end) / 2)


# ---- shot 3's canvas: S2-12b with S2-12a pasted at native size (registered box, percent of S2-12b)
BOX_12A = (43.036, 22.727, 34.981)
CANVAS_SCALE = 1 / (BOX_12A[2] / 100)  # 2.859

_cache = {}
WIN = {n: HERE / "plates" / "win" / f"{n}.png" for n in
       ("S2-11a", "S2-11b", "S2-11c", "S2-12a", "S2-12b", "S2-16a", "S2-16b", "S2-16c",
        "S2-11b-m1", "S2-11b-m2", "S2-11b-m3", "S2-11bc-head-1", "S2-11bc-head-2", "S2-11bc-head-3",
        "S2-16ab-lean-1", "S2-16ab-lean-2", "S2-16bc-lean-1", "S2-16bc-lean-2")}   # one outside view (+ step 2)
INB = HERE / "step2" / "inbetween" / "frames"
WIN.update({n: INB / f"{n}.png" for n in ("S2-14ab-hand-1", "S2-14ab-hand-2", "S2-14bc-touch-1", "S2-14bc-touch-2")})
LIPS = json.load(open(HERE / "step2" / "lipsync" / "states.json"))


def f24(t):
    """The 24 fps frame whose time span covers t (the patches are timed in 24 fps frames)."""
    return int(math.floor(t * 24 + 1e-6))


def variant(name, t):
    """Per-frame pictures: Mom's mouth on S2-11b; the sobs drawing on S2-16c."""
    if name == "S2-11b":
        i = f24(t) - LIPS["first_frame"]
        if 0 <= i < len(LIPS["states"]) and LIPS["states"][i]:
            return f"S2-11b-m{LIPS['states'][i]}"
    if name == "S2-16c":
        key = SOBS_BY_FRAME().get(f24(t))
        if key:
            return f"sobs|{key[0]}|{key[1]}"
    return name


_sobs = {}


def SOBS_BY_FRAME():
    if "by" not in _sobs:
        sch = json.load(open(HERE / "sobs" / "work" / "final-schedule.json"))
        by = {r["frame"]: (r["clip"], r["model_frame"]) for r in sch["rows"]}
        for k in range(round(24.75 * 24), sch["rows"][0]["frame"]):     # as sobs/render.py: the rest drawing first
            by[k] = (sch["rows"][0]["clip"], sch["rows"][0]["model_frame"])
        _sobs["by"] = by
    return _sobs["by"]


def sobs_plate(clip, i):
    """S2-16c (window-corrected) with the model drawing i of clip inside the sobs body mask."""
    if "lib" not in _sobs:
        sys.path.insert(0, str(HERE / "sobs"))
        import lib as SL
        _sobs["lib"], _sobs["clips"] = SL, {}
    SL = _sobs["lib"]
    if clip not in _sobs["clips"]:
        _sobs["clips"][clip] = SL.Clip(HERE / "sobs" / clip)
    C = _sobs["clips"][clip]
    out = np.asarray(Image.open(frame_path("S2-16c")).convert("RGB"), np.float32).copy()
    m3 = C.m[..., None]
    crop = out[SL.Y0:SL.Y1, SL.X0:SL.X1]
    out[SL.Y0:SL.Y1, SL.X0:SL.X1] = crop * (1 - m3) + C.frames[i] * m3
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))


def frame_path(name):
    return WIN.get(name, FRAMES / f"{name}.png")
SHARP = {"S2-10": HERE / "plates" / "S2-10-x2.png",   # S2-10 is unchanged by the rain fix
         "S2-13a": HERE / "plates" / "door10" / "S2-13a-f.png",     # v10: 13b's face on 13a (one face, shot 4)
         "S2-13a1": HERE / "plates" / "door10" / "S2-13a1-f.png", "S2-13a2": HERE / "plates" / "door10" / "S2-13a2-f.png",
         "S2-13b": HERE / "plates" / "door10" / "S2-13b-a.png"}   # Real-ESRGAN x2 (anime model) for the close hair framing


def _inner(im):
    pw, ph = im.size
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    return (pw - bw) / 2, (ph - bh) / 2, bw, bh


def _canvas_12():
    b = Image.open(frame_path("S2-12b")).convert("RGB")
    a = Image.open(frame_path("S2-12a")).convert("RGB")
    ox, oy, bw, bh = _inner(b)
    S = CANVAS_SCALE
    big = b.resize((round(b.size[0] * S), round(b.size[1] * S)), Image.LANCZOS)
    x0 = round((ox + bw * BOX_12A[0] / 100) * S)
    y0 = round((oy + bh * BOX_12A[1] / 100) * S)
    w = round(bw * BOX_12A[2] / 100 * S)
    h = round(w * a.size[1] / a.size[0])
    a2 = a.resize((w, h), Image.LANCZOS)
    m = Image.new("L", (w, h), 0)
    f = 48  # feather (canvas px)
    m.paste(255, (f, f, w - f, h - f))
    m = m.filter(ImageFilter.GaussianBlur(f / 2.5))
    big.paste(a2, (x0, y0), m)
    return big


def plate(name):
    if name not in _cache:
        if name == "S2-12ab":
            im = _canvas_12()
        elif name.startswith("sobs|"):
            _, clip, i = name.split("|")
            im = sobs_plate(clip, int(i))
        elif name in SHARP:
            im = Image.open(SHARP[name]).convert("RGB")
        else:
            im = Image.open(frame_path(name)).convert("RGB")
        _cache[name] = (im, *_inner(im))
    return _cache[name]


def render_plate(name, box):
    im, ox, oy, bw, bh = plate(name)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      np.float32)


# ---- camera profiles (u over the shot's visible span 0..1)
def hermite(x, s0, s1):
    """0 to 1 with start slope s0 and end slope s1 (in units of the average speed)."""
    return (-2 * x ** 3 + 3 * x ** 2) + s0 * (x ** 3 - 2 * x ** 2 + x) + s1 * (x ** 3 - x ** 2)


def profile(kind, x):
    x = min(1.0, max(0.0, x))
    if kind == "lin":
        return x
    if kind == "open":      # still 0.4 s, then the pull back from rest, arriving at about 3% a second at the join
        x0 = HOLD0 / OPEN_SPAN
        return 0.0 if x < x0 else hermite((x - x0) / (1 - x0), 0.0, 0.55)
    if kind == "reveal":    # the zoom out from his eyes: slow out of the eyes, steady, slowing to the cut (never 0)
        return 0.6 * (0.5 - 0.5 * math.cos(math.pi * x)) + 0.4 * x
    raise ValueError(kind)


def cam_box(cam, kind, u):
    """Log-zoom interpolation of the box width, linear position: one steady-feeling move."""
    f, e = cam
    uu = profile(kind, u)
    w = f[2] * (e[2] / f[2]) ** uu
    x = f[0] + (e[0] - f[0]) * uu
    y = f[1] + (e[1] - f[1]) * uu
    return [x, y, w, w]


SHOTS = []


def shot(n, plates, cam, kind="lin", fades=(), subj=None, note=""):
    SHOTS.append(dict(n=n, plates=plates, cam=cam, kind=kind, fades=list(fades), start=T[n - 1], end=T[n],
                      subj=subj, note=note))


HOLD0 = 0.4
OPEN_SPAN = vis(T[0], T[1], True)[1] - 0.0  # shot 1's visible span

# Subject points (plate %), measured on the frames (work/grid.jpg)
HEAD10 = (44.5, 32.0)        # S2-10 his head (DETAILS: whole plate)
HEAD11 = (35.5, 45.0)        # S2-11a/c his head (from behind)
EYES12 = (60.5, 40.2)        # eyes midpoint in S2-12b percent (= centre of S2-12a)
FACE12 = (51.0, 40.0)        # S2-12b his face
FACE13 = (43.0, 19.0)        # S2-13a/b her face
HEADS16 = (50.0, 25.5)       # S2-16a midpoint of the two heads
HEADS14 = (11.0 + 0.5 * 77.5, 3.6 + 0.255 * 77.5)  # the same screen point in S2-14c through the registered box

# 1 S2-10: the match on his hair (Scene 1 v8's framing), the in-motion turned round into the zoom out to the room
M_BOX = [9.54, 5.36, 71.06, 71.06]           # v5: registered on Scene 1 v9 at 1.24
M_IN = math.log(1.24) / (36.42 - 32.50)    # Scene 1 v10's zoom-in rate at the cut (log-zoom per second, 5.5%)
M_TT = 0.5                        # the turn: +M_IN to -M_OUT (cosine)
M_TE = 1.0                        # the last second: -M_OUT eases to -M_VEND
M_VEND = 0.04
M_ZEND = 1.10                     # zoom at the end of shot 1's visible span (shot 2 starts at 1.10 too)
M_FX = M_BOX[0] + 0.5 * M_BOX[2]  # plate x on the screen centre: Scene 1's zoom focus is the top centre of the screen
_T = vis(T[0], T[1], True)[1]
_L = math.log(M_ZEND / (100 / M_BOX[2]))
_E = _T - M_TE
M_OUT = (M_IN * M_TT / 2 - M_VEND * M_TE / 2 - _L) / (M_TT / 2 + (_E - M_TT) + M_TE / 2)   # zoom-out speed (> 0)


def _ramp(a, b, d, t):
    """Integral over [0, t] of a cosine ramp from a to b over d."""
    u = t / d
    return a * t + (b - a) * d / 2 * (u - math.sin(math.pi * u) / math.pi)


def match_logzoom(t):
    """log(zoom / zoom0): the turn (+M_IN to -M_OUT over M_TT), -M_OUT, then ease to -M_VEND over the last M_TE."""
    if t <= M_TT:
        return _ramp(M_IN, -M_OUT, M_TT, t)
    v = _ramp(M_IN, -M_OUT, M_TT, M_TT)
    if t <= _E:
        return v - M_OUT * (t - M_TT)
    return v - M_OUT * (_E - M_TT) + _ramp(-M_OUT, -M_VEND, M_TE, t - _E)


_LZ_MIN = min(match_logzoom(k / 100) for k in range(int(_T * 100) + 1))


def match_box(t):
    """While the shot turns round the focus is Scene 1's (top centre of the screen); as it zooms out the box slides
    toward the full plate (share of the zoom out done), clamped inside the plate."""
    lz = match_logzoom(t)
    w = M_BOX[2] / math.exp(lz)
    f = max(0.0, min(1.0, (min(lz, 0.0)) / _LZ_MIN)) if _LZ_MIN < 0 else 0.0
    w_end = 100 / M_ZEND
    if lz > 0:   # the turn: Scene 1's focus (top centre of the screen)
        x = M_FX - 0.5 * w
    else:        # the zoom out: one straight drift to the end box, no back and forth
        x = M_BOX[0] + ((100 - w_end) / 2 - M_BOX[0]) * f
    y = M_BOX[1] * (1 - f) + (100 - w_end) * 0.35 * f
    return [min(max(x, 0.0), 100 - w), min(max(y, 0.0), 100 - w), w, w]


shot(1, ["S2-10"], (M_BOX, match_box(_T)), kind="lin", subj=(HEAD10, HEAD10),
     note="HARD match cut on his hair from Scene 1 v10 (its 36.42): S2-10 (sharp x2 plate) at the same framing (zoom 1.407, "
          "registered). Scene 1's slow push (5.5% a second) turns round in 0.5 s into a gentle zoom out to the "
          "room (about 8% a second), easing to about 4% a second at the soft cut. Her steps from 2.4.")
# 2 S2-11a -> b (door half open) -> c (head lifts); pull back 1.10 to 1.00, continuing shot 1's direction
s2_from = aim(HEAD11, 1.10, (44.0, 33.0))
def hard(seq, frames):
    """Hard swaps on 24 fps frames: plate k -> k+1 from frames[k] (a swap over 0.01 frame, as the door)."""
    return [(k + seq, k + seq + 1, f / 24 - 0.001, 0.01) for k, f in enumerate(frames)]


shot(2, ["S2-11a", "S2-11b", "S2-11c"], (s2_from, FULL),
     fades=hard(0, [120, 187]), subj=(HEAD11, HEAD11),
     note="Wide from behind him, the shut door ahead. Her steps stop 3.70; latch 4.40; a to b (the door half open, "
          "Mother in the gap) 4.66 to 5.08 (10 fr) inside the hinge 4.52 to 5.30. Her line 5.70 to 7.51 on b. No "
          "answer. v10: the door half-opens as ONE hard swap 11a > 11b on the creak 5.00; her lip flap 5.79 to 7.50; his "
          "head lifts as ONE hard step 11b > 11c at 7.79 (the turn cloth on it), held to the cut on the action.")
# 3 S2-12a (inside 12b) zoom out to S2-12b: from the eyes (1.05 on 12a = 3.00 on 12b) to the face at 1.25
s3_from = at_zoom(CANVAS_SCALE * 1.05, *EYES12)
s3_to = aim(EYES12, 2.30, (50.0, 45.0))  # out from the eyes, eyes drifting up to 45% (eye trace to her face at 12.9)
shot(3, ["S2-12ab"], (s3_from, s3_to), kind="lin", subj=(EYES12, EYES12),
     note="Cut on action into his eyes (S2-12a, sharp, inside S2-12b), eyes full, nothing falls. v2: one steady, calm "
          "zoom out 3.00 to 2.30 in S2-12b's frame (5.5% a second): eyes, then brows and nose; the face comes in "
          "shot 5. The held breath 10.36 mid-move. No blink.")
# 4 S2-13a -> b (door fully open); push 1.06 to 1.14 toward her face
DOOR = [14.125, 14.25, 14.3333]  # v10: a1 3 fr, a2 2 fr, 13b from frame 344 (eased: leaf 264 > 167 > 88 > 0 px)
HARD = 0.01                       # a swap over 0.01 frame = a hard cut on the frame at/after its time (24 and 30 fps)
shot(4, ["S2-13a", "S2-13a1", "S2-13a2", "S2-13b"], (aim(FACE13, 1.06, (46.0, 22.0)), aim(FACE13, 1.14, (46.0, 26.0))),
     fades=[(0, 1, DOOR[0] - 0.001, HARD), (1, 2, DOOR[1] - 0.001, HARD), (2, 3, DOOR[2] - 0.001, HARD)],
     subj=(FACE13, FACE13),
     note="Mother in the half-open door meets his eyes; she does not ask again. The door opens fully as HARD swaps "
          "(no dissolve), v10 with ONE face (13b's) for the whole shot: 13a > a1 at 14.125 (3 fr) > a2 at 14.25 (2 fr) > "
          "13b at 14.333, on the hinge (14.12 to 14.37) and the bangle (14.10). Soft cut back to him on her steps.")
# 5 (v2) S2-12b again: his face while her steps come; slow push 1.25 to 1.30
shot(5, ["S2-12ab"], ([11.0, 10.0, 80.0, 80.0], at_zoom(1.30, 51.0, 47.0)), subj=(EYES12, EYES12),
     note="v2: back to HIS face (S2-12b) as her steps come (14.76, 15.31, 15.84, 16.34): he hears her coming. Slow "
          "push 1.25 to 1.30. One picture, no change.")
# 5 S2-14a -> b (hand rises) -> c (hand on his shoulder, fingers let go); push 1.06 to 1.29, landing on 16a's framing
s5_to = at_zoom(1.14, 47.0, 50.0)   # v10: a slow push 1.06 to 1.14 (the 16a cut is a clear size change, not registered)
shot(6, ["S2-14a", "S2-14ab-hand-1", "S2-14b"],
     (at_zoom(1.06, 47.0, 50.0), s5_to),
     fades=hard(0, [462, 465]),
     subj=(HEADS14, HEADS14),
     note="Front two-shot, she has just sat beside him (soft cut, fully in on the bed creak 16.87). Silence to 19.26. a to b "
          "Her hand rises through ONE drawn in-between (r40, 19.25, 3 fr), 14b from 19.375 (hard swaps). v10: no "
          "14c; the soft cut at 20.17 goes to the closer camera on S2-16a, where her hand lands on his shoulder.")
# 6 S2-16a -> b (temple to her shoulder) -> c (END, her hand on his head); push 1.00 to 1.16 to the end
shot(7, ["S2-16a", "S2-16b", "S2-16bc-lean-1", "S2-16bc-lean-2", "S2-16c"],
     (at_zoom(1.18, 50.0, 42.0), at_zoom(1.30, 50.0, 36.0)),
     fades=hard(0, [587, 595, 597, 599]), subj=(HEADS16, (45.0, 30.0)),
     note="The same two-shot a little closer (registered on the two heads). a to b (he gives way, temple on her "
          "shoulder) v10: a clean cut on the action 16a > 16b at 24.458 on head_to_shoulder; then l50 24.792, l85 "
          "24.875, 16c from 24.958 (hard swaps on twos), before his first catch 25.11. His shoulders cry on the two catches and breathe after them "
          "(the video-model drawings, sobs/). c holds under the catches 25.11, 25.91 and her breath 26.66 to "
          "the end 30.76 with one slow push that never stops (Scene 3 dissolves from S2-16c).")

PLATES_DROPPED = [("S2-15a", "her hand on his shoulder, he holds it (Sourabh: dropped; 14c holds through the swallow)"),
                  ("S2-15b", "eyes fuller, jaw tighter (dropped)"),
                  ("S2-16d", "settled, her cheek on his hair (dropped; the end is 16c)"),
                  ("S2-16e", "her eyes closed (dropped)")]

SWAPS = [(s["n"], st, st + fr * FR) for s in SHOTS for _, _, st, fr in s["fades"]]
EXEMPT = {(2, round(187 / 24 - 0.001, 2))}  # the head lift (one hard step) runs into the cut on action
for n, a, b in SWAPS:
    if (n, round(a, 2)) in EXEMPT:
        continue
    for c, x, *_ in JOINS:
        ja, jb = c - x / 2, c + x / 2
        assert b <= ja - 0.5 + 1e-3 or a >= jb + 0.5 - 1e-3, f"shot {n} swap {a:.2f}-{b:.2f} too near join {c}"
for s in SHOTS:  # every box inside its plate
    for bx in s["cam"]:
        assert -1e-6 <= bx[0] <= 100 - bx[2] + 1e-6 and -1e-6 <= bx[1] <= 100 - bx[3] + 1e-6, (s["n"], bx)


def ease_io(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def box_at(s, t):
    if s["n"] == 1:
        return match_box(t)
    a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(SHOTS))
    return cam_box(s["cam"], s["kind"], (t - a) / (b - a))


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, fr in s["fades"]:
        k = ease_io((t - st) / (fr * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    return w


def render_shot(s, t):
    box = box_at(s, t)
    img = None
    for name, k in zip(s["plates"], weights(s, t)):
        if k <= 1e-4:
            continue
        a = render_plate(variant(name, t), box) * k
        img = a if img is None else img + a
    return img


def frame(t):
    t = min(t, SCENE_END - 1e-6)
    out = None
    for i, s in enumerate(SHOTS):
        a, b = vis(s["start"], s["end"], i == 0, i == len(SHOTS) - 1)
        if not (a <= t < b):
            continue
        k = 1.0
        xa, xb = xd(s["start"]), xd(s["end"])
        if i > 0 and t < s["start"] + xa / 2:
            k = ease_io((t - a) / xa)
        if i < len(SHOTS) - 1 and t > s["end"] - xb / 2:
            k = min(k, 1 - ease_io((t - (s["end"] - xb / 2)) / xb))
        if k <= 1e-4:
            continue
        im = render_shot(s, t) * k
        out = im if out is None else out + im
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


# ---- numbers (research Part 2 checklist)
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
    motion, trace = [], []
    for s in SHOTS:
        a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(SHOTS))
        f, e = s["cam"]
        span = b - a
        motion.append(dict(shot=s["n"], zoom=[round(zoom(f), 3), round(zoom(e), 3)],
                           log_zoom_pct_s=round(math.log(zoom(e) / zoom(f)) / span * 100, 1),
                           drift_pct_s=round(math.dist(centre(f), centre(e)) / span, 1)))
    for k in range(len(SHOTS) - 1):
        so, si = SHOTS[k], SHOTS[k + 1]
        c = JOINS[k][0]
        eo = screen(so["subj"][1], box_at(so, c))
        ei = screen(si["subj"][0], box_at(si, c))
        trace.append(dict(join=c, kind=JOINS[k][2], out=[round(v, 1) for v in eo], into=[round(v, 1) for v in ei],
                          jump=round(math.dist(eo, ei), 1)))
    n = len(JOINS) + len(SWAPS)
    return dict(changes=n, joins=len(JOINS), swaps=len(SWAPS), seconds_per_change=round(SCENE_END / n, 2),
                mid_blend_share=round(mid / SCENE_END, 3),
                clean_under_1s=[[round(a, 2), round(b, 2)] for a, b in clean if b - a < 1.0],
                shortest_clean=round(min(b - a for a, b in clean), 2), motion=motion, eye_trace=trace)


def write_json():
    rows = []
    for s in SHOTS:
        a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(SHOTS))
        rows.append(dict(shot=s["n"], plates=s["plates"], start=round(s["start"], 3), end=round(s["end"], 3),
                         length=round(s["end"] - s["start"], 3), visible=[round(a, 3), round(b, 3)],
                         frames=[round(a * 24), round(b * 24)],
                         cam=dict(start=[round(v, 2) for v in s["cam"][0]], end=[round(v, 2) for v in s["cam"][1]],
                                  profile=s["kind"]),
                         swaps=[dict(frm=s["plates"][i], to=s["plates"][j], start=round(st, 3),
                                     end=round(st + fr * FR, 3), frames=fr) for i, j, st, fr in s["fades"]],
                         note=s["note"]))
    json.dump(dict(scene="Thoda Waqt S2", step="1 (slideshow)", fps=24, scene_end=SCENE_END, mixing="plain sRGB",
                   audio=str(AUDIO.relative_to(PROJ)),
                   joins=[dict(centre=round(c, 3), length=round(x, 3), start=round(c - x / 2, 3),
                               end=round(c + x / 2, 3), kind=k, why=why) for c, x, k, why in JOINS],
                   metrics=metrics(), shots=rows,
                   plates_dropped=[dict(id=a, why=b) for a, b in PLATES_DROPPED],
                   note="Times are join centres. Boxes are percent of each plate's 9:16 area (S2-12ab = S2-12b's "
                        "frame). Built by build_slideshow_v1.py."),
              open(HERE / "timing-shots-v11.json", "w"), indent=1)


# ---- v11: Scene 2 blinks (anim/blinks/S2, EVENTS v2: 3 places): only the eyes change, on top of every other layer
sys.path.insert(0, str(PROJ / "anim/blinks/S2"))
import s2_blinks                                           # noqa: E402
s2_blinks.install(globals())     # wraps variant() and plate()


def main():
    write_json()
    m = metrics()
    print(json.dumps({k: v for k, v in m.items()}, indent=None))
    if "--json-only" in sys.argv:
        return
    if "--still" in sys.argv:
        t = float(arg("--still", 0))
        Image.fromarray(frame(t)).save(HERE / "work" / f"still_{t:.2f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:04d}.png")
        return
    nframes = round(SCENE_END * RFPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(RFPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
         str(OUT)], stdin=subprocess.PIPE)
    for n in range(nframes):
        enc.stdin.write(frame(n / RFPS).tobytes())
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
