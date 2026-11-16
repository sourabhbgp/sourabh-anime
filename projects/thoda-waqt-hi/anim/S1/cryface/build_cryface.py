"""Thoda Waqt S1 end (shots 14 and 15): his held-in cry made alive (2026-11-16, round 2).

Brief: projects/thoda-waqt-hi/ANIM-BRIEF-S1-CRYFACE.md + the orchestrator's round-2 decisions. A PATCH: importing this
module after build_motion_v3 (or v4, which imports v3) changes only the region 28.5 to 39.67:
1. Timing: shot 14 (hands, S1-08ga/gb) runs 29.0 to JOIN15; its grip ga to gb moves to 30.55 to 30.85 (right after his
   cry starts 30.52; the tear on the hand 30.37 is untouched); its push keeps v3's speed (so it ends at 1.038, not
   1.06). A soft 0.26 s join to shot 15 at JOIN15 (30.85 to 31.11). Shot 15 (S1-08c4q) creeps from zoom 1.00 at its
   first frame and still reaches EXACTLY v3's 1.0189 at the cut 34.67 (the Scene 2 match S2-10), with v3's slope
   (0.75%/s) there and after; a quadratic, so the speed never steps.
2. Face (round 3, Sourabh on v4): "press" (state0.png, lips closed as in S2-10) held still for the whole shot, with
   ONE mouth open and close on the catch (33.54 to 33.71, "catch" = state4.png), registered on the plate's face box,
   pasted on the PLATE before rain, drips and the camera, hard swaps. state1..3 and state5 are no longer used.
   Tear 1 is 1.4x the size with a stronger highlight (QA-v4 issue 5); the grip ga to gb is a hard swap at 30.75
   (issue 4); the first tear is seen falling onto his hand at 30.37 (issue 1, section 4).
3. Tear: one painted bead just beside the old tear line (so the old beads do not hide it), forming 31.6, sliding to
   the jaw, along the jaw to the chin drop, which swells and falls by 34.5. A second bead forms 38.3 (after the cut).
Run with .venv-parler (from anywhere):
  python build_cryface.py --test     -> S1-end-cry-test.mp4 (28.5 to 39.67, final audio), strip.png, states.json
  python build_cryface.py --frames   -> frames/f%05d.png (global frame number at 24 fps, 684 to 951) + states.json
  python build_cryface.py --still T  -> work/still_T.png
For v4: `import build_cryface` after `import build_motion_v3` in build_motion_v4.py (it patches the shared modules;
shot 4's lip sync and this patch touch different plates).
"""
import json, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "motion"))
import build_motion_v3 as V3             # noqa: E402

B = V3.B
vA = B.vA
FINAL = "S1-08c4q"
RFPS = B.RFPS
FR = 1 / 24.0
BX, BY, BS = json.loads((HERE / "box.json").read_text())["box"]

# ---- 1. timing
CUT = vA.SCENE_END                        # 34.67
JOIN15, XD15 = 30.98, 0.26                # shot 14 to 15: 30.85 to 31.11
GRIP = (30.745, 0.01)                     # ga to gb: a HARD swap at 30.75 (QA-v4 issue 4: a dissolve showed two sets of
                                          # fingers); 0.01 frame, so 24 and 30 fps both swap on the frame at/after 30.75
S14, S15 = vA.SHOTS[13], vA.SHOTS[14]
_old_join = S14["end"]                    # 32.4
_a14_old, _b14_old = vA.vis(S14["start"], _old_join)
vA.XDS.pop(round(_old_join, 3), None)
vA.XDS[round(JOIN15, 3)] = XD15
vA.T[-2] = JOIN15
vA.JOINS[-1] = (JOIN15, XD15, "soft", "right after the grip settles (30.85): exhale 31.4 and catch 33.6 on his face")
S14["end"] = S15["start"] = JOIN15
S14["fades"] = [(0, 1, GRIP[0], GRIP[1])]
_a14, _b14 = vA.vis(S14["start"], S14["end"])
_z14 = 1.0 + 0.06 * (_b14 - _a14) / (_b14_old - _a14_old)          # v3's push speed on the shorter shot
S14["cam"] = (S14["cam"][0], vA.at_zoom(_z14, 50, 58))
A15 = vA.vis(S15["start"], S15["end"], False, True)[0]             # 30.85: shot 15's first frame
Z_CUT = 1.0 + vA.CREEP * (CUT - 32.15)                              # v3's zoom at the cut (1.0189): unchanged
_U = CUT - A15
_al = 2 * (Z_CUT - 1) / _U - vA.CREEP                               # z = 1 + al u + be u^2, z'(cut) = CREEP
_be = (vA.CREEP - _al) / (2 * _U)


def zoom15(t):
    u = t - A15
    if u <= 0:
        return 1.0
    if t <= CUT:
        return 1.0 + _al * u + _be * u * u
    return Z_CUT + vA.CREEP * (t - CUT)


def creep_box(t):
    return vA.at_zoom(zoom15(t), *S15["subj"][1])


vA.creep_box = creep_box

# ---- 2. face states. 0 = the plate (teeth lightly clenched); 1..6 = state0..5.png
NAMES = ["clench", "press", "quiver_a", "quiver_b", "quiver_c", "catch", "exhale"]
P, QA, QB, QC, CA, EX, CL = 1, 2, 3, 4, 5, 6, 0


# the chart as (state, frames) from shot 15's first frame. Round 3 (Sourabh on v4, 2026-11-16: "the ending face moves
# too much; he is not speaking"): ONE face held still for the whole shot, "press" (lips closed, as in S2-10, the
# Scene 2 match frame; the plate's own face shows clenched teeth), with ONE mouth open and close only, on the catch
# (33.6): the "catch" drawing (press and catch differ only at the lips), from one frame before the sound, held 5
# frames, then press again to the end. No quiver, no exhale, no clench, no other state anywhere in shot 15.
CATCH_OPEN, CATCH_HOLD = round(33.6 * 24) - 1, 5      # frames 805 to 809 (33.54 to 33.71)


def _chart():
    f0 = round(A15 * 24)
    return [(P, CATCH_OPEN - f0), (CA, CATCH_HOLD), (P, round(39.70 * 24) - CATCH_OPEN - CATCH_HOLD)]


CHART = _chart()
_F0 = round(A15 * 24)
_by_frame = []
for _s, _n in CHART:
    _by_frame += [_s] * _n


def state_at(t):
    i = int(round(t * 24)) - _F0
    return _by_frame[min(max(i, 0), len(_by_frame) - 1)]


_states = None


def states():
    global _states
    if _states is None:
        _states = [None]
        for i in range(6):
            a = np.asarray(Image.open(HERE / f"state{i}.png").convert("RGBA"), np.float32)
            _states.append((a[..., :3], a[..., 3:] / 255.0))
    return _states


def paste_face(out, t):
    s = state_at(t)
    if s == CL:
        return
    rgb, al = states()[s]
    reg = out[BY:BY + BS, BX:BX + BS]
    out[BY:BY + BS, BX:BX + BS] = reg * (1 - al) + rgb * al


# ---- 3. the tear (face-box px; plate px = + BX, BY). OFF = beside the old tear line, on the cheek side
OFF = 3.5
LINE = [(128, 133), (125, 137), (122, 144), (119, 152), (117.5, 160), (117, 170), (117.5, 182), (118.5, 192),
        (121, 199)]
LINE = [(x + OFF, y) for x, y in LINE[:-1]] + [(123.5, 199.5)]
JAW = [(123.5, 199.5), (128, 201.5), (133, 203.5), (139, 206), (145, 209), (150.5, 211.5)]
CHIN = (151.0, 215.5)                    # the drop already hanging under his chin on the plate
TIMES = dict(form=0.35, slide=1.50, pause=0.30, jaw=0.35, swell=0.18, fall=0.25)
BEADS = [31.60, 38.30]
TEAR1_SCALE = 1.4                   # first: off the chin by 34.53 (detaches 34.28); second: after the cut


def polyline_at(pts, u):
    pts = np.asarray(pts, np.float32)
    seg = np.hypot(*np.diff(pts, axis=0).T)
    d = min(max(u, 0.0), 1.0) * seg.sum()
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            k = min(d / s, 1.0) if s else 0
            return pts[i] + (pts[i + 1] - pts[i]) * k, (pts[i + 1] - pts[i]) / (s or 1)
        d -= s


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def bead_track(t, t0):
    t = t - t0
    if t < 0:
        return None
    T = TIMES
    if t < T["form"]:
        p, v = polyline_at(LINE, 0.0)
        return dict(p=p, v=v, r=0.5 + 0.5 * smooth(t / T["form"]), ph="form")
    t -= T["form"]
    if t < T["slide"]:                    # slow start, faster, slows into the jaw corner
        u = t / T["slide"]
        u = 0.55 * u ** 2.2 / (0.55 * u ** 2.2 + 0.45 * (1 - u) ** 1.6 + 1e-9)
        p, v = polyline_at(LINE, u)
        return dict(p=p, v=v, r=1.0, ph="slide", trail=("line", u))
    t -= T["slide"]
    if t < T["pause"]:
        p, v = polyline_at(LINE, 1.0)
        return dict(p=p, v=v, r=1.0 + 0.12 * t / T["pause"], ph="pause", trail=("line", 1.0))
    t -= T["pause"]
    if t < T["jaw"]:
        p, v = polyline_at(JAW, smooth(t / T["jaw"]))
        return dict(p=p, v=v, r=1.1, ph="jaw", trail=("jaw", smooth(t / T["jaw"])))
    t -= T["jaw"]
    if t < T["swell"]:
        return dict(p=np.array(CHIN, np.float32), v=np.array([0, 1.0], np.float32),
                    r=1.1 + 0.3 * smooth(t / T["swell"]), ph="swell", trail=("jaw", 1.0))
    t -= T["swell"]
    if t < T["fall"]:                     # falls (gravity), thins and fades over the shirt
        return dict(p=np.array([CHIN[0], CHIN[1] + 4.0 + 900.0 * t * t], np.float32),
                    v=np.array([0, 1.0], np.float32), r=1.1, ph="fall", a=1.0 - t / T["fall"], trail=("jaw", 1.0))
    return dict(ph="gone", trail=("jaw", 1.0), since=t - T["fall"])


def draw_tear(reg, t):
    H, W = reg.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    light = np.zeros((H, W), np.float32)
    spec_all = np.zeros((H, W), np.float32)
    dark = np.zeros((H, W), np.float32)
    for t0 in BEADS:
        b = bead_track(t, t0)
        if b is None:
            continue
        if "trail" in b:                  # faint wet trail where it passed
            kind, u = b["trail"]
            fade = 1.0 if "since" not in b else max(0.4, 1.0 - b["since"] / 3.0)
            pts = [polyline_at(LINE, k)[0] for k in np.linspace(0, u if kind == "line" else 1.0, 40)]
            if kind == "jaw":
                pts += [polyline_at(JAW, k)[0] for k in np.linspace(0, u, 16)]
            for p in pts:
                d = np.hypot(xx - p[0], yy - p[1])
                light = np.maximum(light, 0.20 * fade * np.clip(1.2 - d, 0, 1))
        if b["ph"] == "gone":
            continue
        p, v, r, a = b["p"], b["v"], b["r"], b.get("a", 1.0)
        n = np.array([-v[1], v[0]])
        dx, dy = xx - p[0], yy - p[1]
        along, across = dx * v[0] + dy * v[1], dx * n[0] + dy * n[1]
        big = TEAR1_SCALE if t0 == BEADS[0] else 1.0   # QA-v4 issue 5: tear 1 1.4x, brighter (same path and speed)
        r = r * big
        wx, wy = (2.1 * r, 2.9 * r) if b["ph"] != "fall" else (1.6 * r, 3.0 * r)   # ~5 by 7 px on the 1080 frame
        e = np.sqrt((across / wx) ** 2 + (along / wy) ** 2)
        body = np.clip((1.0 - e) * 2.5, 0, 1) * a
        rim = np.clip(1.0 - np.abs(e - 0.85) * 4.0, 0, 1) * a * (along > -0.3 * wy)   # darker lower edge
        hx, hy = p[0] - 0.4 * wx, p[1] - 0.4 * wy                                    # lamp: upper left
        spec = np.clip(1.5 - np.hypot(xx - hx, yy - hy) / ((0.45 + 0.15 * (big > 1)) * r + 0.3), 0, 1) * a
        light = np.maximum(light, 0.40 * body)
        spec_all = np.maximum(spec_all, spec)
        dark = np.maximum(dark, 0.50 * rim)
    warm = np.array([255.0, 236.0, 210.0], np.float32)
    reg *= (1.0 - dark[..., None])
    reg += (warm - reg) * light[..., None]
    reg += (np.array([255.0, 250.0, 240.0], np.float32) - reg) * np.clip(spec_all, 0, 1)[..., None]
    return reg


def paint(plate, t):
    out = plate.copy()
    paste_face(out, t)
    out[BY:BY + BS, BX:BX + BS] = draw_tear(out[BY:BY + BS, BX:BX + BS], t)
    return out


# ---- 4. the first tear lands on his hand (QA-v4 issue 1, round 3). The amber bead drawn on S1-08ga/gb is wiped
# (diffusion fill from the skin around it) until the landing; a drop falls in from the top of frame (30.21 to 30.37,
# the last 3 to 4 frames before the sound), lands at 30.37 on the bead's spot, is a flat splash for one frame and half
# spread the next, then the drawn bead itself is back and holds through the grip and the dissolve.
LAND = 30.37
FALL_FROM = LAND - 4 * FR                 # 30.20: just above the top of frame
HAND_BEAD = {"S1-08ga": (190.0, 995.0), "S1-08gb": (199.0, 994.5)}   # bead centre, plate px (radius about 12.5)
BEAD_R, WIPE_R = 12.5, 17.0
TEXTURE_FROM = (-30, -40)                 # offset of the clean skin whose grain fills the wipe (up the wrist)
_clean = {}


def _disk(shape, cx, cy, r, feather):
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]]
    return np.clip((r + feather - np.hypot(xx - cx, yy - cy)) / feather, 0, 1).astype(np.float32)


def clean_hand(name, plate):
    """The plate with its bead wiped: iterative neighbour averaging inside the wipe disk (the skin around it fixed)."""
    if name not in _clean:
        cx, cy = HAND_BEAD[name]
        x0, y0 = int(cx - 40), int(cy - 40)
        reg = plate[y0:y0 + 80, x0:x0 + 80].copy()
        hole = _disk(reg.shape[:2], cx - x0, cy - y0, WIPE_R, 0.01) > 0.5
        fill = reg.copy()
        fill[hole] = reg[~hole].mean(0)
        for _ in range(600):
            avg = (np.roll(fill, 1, 0) + np.roll(fill, -1, 0) + np.roll(fill, 1, 1) + np.roll(fill, -1, 1)) / 4
            fill[hole] = avg[hole]
        # skin grain back into the smooth fill: the fine detail (minus its own blur) of the skin just up the wrist
        from PIL import ImageFilter
        dx, dy = TEXTURE_FROM
        src = plate[y0 + dy:y0 + dy + 80, x0 + dx:x0 + dx + 80]
        blur = np.asarray(Image.fromarray(np.clip(src, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)),
                          np.float32)
        fill = fill + (src - blur) * 0.9
        a = _disk(reg.shape[:2], cx - x0, cy - y0, WIPE_R - 2, 4.0)[..., None]
        out = plate.copy()
        out[y0:y0 + 80, x0:x0 + 80] = reg * (1 - a) + fill * a
        _clean[name] = out
    return _clean[name]


def _bead_patch(plate, name, sx, sy, alpha_mul=1.0):
    """The drawn bead, scaled sx by sy about its centre (a flattened splash when sx > 1 > sy), as (x0, y0, rgb, a)."""
    cx, cy = HAND_BEAD[name]
    R = 22
    x0, y0 = int(cx - R), int(cy - R)
    src = Image.fromarray(np.clip(plate[y0:y0 + 2 * R, x0:x0 + 2 * R], 0, 255).astype(np.uint8))
    w, h = round(2 * R * sx), round(2 * R * sy)
    big = np.asarray(src.resize((w, h), Image.BICUBIC), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    al = np.clip(((xx - w / 2) / ((BEAD_R + 2.5) * sx)) ** 2 + ((yy - h / 2) / ((BEAD_R + 2.5) * sy)) ** 2, 0, None)
    al = np.clip((1.0 - al) / 0.3, 0, 1)[..., None] * alpha_mul
    return round(cx - w / 2), round(cy - h / 2), big, al


def paint_hand(plate, name, t):
    if t >= LAND + 2 * FR:
        return plate                      # the drawn bead holds
    out = clean_hand(name, plate).copy()
    cx, cy = HAND_BEAD[name]
    if t >= LAND:                         # landed: frame 1 flat splash, frame 2 half spread
        sx, sy = (1.55, 0.55) if t < LAND + FR else (1.2, 0.8)
        x0, y0, rgb, al = _bead_patch(plate, name, sx, sy)
        reg = out[y0:y0 + rgb.shape[0], x0:x0 + rgb.shape[1]]
        out[y0:y0 + rgb.shape[0], x0:x0 + rgb.shape[1]] = reg * (1 - al) + rgb * al
        return out
    if t >= FALL_FROM:                    # falling: a stretched amber drop on its way down to the bead's spot
        u = (t - FALL_FROM) / (LAND - FALL_FROM)
        y_top = -60.0
        y = y_top + (cy - y_top) * u ** 1.25
        v = (cy - y_top) * 1.25 * u ** 0.25 / ((LAND - FALL_FROM) * 24)     # px per frame, for the streak length
        L = max(10.0, 0.16 * v)          # a short motion blur behind a round head (not a stick)
        hr = 6.5                          # head radius, plate px (about the bead's half size)
        H, W = out.shape[:2]
        x0, x1 = int(cx - 12), int(cx + 13)
        y0, y1 = int(max(0, y - L - hr - 4)), int(min(H, y + hr + 4))
        if y1 > y0:
            yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
            head = np.clip((hr - np.hypot(xx - cx, (yy - y) * 0.85)) / 1.2, 0, 1)
            k = np.clip((y - yy) / L, 0, 1)                         # 0 at the head .. 1 at the tail end
            tail = np.clip((hr * (1 - 0.7 * k) - np.abs(xx - cx)) / 1.2, 0, 1) * (yy <= y) * (yy >= y - L) * (1 - k)
            body = np.maximum(head, 0.75 * tail)
            amber = np.array([240.0, 160.0, 55.0], np.float32)
            spec = np.clip((2.2 - np.hypot(xx - (cx - 2.2), yy - (y - 2.2))) / 1.4, 0, 1)
            rim = np.clip(1.0 - np.abs(np.hypot(xx - cx, (yy - y) * 0.85) - hr + 0.6) / 1.0, 0, 1) * (yy > y)
            reg = out[y0:y1, x0:x1]
            reg = reg * (1 - 0.8 * body[..., None]) + amber * 0.8 * body[..., None]
            reg = reg * (1 - 0.35 * rim[..., None])
            reg = reg + (np.array([255.0, 248.0, 230.0]) - reg) * spec[..., None]
            out[y0:y1, x0:x1] = reg
    return out


_prev_animated = B.animated_plate


def animated_plate(name, t, weather=True):
    if name != FINAL and name not in HAND_BEAD:
        return _prev_animated(name, t, weather)
    c = B.cfg(name)
    base = c["plate"]
    c["plate"] = paint(base, t) if name == FINAL else paint_hand(base, name, t)   # before rain, drips, camera
    try:
        B._anim.pop((name, round(t * B.RFPS), weather), None)
        return _prev_animated(name, t, weather)
    finally:
        c["plate"] = base


B.animated_plate = animated_plate
frame = B.frame
T0, T1 = 28.5, 39.6667


def write_states():
    rows = []
    for n in range(round(T0 * 24), round(T1 * 24)):
        t = n / 24.0
        on15 = t >= A15
        rows.append({"f": n, "t": round(t, 3), "face": NAMES[state_at(t)] if on15 else None,
                     "zoom15": round(zoom15(t), 4) if on15 else None,
                     "tear": [None if (x := bead_track(t, b)) is None else x["ph"] for b in BEADS]})
    (HERE / "states.json").write_text(json.dumps({
        "fps": 24, "plate": FINAL, "box": [BX, BY, BS], "states": NAMES, "chart": [[NAMES[s], n] for s, n in CHART],
        "timing": {"shot14": [29.0, JOIN15], "grip_ga_gb": [GRIP[0], round(GRIP[0] + GRIP[1] * FR, 3)],
                   "shot14_push_end_zoom": round(_z14, 4), "join15": [round(JOIN15 - XD15 / 2, 3),
                                                                      round(JOIN15 + XD15 / 2, 3)],
                   "shot15_first_frame": round(A15, 3), "zoom_at_cut": round(zoom15(CUT), 4),
                   "beads": BEADS, "bead_phases_s": TIMES},
        "beats": {"tear_on_hand": 30.37, "his_cry": 30.52, "exhale": 31.4, "catch2": 33.6, "cut": CUT},
        "frames": rows}, indent=0))
    print("states.json", len(rows), "frames; shot 15 from", round(A15, 3), "zoom at cut", round(zoom15(CUT), 4))


def face_on_screen(t):
    x0, y0, x1, y1 = B.crop_px(FINAL, vA.box_for(S15, t, FINAL))
    return (BX + 150 - x0) / (x1 - x0) * B.W, (BY + 185 - y0) / (y1 - y0) * B.H


def render(test=True):
    n0, n1 = round(T0 * RFPS), round(T1 * RFPS)
    tiles = []
    enc = None
    if test:
        enc = subprocess.Popen(
            ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B.W}x{B.H}", "-r",
             str(RFPS), "-i", "-", "-ss", str(T0), "-t", str(T1 - T0), "-i", str(vA.AUDIO), "-map", "0:v", "-map",
             "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac",
             "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(HERE / "S1-end-cry-test.mp4")],
            stdin=subprocess.PIPE)
    else:
        (HERE / "frames").mkdir(exist_ok=True)
    for n in range(n0, n1):
        t = n / RFPS
        f = frame(t)
        if test:
            enc.stdin.write(f.tobytes())
            if t >= A15 and (n - n0) % 2 == 0:
                cx, cy = map(int, face_on_screen(t))
                tile = Image.fromarray(f).crop((cx - 150, cy - 110, cx + 150, cy + 110))
                ImageDraw.Draw(tile).text((5, 3), f"{t:.2f} {NAMES[state_at(t)]}", fill=(255, 255, 255))
                tiles.append(tile)
        else:
            Image.fromarray(f).save(HERE / "frames" / f"f{n:05d}.png", compress_level=3)
        if (n - n0) % 48 == 0:
            print(f"  {t:.2f} s", flush=True)
    if test:
        enc.stdin.close()
        enc.wait()
        cols = 8
        sheet = Image.new("RGB", (cols * 300, ((len(tiles) + cols - 1) // cols) * 220))
        for i, tl in enumerate(tiles):
            sheet.paste(tl, ((i % cols) * 300, (i // cols) * 220))
        sheet.save(HERE / "strip.png")
        print("wrote S1-end-cry-test.mp4 and strip.png,", len(tiles), "tiles")


if __name__ == "__main__":
    if "--test" in sys.argv:
        write_states()
        render(True)
    elif "--frames" in sys.argv:
        write_states()
        render(False)
    elif "--states" in sys.argv:
        write_states()
    elif "--still" in sys.argv:
        t = float(B.arg("--still", 0))
        (HERE / "work").mkdir(exist_ok=True)
        Image.fromarray(frame(t)).save(HERE / "work" / f"still_{t:.2f}.png")
    else:
        sys.exit(__doc__)
