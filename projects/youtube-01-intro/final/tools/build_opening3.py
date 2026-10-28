"""Opening v3 picture: the v2 edit (hook-v5 to the slip, the floor shot where the ladle freezes by itself, the frozen
cuts from art/graded3) with motion design for smoothness (Sourabh 2026-10-28):
  - Camera flow: every cut's camera is integrated from velocities (pan px/s in output space, zoom per s). A cut starts
    at the velocity the previous cut had at the join and eases (sine in-out) into its own move, so motion carries
    across every dissolve; no move starts or stops dead (only the ladle's freeze is dead, on purpose; the camera then
    drifts 2 more frames and eases to a slow residual push, never fully still).
  - Transitions: 14 to 16 frame cross-dissolves timed inside the camera flow; a soft luma (light) wipe for the place change
    kitchen -> hallway (into S1-02i); a short zoom motion blur on both sides of the fast join into S1-02i.
  - Animation folders: <cut>-anim/ or <cut>-turn/ (numbered drawings + PLAY.txt: order, drawings per second, holds,
    loop or once, start) play over the cut's base still (see load_anim()); S1-02n holds its still after the turn.
  - Frozen air: a few static dust motes in the light in the floor shot (after the freeze) and the kitchen cuts; they
    only move with the camera.
  - One finish over everything (hook included): light monochrome film grain and a soft vignette.
  - Hero life: pose files <cut>-p2/-p3/-blink.png in art/graded3 (see pick()); no part warps ever.
  - Hair sway: a <cut>-hair/ folder (numbered frames + a rate note) replaces the base still, cycled at the noted rate
    under the same camera (see load_hair()); blinks on that cut only from matching hair blink frames.
Streams frames into ffmpeg; saves every cut's first/last frame, a 6-frame strip around each join, timeline.json.
Usage (from final/): .venv-parler/bin/python tools/build_opening3.py [name] [--floor-test]   (default opening-v3)
Sound: tools/build_opening2_mix.py [name]."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FPS, W, H = 30, 1920, 1080
HERE = Path(__file__).resolve().parent.parent          # final/
_args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] not in ("--join-test", "--frames-test")]
NAME = _args[0] if _args else "opening-v3"
WORK = HERE / f"render/{NAME}-work"; WORK.mkdir(parents=True, exist_ok=True)
P1 = Path("/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/127b58ce-6c3e-45c8-aac8-d1cb531e4cd1/scratchpad/"
          "p1/projects/everyday-ai-mummy-birthday-hi/video/assets/img/v9c")
FLOOR = P1 / "hk-floor-empty.png"
SPOON = HERE / "video/assets/img/v9c/hk-spoon.png"
G3 = "art/graded3"
HOOK_FRAMES = 205                                      # hook-v5 to its freeze point: the spoon just past the rim

# floor shot: the ladle falls 0.73 s, stops dead; colour drains 1.0 s (eased); 1.5 s hold
FALL, DRAIN = 22, 30
FLOOR_N = FALL + DRAIN + 45                           # 1.5 s hold after the drain
# QA v3 #1: freeze where it hangs in S1-02d/l/e: bowl about 1 to 1.5 ft above the tiles beside her shin, in the upper
# third of the frame (mat edge and her foot well below), the whole ladle in frame; 4 small drops close under the bowl
# as in those plates. At this scale the ladle is about one foot-length long, as it reads next to her foot in S1-02d.
SP_SCALE, SP_ROT = 0.30, (9.0, 0.0)          # QA v4 #5: 1.5x, the ladle's length against her foot as in d/l/e
BOWL = (0.29 * 1157 * SP_SCALE, 0.34 * 1124 * SP_SCALE)        # bowl centre from the sprite centre (1080-frame px)
_BOWL_STOP = (500, 642)        # bowl at the freeze (1080-frame px): about 1.3 ft above the tiles at her feet's depth,
                               # the whole (bigger) ladle in frame: output ~(890, 530)
SP_STOP = (_BOWL_STOP[0] - BOWL[0], _BOWL_STOP[1] - BOWL[1])   # sprite centre, 1080x1920 frame px
SP_START = (330, 170)
DROPS = [(-4, 30, 7), (12, 52, 5), (-10, 76, 5), (6, 104, 4)]
SHADOW = (495, 900)                                            # on the tiles below, at her feet's depth
CROP_Y = 342                   # band 342..949: the ladle's handle tip to her toes

# Camera specs. keys: (t s, vx px/s, vy px/s, zoom /s, blend s): from t the velocity eases (sine in-out) over `blend`
# to the new target; the first key blends from the incoming velocity. s0, c0: wished start scale and centre (the
# planner raises the scale / shifts the centre so the window never leaves the picture and never clamps).
# trans: (frames, kind) of the transition INTO the cut: "dis" cross-dissolve, "luma" light wipe; blur: zoom blur join.
# v6 (Sourabh: "it looks like he stops every time"): film grammar for one continuous walk.
#  - Transit shots (walk=True: S1-02c, d, e, i, ib) hold 1.2 to 1.5 s and the camera TRAVELS with him at walking
#    speed: a steady lateral track left to right in the kitchen (WALK_PX px/s), a steady forward track in the hallway
#    (WALK_Z per s). The velocity carries across every cut (the planner starts each shot at the previous one's speed).
#  - Cut on motion: hard cuts or 4-frame dissolves between transit shots, never long dissolves.
#  - Deliberate stops keep their length: S1-02l (he looks at Mummy: the camera decelerates into it), S1-02g (the
#    eye), S1-02m / S1-02n (the reveal).
#  - Footsteps: one steady clock (STEP_PERIOD) through the transit shots, pausing on the stops (see walk_steps()).
WALK_PX, WALK_Z = 70, 0.06
WALK = dict(walk=True, motes=True)
# v11 (Sourabh 2026-10-28): eye shot S1-02g cut; walking shots 0.8 to 0.9 s (was 1.2 to 1.5: "too much pause on
# each walking frame"); the look at Mummy S1-02l 1.8 s (was 3 s: "pause is also too much"). Pauses only where he sees.
CUTS = [
    dict(id="hook", src="render/hook-v5.mp4", n=HOOK_FRAMES),
    dict(id="S1-01g", src="floor", n=FLOOR_N, s0=1.0, c0=(0.47, 0.50),
         keys=[(0, 0, 0, 0.006, 0.0), ((FALL + 2) / FPS, 0, 0, 0.003, 0.5)]),
    # QA v6b #2: in c and d he walks TOWARD the camera: a forward push at walking speed (he grows as he comes),
    # not a sideways slide; S1-02c swaps base / -p2 (planted / lifted) on its steps when -p2 exists
    dict(id="S1-02c", src=f"{G3}/S1-02c.png", n=24, s0=1.02, c0=(0.50, 0.50), keys=[(0, 0, 0, WALK_Z, 0.4)], bob=True,
         trans=(6, "dis"), **WALK),                            # out of the freeze: the walk starts here
    dict(id="S1-02d", src=f"{G3}/S1-02d.png", n=24, s0=1.02, c0=(0.30, 0.50), keys=[(0, 0, 0, WALK_Z, 0.25)], bob=True,
         trans=(0, "cut"), **WALK),
    dict(id="S1-02l", src=f"{G3}/S1-02l.png", n=54, s0=1.0, c0=(0.46, 0.50), keys=[(0, 8, 0, 0.008, 0.7)],
         trans=(4, "dis"), motes=True),                        # stop: he looks at her; the camera eases down
    dict(id="S1-02e", src=f"{G3}/S1-02e.png", n=27, s0=1.05, c0=(0.44, 0.50), keys=[(0, WALK_PX, 0, 0.0, 0.3)],
         trans=(4, "dis"), **WALK),                            # walks on past her, left to right
    dict(id="S1-02i", src=f"{G3}/S1-02i.png", n=27, s0=1.0, c0=(0.50, 0.47), keys=[(0, 6, 0, WALK_Z, 0.3)],
         trans=(6, "dis"), **WALK),                            # hallway: forward track behind him
    dict(id="S1-02ib", src=f"{G3}/S1-02ib.png", n=24, s0=1.0, c0=(0.56, 0.50), keys=[(0, 10, 0, WALK_Z, 0.25)],
         trans=(0, "cut"), **WALK),
    dict(id="S1-02m", src=f"{G3}/S1-02m.png", n=90, s0=1.0, c0=(0.48, 0.48), keys=[(0, 3, 0, 0.012, 0.8)],
         trans=(6, "dis")),                                    # stop: in the room; the camera eases into the slow push
    dict(id="S1-02n", src=f"{G3}/S1-02n.png", n=120, hold_after_anim=90, cam_continue=True,
         keys=[(0, 3, 0, 0.012, 0.0), (0.6, 0, 0, 0.008, 1.2)], trans=(0, "same")),
    dict(id="S1-03", src=f"{G3}/S1-03.png", n=129, s0=1.0, c0=(0.46, 0.50), keys=[(0, -4, 0, 0.008, 1.0)],
         trans=(0, "cut")),
    dict(id="S1-03b", src=f"{G3}/S1-03b.png", n=108, s0=1.0, c0=(0.42, 0.45), keys=[(0, -3, 0, 0.008, 0.8)],
         trans=(0, "cut")),
]
STEP_PERIOD, STEP_FIRST = 0.5, 0.25                    # about 2 steps a second; first step 0.25 s into the walk


def walk_steps():
    """One walking clock: steps every STEP_PERIOD through consecutive transit shots (across their cuts); the clock
    pauses on a stop (S1-02l, S1-02g) and resumes where it left off when he walks on. Sets each cut's steps (s)."""
    phase = STEP_FIRST                                 # time to the next step
    for c in CUTS:
        if not c.get("walk"):
            continue
        d, t, st = c["n"] / FPS, phase, []
        while t < d - 1e-6:
            st.append(round(t, 3)); t += STEP_PERIOD
        c["steps"] = st
        phase = t - d


walk_steps()
STEP_POSE_STEPS = {}                   # (S1-02c-p2 art failed 2026-10-28: no pose swap; a camera bob instead)
BOB_PX, BOB_FRAMES = 7, 8              # whole-frame camera dip on each step (bob=True cuts): 7 px down and back, eased


def bob_dy(c, k):
    """Camera dip in output px at frame k: a half-sine of BOB_PX over BOB_FRAMES from each step (whole frame only)."""
    if not c.get("bob"):
        return 0.0
    dy = 0.0
    for st in c.get("steps", []):
        u = (k - st * FPS) / BOB_FRAMES
        if 0 <= u <= 1:
            dy += BOB_PX * np.sin(np.pi * u)
    return dy
LINE = {"S1-03": (0.3, 3.4), "S1-03b": (0.3, 2.9)}     # s into the cut while he talks
BLINKS = {"S1-03": [1.45, 3.9], "S1-03b": [3.25]}


def sine_io(t):
    t = min(max(t, 0.0), 1.0)
    return 0.5 - 0.5 * np.cos(np.pi * t)


# --- camera planning ---------------------------------------------------------------------------------------------
def velocities(keys, v_in, frames):
    """Per-frame target velocity (vx, vy, z): blends from the current velocity into each key's target."""
    out, cur = [], np.array(v_in, float)
    frm, tgt, t0, bl = cur.copy(), cur.copy(), 0.0, 0.0
    ki = 0
    for f in range(frames):
        t = f / FPS
        while ki < len(keys) and t >= keys[ki][0]:
            frm, tgt, t0, bl = cur.copy(), np.array(keys[ki][1:4], float), keys[ki][0], keys[ki][4]
            ki += 1
        w = 1.0 if bl <= 0 else sine_io((t - t0) / bl)
        cur = frm + (tgt - frm) * w
        out.append(cur.copy())
    return np.array(out)


def plan(cut, v_in, frames):
    """Scale and centre (source px) per frame for `frames` frames, fitted inside the picture without clamping."""
    v = velocities(cut["keys"], v_in, frames)
    s0, cx0, cy0 = cut["s0"], cut["c0"][0] * W, cut["c0"][1] * H
    for _ in range(60):
        s = np.empty(frames); x = np.empty(frames); y = np.empty(frames)
        sc, px, py = s0, 0.0, 0.0
        for f in range(frames):
            s[f], x[f], y[f] = sc, px, py
            vx, vy, z = v[f]
            sc *= 1 + z / FPS
            px += vx / FPS / sc; py += vy / FPS / sc
        if s.min() < 1.002:
            s0 *= 1.004 / s.min(); continue
        hw, hh = W / (2 * s), H / (2 * s)
        lox, hix = (hw - x).max(), (W - hw - x).min()
        loy, hiy = (hh - y).max(), (H - hh - y).min()
        if lox > hix or loy > hiy:
            s0 *= 1.01; continue
        ox, oy = min(max(cx0, lox), hix), min(max(cy0, loy), hiy)
        return s, x + ox, y + oy, v
    raise SystemExit(f"camera plan failed for {cut['id']}")


def crop(img, s, cx, cy):
    w, h = W / s, H / s
    return np.asarray(img.resize((W, H), Image.LANCZOS, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)),
                      np.float32)


# --- looks ---------------------------------------------------------------------------------------------------------
GREY_GAIN = 1.0


def grey(a):
    """Frozen look (as tools/grade_seg.py): neutral grey, frozen pixels' mean to 120 (gain 0.85 to 2.0), B x1.01."""
    g = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11)[..., None]
    return np.clip(g * GREY_GAIN * [1.0, 1.0, 1.01], 0, 255)


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rr = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / np.sqrt(2)
VIGNETTE = (1 - 0.16 * np.clip(rr, 0, 1) ** 2.4)[..., None]
grain_rng = np.random.default_rng(3)


def finish(a):
    """The same film finish on every frame: soft vignette + light monochrome grain."""
    g = grain_rng.normal(0, 3.2, (H // 2, W // 2)).astype(np.float32)
    g = np.asarray(Image.fromarray(g, "F").resize((W, H), Image.BILINEAR))[..., None]
    return a * VIGNETTE + g


def motes_layer(seed, n=28):
    """Static dust motes hanging in the light (alpha map in source px); denser in the upper, brighter half."""
    r = np.random.default_rng(seed)
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for _ in range(n):
        x, y = r.uniform(0, W), H * r.beta(1.6, 2.4)
        rad = r.uniform(1.2, 3.4); a = int(r.uniform(70, 150))
        d.ellipse((x - rad, y - rad, x + rad, y + rad), fill=a)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(1.3)), np.float32)[..., None] / 255


def add_motes(a, layer, k=1.0):
    return a + (250 - a) * layer * 0.55 * k


def zoom_blur(a, amt, steps=14):
    """Radial zoom blur around the frame centre (whole frame), amt = total scale spread."""
    if amt < 1e-4:
        return a
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    acc = np.zeros_like(a)
    for j in range(steps):
        s = 1 + amt * j / (steps - 1)
        acc += crop(im, s, W / 2, H / 2)
    return acc / steps


# --- floor shot ------------------------------------------------------------------------------------------------
panel = Image.open(FLOOR).convert("RGB")
K = panel.width / 1080
band = (0, CROP_Y * K, panel.width, CROP_Y * K + panel.width * 9 / 16)
plate = panel.crop(tuple(round(v) for v in band)).resize((W, H), Image.LANCZOS)
Z = W / 1080
spr = Image.open(SPOON).convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT)
spr_s = spr.resize((round(spr.width * SP_SCALE * Z), round(spr.height * SP_SCALE * Z)), Image.LANCZOS)


def spoon_at(f):
    t = min(max(f / FALL, 0.0), 1.0)
    y = SP_START[1] + (SP_STOP[1] - SP_START[1]) * t * t
    x = SP_START[0] + (SP_STOP[0] - SP_START[0]) * (1 - (1 - t) ** 2)
    return x * Z, (y - CROP_Y) * Z, SP_ROT[0] + (SP_ROT[1] - SP_ROT[0]) * t


def paste_spoon(base, x, y, a, alpha=1.0):
    r = spr_s.rotate(a, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        r.putalpha(r.split()[-1].point(lambda v: int(v * alpha)))
    base.alpha_composite(r, (int(round(x - r.width / 2)), int(round(y - r.height / 2))))


def paste_drops(im, x, y, a):
    d = ImageDraw.Draw(im)
    th = np.radians(-a)
    bx = x + (BOWL[0] * np.cos(th) - BOWL[1] * np.sin(th)) * Z
    by = y + (BOWL[0] * np.sin(th) + BOWL[1] * np.cos(th)) * Z
    for dx, dy, r in DROPS:
        cx, cy, q = bx + dx * Z, by + dy * Z, r * Z
        d.ellipse((cx - q, cy - q * 1.25, cx + q, cy + q), fill=(244, 236, 214, 255), outline=(96, 70, 48, 255),
                  width=max(2, int(q / 5)))
        d.ellipse((cx - q * 0.45, cy - q * 0.75, cx - q * 0.05, cy - q * 0.3), fill=(255, 255, 250, 255))


def shadow(f):
    t = min(max(f / FALL, 0.0), 1.0)
    m = Image.new("L", (W, H), 0)
    cx, cy = SHADOW[0] * Z, (SHADOW[1] - CROP_Y) * Z
    rx, ry = (230 - 50 * t) * Z / 1.78, (36 - 6 * t) * Z / 1.78
    ImageDraw.Draw(m).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=int(255 * 0.38 * t ** 1.5))
    return np.asarray(m.filter(ImageFilter.GaussianBlur(28)), np.float32)[..., None] / 255


_floor_cache = {}


def floor_frame(k):
    f = min(k, FALL)
    if f in _floor_cache:
        return _floor_cache[f]
    a = np.asarray(plate, np.float32) * (1 - shadow(f) * 0.75)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    if k < FALL:
        for lag, op in ((1.2, 0.22), (2.4, 0.11)):
            if f - lag > 0:
                paste_spoon(im, *spoon_at(f - lag), alpha=op)
    if f >= 12:                                        # drops show once the bowl is in frame (no specks before)
        paste_drops(im, *spoon_at(f))
    paste_spoon(im, *spoon_at(f))
    _floor_cache[f] = im.convert("RGB")
    return _floor_cache[f]


_fz = np.asarray(floor_frame(FALL), np.float32)
GREY_GAIN = float(np.clip(120.0 / max((_fz[..., 0] * 0.3 + _fz[..., 1] * 0.59 + _fz[..., 2] * 0.11).mean(), 1), 0.85, 2.0))
FLOOR_MOTES = motes_layer(101, 22)

if "--floor-test" in sys.argv:
    cam = plan(CUTS[1], CUTS[1]["keys"][0][1:4], FLOOR_N)
    ims = []
    for k in (8, 16, FALL, FLOOR_N - 1):
        a = crop(floor_frame(k), cam[0][k], cam[1][k], cam[2][k])
        if k >= FALL:
            a = add_motes(grey(a), FLOOR_MOTES)
        ims.append(Image.fromarray(np.clip(finish(a), 0, 255).astype(np.uint8)).resize((960, 540)))
    sheet = Image.new("RGB", (1920, 1080))
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % 2) * 960, (j // 2) * 540))
    sheet.save(WORK / "floor-test.png"); print(WORK / "floor-test.png", "scale", cam[0][0], cam[0][-1])
    sys.exit(0)


# --- per-cut drawings (poses, blink) -----------------------------------------------------------------------------
def pick(cid, poses, blink, steps, k):
    t = k / FPS
    if blink is not None and any(b <= t < b + 3 / FPS for b in BLINKS.get(cid, [])):
        return blink
    if len(poses) == 1:
        return poses[0]
    if steps:
        return poses[sum(1 for s in steps if t >= s) % len(poses)]
    if cid in LINE and LINE[cid][0] <= t < LINE[cid][1]:
        u = t - LINE[cid][0]
        if cid == "S1-03b":
            seq = list(range(len(poses))) + list(range(len(poses) - 2, 0, -1))
            return poses[seq[int(u / 0.25) % len(seq)]]
        return poses[int(u / 0.4) % 2]
    return poses[0]


hook = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / CUTS[0]["src"]), "-frames:v",
                                     str(HOOK_FRAMES), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                                    capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3)
assert len(hook) == HOOK_FRAMES

def load_hair(folder):
    """A <cut>-hair/ folder of numbered frames (play order) that replace the cut's base still, cycled at the rate in a
    note inside (any .txt/.md/.json: "12 fps", "fps: 12", "rate 8"; default 12; "ping-pong" / "back and forth" in the
    note plays forward then back). Files with "blink" in the name, one per hair frame, are its blink frames."""
    import re
    if not folder.is_dir():
        return None
    frames = sorted([q for q in folder.glob("*.png") if "blink" not in q.name.lower()],
                    key=lambda q: [int(x) for x in re.findall(r"\d+", q.stem)] or [0])
    if not frames:
        return None
    blinks = sorted([q for q in folder.glob("*.png") if "blink" in q.name.lower()],
                    key=lambda q: [int(x) for x in re.findall(r"\d+", q.stem)] or [0])
    note = " ".join(q.read_text(errors="ignore") for q in folder.iterdir() if q.suffix.lower() in (".txt", ".md", ".json"))
    m = re.search(r"(\d+(?:\.\d+)?)\s*drawings?\s*(?:per|a)\s*second", note, re.I)
    if m:
        rate = float(m.group(1))
    elif re.search(r"hold each drawing (\d+) (?:video )?frames", note, re.I):
        rate = FPS / int(re.search(r"hold each drawing (\d+) (?:video )?frames", note, re.I).group(1))
    else:
        m = re.search(r"(?:play(?:ed)? at|rate)\D{0,6}(\d+(?:\.\d+)?)", note, re.I) or re.search(r"(\d+(?:\.\d+)?)\s*fps", note, re.I)
        rate = float(m.group(1)) if m else 12.0
    mode = "ping-pong" if re.search(r"ping.?pong|back and forth|forward.{0,10}back", note, re.I) else "loop"
    ims = [Image.open(q).convert("RGB") for q in frames]
    bims = [Image.open(q).convert("RGB") for q in blinks] if len(blinks) == len(frames) else None
    return ims, bims, rate, mode


def hair_index(n, rate, mode, k):
    i = int(k / FPS * rate)
    if mode == "ping-pong" and n > 1:
        cyc = 2 * n - 2
        i %= cyc
        return i if i < n else cyc - i
    return i % n


ANIM_LEAD = 9                                          # frames the first drawing holds when PLAY.txt just says "hold"
ANIM_OVERRIDE = {"S1-02n": {"02-K2": 9}}               # QA v6b #1: K2 held 9 frames (5 read as a snap)
SWAP_BLUR = {}                 # v6: whole-body turn K1-K2-K3, no head pop, so no camera blur on the swap (v5 had it)
ANIM_BLEND = {}                                         # tried 2-frame dissolves: f1 -> n ghosted two faces; clean key swaps read better


def load_anim(folder):
    """A numbered animation folder (<cut>-anim/ or <cut>-turn/): PNG drawings plus PLAY.txt. PLAY.txt may give
    - the order: lines naming the drawings ("001.png", "003", repeats allowed); else numeric file order;
    - the rate: "N drawings per second" or "hold each drawing N (video) frames" (else "N fps"; default 10);
    - per-drawing holds on a drawing's own line: "x N" / "N frames";
    - the mode: "loop" / "cycle" / "repeat", "ping-pong"; default once (then the cut's base still holds);
    - "start at N s": when the drawings begin inside the cut (default 0).
    Returns ([(image, frames)], mode, start_frame) or None."""
    import re
    if not folder.is_dir():
        return None
    pngs = {q.stem: q for q in folder.glob("*.png")}
    if not pngs:
        return None
    note = (folder / "PLAY.txt").read_text(errors="ignore") if (folder / "PLAY.txt").exists() else ""
    m = re.search(r"(\d+(?:\.\d+)?)\s*drawings?\s*(?:per|a)\s*second", note, re.I)
    h = re.search(r"hold each drawing (\d+) (?:video )?frames?", note, re.I)
    f = re.search(r"(\d+(?:\.\d+)?)\s*fps", note, re.I)
    base_hold = round(FPS / float(m.group(1))) if m else int(h.group(1)) if h else round(FPS / float(f.group(1))) if f \
        else 3
    order = []
    for line in note.splitlines():                     # a line naming one drawing (stem, with or without .png)
        named = [st for st in sorted(pngs, key=len, reverse=True) if re.search(rf"(?<![\w-]){re.escape(st)}(?:\.png)?(?![\w-])", line)]
        if len(named) != 1:
            continue
        tok = named[0]
        hm = re.search(r"x\s*(\d+)|(\d+)\s*(?:video\s*)?frames?", line, re.I)
        if hm:
            hold = int(hm.group(1) or hm.group(2))
        elif re.search(r"\bhold\b", line, re.I):
            hold = -1                                  # "hold": the first drawing holds ANIM_LEAD, the last hands over
        else:                                          # to the cut's base still
            hold = base_hold
        order.append((tok, hold))
    if order:
        order = [(t, (ANIM_LEAD if i == 0 else 1) if hd == -1 else hd) for i, (t, hd) in enumerate(order)]
    if len(order) < 2:                                 # no order listed: numeric file order
        key = lambda st: [int(x) for x in re.findall(r"\d+", st)] or [0]
        order = [(st, base_hold) for st in sorted(pngs, key=key)]
    mode = "ping-pong" if re.search(r"ping.?pong|back and forth", note, re.I) else \
        "loop" if re.search(r"\b(loop|cycle|repeat)s?\b", note, re.I) and not re.search(r"no loop|does not loop|once", note, re.I) \
        else "once"
    st = re.search(r"start(?:s)? at (\d+(?:\.\d+)?)\s*s", note, re.I)
    cid = folder.name.rsplit("-", 1)[0]
    order = [(t, ANIM_OVERRIDE.get(cid, {}).get(t, hd)) for t, hd in order]
    seq = [(Image.open(pngs[t]).convert("RGB"), max(1, hd)) for t, hd in order]
    nb = ANIM_BLEND.get(cid, 0)
    if nb:                                             # soften each change: the last nb frames of a drawing dissolve
        flat = []                                      # into the next (total length unchanged)
        for i, (im, hd) in enumerate(seq):
            for f in range(hd):
                left = hd - f
                if i + 1 < len(seq) and left <= nb:
                    al = (nb - left + 1) / (nb + 1)
                    flat.append((Image.blend(im, seq[i + 1][0], al), 1))
                else:
                    flat.append((im, 1))
        seq = flat
    return seq, mode, round(float(st.group(1)) * FPS) if st else 0


def anim_frame(an, k):
    """The drawing at cut frame k, or None outside the animation (then the cut's base still / poses show)."""
    seq, mode, start = an
    total = sum(hd for _, hd in seq)
    j = k - start
    if j < 0:
        return None
    if mode == "once" and j >= total:
        return None
    if mode == "ping-pong":
        flat = [im for im, hd in seq for _ in range(hd)]
        flat = flat + flat[-2:0:-1]
        return flat[j % len(flat)]
    j %= total
    for im, hd in seq:
        if j < hd:
            return im
        j -= hd


for c in CUTS:                                         # animation folders set a cut's length before planning
    if c["id"] == "hook" or c["src"] == "floor":
        continue
    stem = (HERE / c["src"]).with_suffix("")
    c["anim"] = load_anim(Path(f"{stem}-anim")) or load_anim(Path(f"{stem}-turn"))
    if c["anim"] and c.get("hold_after_anim"):
        c["n"] = c["anim"][2] + sum(hd for _, hd in c["anim"][0]) + c["hold_after_anim"]

# plan every camera in order: each cut runs n + (next transition) frames; the next starts at its velocity there
v_prev = None
for i, c in enumerate(CUTS):
    if c["id"] == "hook":
        continue
    if c.get("cam_continue"):                          # same camera as the previous cut: start exactly where it is
        p = CUTS[i - 1]
        ps, px, py, pv = p["cam"]
        f = min(p["n"], len(ps) - 1)
        c["s0"], c["c0"] = float(ps[f]), (float(px[f]) / W, float(py[f]) / H)
    c["out"] = CUTS[i + 1]["trans"][0] if i + 1 < len(CUTS) else 0
    total = c["n"] + c["out"] + (1 if i + 1 < len(CUTS) and CUTS[i + 1].get("cam_continue") else 0)
    v_in = c["keys"][0][1:4] if v_prev is None else v_prev
    c["cam"] = plan(c, v_in, total)
    v_prev = c["cam"][3][c["n"]] if c["out"] else c["cam"][3][-1]
    label = c["src"]
    if c["src"] == "floor":
        c["label"] = "part 1 hk-floor-empty.png (16:9 crop) + hk-spoon.png + drops"
        continue
    stem = (HERE / c["src"]).with_suffix("")
    base = Image.open(HERE / c["src"]).convert("RGB")
    extra = [] if c.get("nostride") else \
        [Image.open(q).convert("RGB") for q in (Path(f"{stem}-p{j}.png") for j in (2, 3, 4)) if q.exists()]
    c["poses"] = [base] + extra
    c["blink"] = Image.open(f"{stem}-blink.png").convert("RGB") if Path(f"{stem}-blink.png").exists() else None
    if extra and c["id"] in STEP_POSE_STEPS:
        c["steps"] = STEP_POSE_STEPS[c["id"]]
    c["mlayer"] = motes_layer(abs(hash(c["id"])) % 10000) if c.get("motes") else None
    c["label"] = label + (f" (+{len(extra)} poses{', blink' if c['blink'] is not None else ''})" if extra or c["blink"] is not None else "")
    c["hair"] = load_hair(Path(f"{stem}-hair"))
    if c["hair"]:
        hf, hb, rate, mode = c["hair"]
        if hb is None and c["blink"] is not None:
            c["blink"] = None                          # a blink still would freeze the hair: skip blinks on this cut
        c["label"] += f" + hair {len(hf)} frames @ {rate:g} fps {mode}{' + hair blinks' if hb else ''}"


def render(c, k):
    """Frame k of cut c (k may run past n, into the next cut's transition)."""
    if c["id"] == "hook":
        return hook[min(k, HOOK_FRAMES - 1)].astype(np.float32)
    s, x, y, _ = c["cam"]
    kk = min(k, len(s) - 1)
    if c["src"] == "floor":
        a = crop(floor_frame(min(k, FLOOR_N - 1)), s[kk], x[kk], y[kk])
        if k >= FALL:
            d = sine_io((k - FALL) / DRAIN)
            a = a * (1 - d) + grey(a) * d
            a = add_motes(a, FLOOR_MOTES, d)
        return a
    img = pick(c["id"], c["poses"], c["blink"], c.get("steps", []), k)
    swap_blur = 0.0
    if c.get("anim"):                                  # a numbered animation folder plays over the base still
        a_im = anim_frame(c["anim"], k)
        if a_im is not None:
            img = a_im
        seq, _, a0 = c["anim"]
        for di in SWAP_BLUR.get(c["id"], []):
            sf = a0 + sum(hd for _, hd in seq[:di])    # first frame of drawing di
            if k in (sf - 1, sf):
                swap_blur = 0.035
    if c.get("hair"):                                  # hair frames take the base still's place (poses p2.. stay stills)
        hf, hb, rate, mode = c["hair"]
        t = k / FPS
        if img is c["poses"][0]:
            img = hf[hair_index(len(hf), rate, mode, k)]
        if hb is not None and any(b <= t < b + 3 / FPS for b in BLINKS.get(c["id"], [])):
            img = hb[hair_index(len(hb), rate, mode, k)]
    if c["mlayer"] is not None:
        img = Image.fromarray(np.clip(add_motes(np.asarray(img, np.float32), c["mlayer"]), 0, 255).astype(np.uint8))
    cy = y[kk]
    if c.get("bob"):                                   # the window moves down -> the whole frame dips (no part warp)
        hh = H / (2 * s[kk])
        cy = min(max(cy + bob_dy(c, k) / s[kk], hh), H - hh)
    a = crop(img, s[kk], x[kk], cy)
    return zoom_blur(a, swap_blur) if swap_blur else a


if "--plan" in sys.argv:                                  # print the planned timeline (no render)
    f0 = 0
    for c in CUTS:
        line = f"{c['id']:8s} {f0 / FPS:6.2f} -> {(f0 + c['n']) / FPS:6.2f}  {c['n'] / FPS:4.2f} s  in: {c.get('trans', (0, 'cut'))}"
        if "cam" in c:
            sc, _, _, v = c["cam"]
            line += f"  scale {sc[0]:.3f}->{sc[c['n'] - 1]:.3f}  v_start ({v[0][0]:.0f} px/s, z {v[0][2]:.3f})  v_end ({v[c['n'] - 1][0]:.0f}, {v[c['n'] - 1][2]:.3f})"
        if c.get("steps"):
            line += f"  steps {[round(f0 / FPS + t, 2) for t in c['steps']]}"
        print(line); f0 += c["n"]
    print("total", f0 / FPS)
    sys.exit(0)

if "--frames-test" in sys.argv:                           # CUT:k0:k1 -> a strip of those frames of one cut, no encode
    cid, k0, k1 = sys.argv[sys.argv.index("--frames-test") + 1].split(":")
    c = next(c for c in CUTS if c["id"] == cid)
    ims = [Image.fromarray(np.clip(render(c, k), 0, 255).astype(np.uint8)).resize((384, 216)) for k in range(int(k0), int(k1))]
    sheet = Image.new("RGB", (6 * 384, ((len(ims) + 5) // 6) * 216))
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % 6) * 384, (j // 6) * 216))
    sheet.save(WORK / f"frames-test-{cid}.png"); print(WORK / f"frames-test-{cid}.png")
    sys.exit(0)

if "--join-test" in sys.argv:                             # frames around one join only, no encode
    jid = sys.argv[sys.argv.index("--join-test") + 1]
    ji = next(i for i, c in enumerate(CUTS) if c["id"] == jid)
    st, f0 = [], 0
    for c in CUTS:
        st.append(f0); f0 += c["n"]
    tn = CUTS[ji].get("trans", (0, ""))[0]
    ims = []
    for g in range(st[ji] - 6, st[ji] + tn + 6):
        i = ji if g >= st[ji] else ji - 1
        c = CUTS[i]; k = g - st[i]
        a = render(c, k)
        if i == ji and tn and k < tn:
            p = CUTS[ji - 1]; b = render(p, p["n"] + k); prog = (k + 1) / (tn + 1)
            al = sine_io(prog) if CUTS[ji]["trans"][1] == "dis" else np.clip(
                (prog * 1.45 - xx[..., None] / W) / 0.45, 0, 1)
            a = b * (1 - al) + a * al
        if CUTS[ji].get("blur") and abs(g - (st[ji] + tn / 2)) < tn / 2 + 4:
            a = zoom_blur(a, 0.022 * (1 - abs(g - (st[ji] + tn / 2)) / (tn / 2 + 4)) ** 1.5)
        ims.append(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((384, 216)))
    sheet = Image.new("RGB", (6 * 384, ((len(ims) + 5) // 6) * 216))
    for j, im in enumerate(ims):
        sheet.paste(im, ((j % 6) * 384, (j // 6) * 216))
    sheet.save(WORK / f"join-test-{jid}.png"); print(WORK / f"join-test-{jid}.png")
    sys.exit(0)

# --- render --------------------------------------------------------------------------------------------------------
enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                        "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "medium",
                        "-pix_fmt", "yuv420p", str(WORK / "picture.mp4")], stdin=subprocess.PIPE)
starts, f0 = [], 0
for c in CUTS:
    starts.append(f0); f0 += c["n"]
TOTAL = f0
BLUR_JOINS = [(starts[i], CUTS[i]["trans"][0]) for i, c in enumerate(CUTS) if c.get("blur")]
timeline, steps_abs, joins = [], [], {}
for i, c in enumerate(CUTS):
    trans = c.get("trans", (0, "cut"))
    lum_in = None
    for k in range(c["n"]):
        a = render(c, k)
        if trans[0] and k < trans[0]:
            p = CUTS[i - 1]
            b = render(p, p["n"] + k)                  # outgoing keeps its camera flowing
            prog = (k + 1) / (trans[0] + 1)
            if trans[1] == "luma":                     # light wipe: the bright parts of the new shot come first
                lum = (a[..., 0] * 0.3 + a[..., 1] * 0.59 + a[..., 2] * 0.11) / 255
                lum = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).resize((W // 8, H // 8), Image.BILINEAR)
                                 .filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR),
                                 np.float32)[..., None] / 255    # a soft light map, not a patchwork
                soft = 0.7
                al = np.clip((prog * (1 + soft) - (1 - lum)) / soft, 0, 1)
                al = al * al * (3 - 2 * al)
            elif trans[1] == "wipe":                   # soft directional wipe from the left
                soft = 0.45
                al = np.clip((prog * (1 + soft) - xx[..., None] / W) / soft, 0, 1)
                al = al * al * (3 - 2 * al)
            else:
                al = sine_io(prog)
            a = b * (1 - al) + a * al
        g = starts[i] + k
        for js, jn in BLUR_JOINS:                      # zoom blur peaking in the middle of a fast join
            mid, half = js + jn / 2, jn / 2 + 4
            if abs(g - mid) < half:
                a = zoom_blur(a, 0.022 * (1 - abs(g - mid) / half) ** 1.5)
        out = np.clip(finish(a), 0, 255).astype(np.uint8)
        if k == 0:
            Image.fromarray(out).save(WORK / f"{c['id']}-first.png")
        if k == c["n"] - 1:
            Image.fromarray(out).save(WORK / f"{c['id']}-last.png")
        for j, s0 in enumerate(starts[1:], 1):         # 6 frames across every join: 2 before, 2 inside, 2 after
            tn = CUTS[j].get("trans", (0, ""))[0]
            if g in (s0 - 2, s0 - 1, s0 + tn // 3, s0 + 2 * tn // 3, s0 + tn, s0 + tn + 1):
                joins.setdefault(CUTS[j]["id"], []).append(Image.fromarray(out).resize((320, 180)))
        enc.stdin.write(out.tobytes())
    timeline.append({"cut": c["id"], "start": round(starts[i] / FPS, 3), "end": round((starts[i] + c["n"]) / FPS, 3),
                     "frames": c["n"], "transition_in": list(trans), "source": c.get("label", c["src"])})
    if c["id"] == "S1-01g":
        timeline[-1]["freeze"] = round((starts[i] + FALL) / FPS, 3)
    steps_abs += [round(starts[i] / FPS + s, 3) for s in c.get("steps", [])]
    print(c["id"], starts[i], starts[i] + c["n"], c.get("label", c["src"]), flush=True)
enc.stdin.close(); enc.wait()
(WORK / "timeline.json").write_text(json.dumps({"fps": FPS, "cuts": timeline, "steps": steps_abs}, indent=1))
rows = list(joins.items())
sheet = Image.new("RGB", (6 * 320, len(rows) * 196), "white")
d = ImageDraw.Draw(sheet)
for r, (cid, ims) in enumerate(rows):
    for j, im in enumerate(ims[:6]):
        sheet.paste(im, (j * 320, r * 196))
    d.text((4, r * 196 + 182), f"join into {cid}: 2 frames before, 2 inside the transition, 2 after", fill="black")
sheet.save(WORK / "joins.png")
print("frames", TOTAL, "secs", TOTAL / FPS)
