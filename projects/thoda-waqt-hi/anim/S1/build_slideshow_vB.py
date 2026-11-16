"""Thoda Waqt S1, version B ROUGH preview: the director's 6-shot cut (anim/S1/RECUT-PLAN.md).

Base: build_slideshow_v2.py (same LANCZOS float-box renderer, eases, encoder). Brief: ANIM-BRIEF-S1-VERSION-B.md.
Every join a dissolve (its own length, from the plan), every shot one slow eased push.

Shot 6 (22.00 to 36.67) is ONE camera, defined in S1-08a pixel units (scale S, bottom edge, centre x):
  * S1-09a..f come from the 3x2 sequence sheet s1-recut/frames/S1-09seq.png (placeholder: each panel is only
    ~552x467 px, so the 9:16 window is ~4x to 5x upscaled and soft). The same camera is mapped onto every panel
    with one fixed similarity (his head and kneel height in panel f matched to S1-08a), so the window does not
    jump between panels.
  * The sheet's widest 9:16 window equals S = 0.85 of S1-08a (plan wants 0.76: the sheet is too short).
  * S1-08a takes over by a dissolve once S reaches 1.0 (about 28 s; f holds from 25.5 anyway).
  * S1-09g/h do not exist: the grip uses S1-08b (dissolve from 31.0, its hands grip); S1-08c is NOT used, because
    the plan's end frame is wider than 08c and reaching it would double the push speed in the last 5 s.

Writes timing-shots-vB.json and S1-slideshow-vB.mp4 (1080x1920, 24 fps, H.264 + AAC, the final audio).
Run:  .venv-parler/bin/python build_slideshow_vB.py [--json-only] [--strip T0 T1] [--stills]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
BOARD = PROJ / "board"
RECUT = PROJ / "s1-recut/frames"
AUDIO = PROJ / "audio/S1/S1-FINAL-snehithane.wav"
OUT = HERE / "S1-slideshow-vB.mp4"
W, H, FPS = 1080, 1920, 24
FR = 1 / FPS

tj = json.load(open(PROJ / "audio/S1/timing.json"))
SCENE_END = tj["total"]  # 36.67
BEAT = tj["beats"]
FULL = [0.0, 0.0, 100.0, 100.0]

# joins (centre, dissolve length) from RECUT-PLAN.md section 1
JOINS = [(3.00, 0.5), (10.40, 0.4), (13.05, 0.33), (17.12, 0.6), (22.00, 0.6)]
BOUNDS = [0.0] + [j[0] for j in JOINS] + [SCENE_END]


def toward(s, cx=50.0, cy=50.0):
    w = 100.0 / s
    x = min(max(cx - w / 2, 0.0), 100 - w)
    y = min(max(cy - w / 2, 0.0), 100 - w)
    return [x, y, w, w]


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(len(a))]


def ease(kind, x):
    x = min(1.0, max(0.0, x))
    c = 0.5 - 0.5 * math.cos(math.pi * x)
    if kind == "inout":
        return c
    return 0.5 * x + 0.5 * c  # "soft": keeps moving through the dissolves


def vis(i):
    """Visible span of shot i (0-based): from its join-in start to its join-out end."""
    a = BOUNDS[i] - (JOINS[i - 1][1] / 2 if i > 0 else 0.0)
    b = BOUNDS[i + 1] + (JOINS[i][1] / 2 if i < len(JOINS) else 0.0)
    return a, b


# ---------------- plates ----------------
_cache = {}


def load(name):
    if name not in _cache:
        src = RECUT / f"{name}.png" if (RECUT / f"{name}.png").exists() else BOARD / "frames" / f"{name}.png"
        _cache[name] = Image.open(src).convert("RGB")
    return _cache[name]


def render_pct(name, box):
    """box in percent of a 9:16 plate (all board frames are 941x1672)."""
    im = load(name)
    pw, ph = im.size
    x, y, w, h = box
    return np.asarray(im.resize((W, H), Image.LANCZOS,
                                box=(pw * x / 100, ph * y / 100, pw * (x + w) / 100, ph * (y + h) / 100)),
                      dtype=np.float32)


# ---- shot 6 camera (S1-08a pixel units, plate 941x1672) ----
P08W, P08H = 941.0, 1672.0
SHEET = "S1-09seq"
PANEL = {k: o for k, o in zip("abcdef", [(3, 2), (560, 2), (1117, 2), (3, 472), (560, 472), (1117, 472)])}
PW_, PH_ = 552.0, 467.0
# similarity S1-08a px -> panel px: his head centre (08a 440,640 = panel f 272,233); crown-to-knees 995 px
# in 08a = 235 px in panel f
K = 235.0 / 995.0
H08 = (440.0, 640.0)
HP = (272.0, 233.0)
C6_T0, C6_T1 = BEAT["knees_give"] - 2.17, SCENE_END - 0.5      # 22.00 to 36.17, then still
S0, S1 = 0.85, 1.25
BOT0 = H08[1] + (465.0 - HP[1]) / K       # sheet bottom row 465 in 08a px (about 1623)
BOT1 = 0.94 * P08H                        # end: bottom 94% (head 30% down, fists ~78% at S 1.25)
CX0 = H08[0] + (255.0 - HP[0]) / K        # window centred a bit left of him (keeps the gate)
CX1 = 0.51 * P08W                         # end box x 11% to 91%


def cam6(t):
    u = ease("inout", (t - C6_T0) / (C6_T1 - C6_T0))
    s = S0 + (S1 - S0) * u
    w, h = P08W / s, P08H / s
    b = BOT0 + (BOT1 - BOT0) * u
    cx = CX0 + (CX1 - CX0) * u
    return s, (cx - w / 2, b - h, w, h)   # x, y, w, h in 08a px


def render_sheet(panel, t):
    _, (x, y, w, h) = cam6(t)
    px = HP[0] + (x - H08[0]) * K
    py = HP[1] + (y - H08[1]) * K
    pw, ph = w * K, h * K
    px = min(max(px, 0.0), PW_ - pw)
    py = min(max(py, 0.0), PH_ - ph)
    ox, oy = PANEL[panel]
    im = load(SHEET)
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(ox + px, oy + py, ox + px + pw, oy + py + ph)),
                      dtype=np.float32)


def render_08a(t):
    _, (x, y, w, h) = cam6(t)
    w, h = min(w, P08W), min(h, P08H)
    x = min(max(x, 0.0), P08W - w)
    y = min(max(y, 0.0), P08H - h)
    return render_pct("S1-08a", [x / P08W * 100, y / P08H * 100, w / P08W * 100, h / P08H * 100])


# ---------------- shots ----------------
SHOTS = []


def shot(n, ids, plates, fades, note, cam=None):
    """plates: names; fades: [(from_idx, to_idx, abs_start, frames)]; cam: (from_box, to_box) or None (shot 6)."""
    SHOTS.append(dict(n=n, ids=ids, plates=plates, fades=fades, note=note, cam=cam))


shot(1, ["S1-01"], ["S1-01"], [],
     "Two-shot from behind her, her line 0.35 to 2.38. One slow push 1.00 to 1.08 toward him (left third). "
     "Dissolve 0.5 s at 3.00.", (FULL, toward(1.08, 28, 35)))
shot(2, ["S1-03a", "S1-03c", "S1-03d"], ["S1-03a", "S1-03c", "S1-03d"],
     [(0, 1, 4.30, 12), (1, 2, 8.70, 12)],
     "His face, frozen. 'Bhool jao mujhe' 3.87 to 4.98 lands on S1-03a (NEW, eyes only); a to c on 'mujhe' "
     "4.30 to 4.80 (12 fr, only the eyes change). His line 6.71 to 10.14 on c; c to d at 8.70 (12 fr) for the "
     "line's end, as v2. One slow push 1.00 to 1.14 over the whole shot. Dissolve 0.4 s at 10.40.",
     (FULL, toward(1.14, 45, 35)))
shot(3, ["S1-03ha", "S1-03hb", "S1-03hc"], ["S1-03ha", "S1-03hb", "S1-03hc", "S1-03hb"],
     [(0, 1, 10.70, 12), (1, 2, BEAT["her_shrug"] - 2 * FR, 5), (2, 3, BEAT["her_shrug"] + 3 * FR, 7)],
     "From behind his hand. No answer: the hand lifts toward her sleeve 10.70 to 11.20 (ha to hb, 12 fr) and "
     "stays. 'Kaha tha to?' 11.42 to 12.30. Her shrug on 'to?': hb to hc (NEW) in 5 fr around 12.02, back in "
     "7 fr. Push 1.00 to 1.05 toward the gap between his fingers and her. Dissolve 0.33 s at 13.05.",
     (FULL, toward(1.05, 42, 32)))
shot(4, ["S1-04ea", "S1-04en"], ["S1-04ea", "S1-04en"], [(0, 1, 14.50, 14)],
     "Only his eyes. 'Ab mann badal gaya' 13.22 to 14.45; the light leaves them at 14.50 (ea to en, 14 fr); "
     "then 2.6 s of nothing. Push 1.00 to 1.06. Dissolve 0.6 s at 17.12 into what they see.",
     (FULL, toward(1.06, 50, 50)))
shot(5, ["S1-05pa", "S1-05pb", "S1-05pc"], ["S1-05pa", "S1-05pb", "S1-05pc"],
     [(0, 1, 18.60, 18), (1, 2, BEAT["her_gone"] - 5 * FR, 14)],
     "From behind the same hand: she walks away down the lane. pa to pb (she further, the hand starts to sink) "
     "18.60 (18 fr); pb to pc (the dark takes her, fingers close on nothing) 21.11 to 21.70 (14 fr). "
     "Push 1.00 to 1.08 down the lane. Dissolve 0.6 s at 22.00.",
     (FULL, toward(1.08, 58, 40)))
SHEET_FADES = [  # (from, to, start, frames) on the plan's times
    ("a", "b", 22.90, 19),   # head sinks 22.9 to 23.7
    ("b", "c", 24.00, 6),    # knees soften by 24.25
    ("c", "d", 24.30, 4),    # the drop
    ("d", "e", 24.50, 2),    # knees land on the splash 24.57 (hard stop)
    ("e", "f", 24.62, 21),   # sits back, hands to thighs, at rest 25.5
]
X08A = (27.70, 20)   # sheet f -> S1-08a once the camera reaches S 1.0 (27.70 to 28.53)
X08B = (31.00, 16)   # S1-08a -> S1-08b: the grip (his cry starts 30.52)
shot(6, ["S1-09a..f (sheet)", "S1-08a", "S1-08b"], ["sheet-a", "sheet-b", "sheet-c", "sheet-d", "sheet-e",
                                                     "sheet-f", "S1-08a", "S1-08b"],
     [(i, i + 1, st, fr) for i, (_, _, st, fr) in enumerate(SHEET_FADES)]
     + [(5, 6, X08A[0], X08A[1]), (6, 7, X08B[0], X08B[1])],
     "The collapse as one camera, one eased push 0.85 to 1.25 (S1-08a units) from 22.00 to 36.17, then still. "
     "ROUGH: a to f are crops of the sequence sheet (same window in every panel), upscaled about 4.5x, so soft. "
     "a stands (22.0), head sinks 22.9 to 23.7, knees give 24.17, land on the splash 24.57, sits back to 25.5. "
     "Sheet f dissolves into the approved S1-08a 27.70 to 28.53 (head matched). Tear lands 30.37 (later layer). "
     "Grip: S1-08a to S1-08b 31.00 (16 fr; stands in for S1-09g, a closer drawing, so a small size step), "
     "08b then pushes 1.00 to 1.08 to 36.17 and holds (stands in for S1-09h). S1-08c not used.",
     None)


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, fr in s["fades"]:
        k = ease("inout", (t - st) / (fr * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    return w


def render_layer(s, i, name, t):
    a, b = vis(i)
    if s["cam"] is not None:
        if i == len(SHOTS) - 1:
            b = SCENE_END - 0.5
        return render_pct(name, lerp(s["cam"][0], s["cam"][1], ease("soft", (t - a) / (b - a))))
    if name.startswith("sheet-"):
        return render_sheet(name[-1], t)
    if name == "S1-08a":
        return render_08a(t)
    # S1-08b: its own slow push from the grip to the end, then still
    u = ease("inout", (t - X08B[0]) / (C6_T1 - X08B[0]))
    return render_pct("S1-08b", lerp(toward(1.0, 45, 40), toward(1.08, 45, 40), u))


def render_shot(i, t):
    s = SHOTS[i]
    img = None
    for name, k in zip(s["plates"], weights(s, t)):
        if k <= 1e-4:
            continue
        a = render_layer(s, i, name, t) * k
        img = a if img is None else img + a
    return img


def frame(t):
    t = min(t, SCENE_END - 1e-6)
    out = None
    for i in range(len(SHOTS)):
        a, b = vis(i)
        if not (a <= t < b):
            continue
        k = 1.0
        if i > 0:
            c, d = JOINS[i - 1]
            if t < c + d / 2:
                k = ease("inout", (t - (c - d / 2)) / d)
        if i < len(JOINS):
            c, d = JOINS[i]
            if t > c - d / 2:
                k = min(k, 1 - ease("inout", (t - (c - d / 2)) / d))
        if k <= 1e-4:
            continue
        a_img = render_shot(i, t) * k
        out = a_img if out is None else out + a_img
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def write_json():
    rows = []
    for i, s in enumerate(SHOTS):
        st, en = BOUNDS[i], BOUNDS[i + 1]
        rows.append(dict(shot=s["n"], ids=s["ids"], start=st, end=en, length=round(en - st, 3),
                         join_in_s=JOINS[i - 1][1] if i else None, join_out_s=JOINS[i][1] if i < len(JOINS) else None,
                         plates=s["plates"],
                         dissolves=[{"from": s["plates"][a], "to": s["plates"][b], "start": round(x, 3), "frames": fr}
                                    for a, b, x, fr in s["fades"]], note=s["note"]))
    json.dump(dict(scene="Thoda Waqt S1", version="B (director's 6 shots, rough)", fps=FPS, scene_end=SCENE_END,
                   note="Shot times are join centres; each join is a dissolve of its own length (join_in_s). "
                        "Built by build_slideshow_vB.py from RECUT-PLAN.md.", shots=rows,
                   shot6_camera=dict(units="S1-08a scale", start=S0, end=S1, t0=C6_T0, t1=C6_T1,
                                     sheet_to_08a=X08A, grip_08b=X08B)),
              open(HERE / "timing-shots-vB.json", "w"), indent=1)


def main():
    write_json()
    if "--json-only" in sys.argv:
        return
    if "--strip" in sys.argv or "--stills" in sys.argv:
        d = HERE / "_strip_vB"
        d.mkdir(exist_ok=True)
        if "--stills" in sys.argv:
            ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1:]]
        else:
            i = sys.argv.index("--strip")
            ts = [n / FPS for n in range(round(float(sys.argv[i + 1]) * FPS), round(float(sys.argv[i + 2]) * FPS))]
        for t in ts:
            Image.fromarray(frame(t)).save(d / f"t{t:06.2f}.png")
        return
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", str(AUDIO)]).decode())
    nframes = round(dur * FPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
         str(OUT)], stdin=subprocess.PIPE)
    end_frame = round(SCENE_END * FPS)
    last = None
    for n in range(nframes):
        if n >= end_frame and last is not None:
            enc.stdin.write(last)
            continue
        last = frame(n / FPS).tobytes()
        enc.stdin.write(last)
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
