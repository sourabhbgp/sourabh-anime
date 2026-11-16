"""Thoda Waqt S1, animation Step 1 v2: fewer, longer shots, every join a soft dissolve.

Sourabh on v1 (23 cuts, hard cuts, shots down to 0.3 s): "too much is changing, it vibrates". v2 rules
(ANIM-BRIEF-S1-STEP1-V2.md): 15 shots, none under 1.5 s; a 0.45 s cross-dissolve centred on every join (no hard
cut); inside a shot a pose swap is a 10 to 14 frame dissolve, only where the board has a real change; every shot one
slow continuous eased push or pull, sub-pixel smooth (PIL LANCZOS with float boxes, as v1).

Writes timing-shots-v2.json and S1-slideshow-v2.mp4 (1080x1920, 24 fps, H.264 + AAC, the final audio).
Run:  python3 build_slideshow_v2.py [--json-only] [--strip T0 T1]   (strip = PNG frames for checking)
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
BOARD = PROJ / "board"
AUDIO = PROJ / "audio/S1/S1-FINAL-snehithane.wav"
OUT = HERE / "S1-slideshow-v2.mp4"
W, H, FPS = 1080, 1920, 24
FR = 1 / FPS
XD = 0.45            # cross-dissolve between shots, centred on the join
HALF = XD / 2
RATE_CAP = 0.04      # max zoom change per second (1.00 to 1.06 over 1.5 s at most)

konte = {c["id"]: c for c in json.load(open(BOARD / "konte.json"))["cuts"]}
tj = json.load(open(PROJ / "audio/S1/timing.json"))
SCENE_END = tj["total"]  # 36.67
BEAT = tj["beats"]
FULL = [0.0, 0.0, 100.0, 100.0]


def toward(s, cx=50.0, cy=50.0):
    """Box for zoom s whose centre moves toward (cx, cy) percent, clamped inside the plate."""
    w = 100.0 / s
    x = min(max(cx - w / 2, 0.0), 100 - w)
    y = min(max(cy - w / 2, 0.0), 100 - w)
    return [x, y, w, w]


def zoom(box):
    return 100.0 / box[2]


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def kbox(cid):
    p = konte[cid]["panels"][0]
    return p.get("box"), p.get("end")


SHOTS = []


def shot(n, ids, start, end, plates, cam, fades=(), note="", tracks=None, fixed=(), hold_last=0.0,
         ease="soft"):
    """plates: frame names; cam: (from_box, to_box) for the whole shot (board direction), scaled below;
    fades: [(from_idx, to_idx, abs_start, frames)]; tracks: per-plate override {name: (from, to, t0, t1, ease)}."""
    SHOTS.append(dict(n=n, ids=ids, start=start, end=end, plates=plates, cam=cam, fades=list(fades), note=note,
                      tracks=tracks or {}, fixed=set(fixed), hold_last=hold_last, ease=ease))


def board_cam(cid, vis_len, frac_len=None):
    """The board's box -> end move for cut cid, at the board's speed (part way on a shorter shot), then capped
    to RATE_CAP. Pushes keep their start framing; pull-backs keep their end framing."""
    b, e = kbox(cid)
    secs = konte[cid]["secs"]
    frac = min(1.0, (frac_len or vis_len) / secs)
    e2 = lerp(b, e, frac)
    dz = zoom(e2) - zoom(b)
    if abs(dz) > RATE_CAP * vis_len:
        k = RATE_CAP * vis_len / abs(dz)
        if dz > 0:
            e2 = lerp(b, e2, k)
        else:
            b = lerp(e2, b, k)
    return b, e2


def vis(start, end, first=False, last=False):
    return (start if first else start - HALF), (end if last else end + HALF)


# ---- the 15 shots (orchestrator's cut list, ANIM-BRIEF-S1-STEP1-V2.md) ----
T = [0.0, 2.0, 3.8, 6.5, 9.6, 11.3, 13.1, 17.1, 18.9, 20.4, 21.9, 23.5, 25.4, 27.8, 31.2, SCENE_END]


def L(i):
    a, b = vis(T[i - 1], T[i], i == 1, i == 15)
    return b - a


shot(1, ["S1-00w"], T[0], T[1], ["S1-00w"], (FULL, toward(1.05, 50, 52)),
     note="Wide. Slow push 1.00 to 1.05. Her line 1 starts at 0.35.")
shot(2, ["S1-01"], T[1], T[2], ["S1-01"], board_cam("S1-01", L(2)),
     note="Over her shoulder, push toward his face. Her line 1 ends 2.38 on this shot.")
shot(3, ["S1-02a", "S1-02b", "S1-02c"], T[2], T[3], ["S1-02a", "S1-02b", "S1-02c"], board_cam("S1-02", L(3)),
     fades=[(0, 1, 4.30, 12), (1, 2, 5.55, 12)],
     note="'Bhool jao mujhe' 3.87. a to b on 'mujhe' (4.30, 12 fr), b to c at 5.55 (12 fr), c holds into the join.")
shot(4, ["S1-03c", "S1-03d"], T[3], T[4], ["S1-03c", "S1-03d"], board_cam("S1-03c", L(4)),
     fades=[(0, 1, 8.70, 12)],
     note="His line from 6.71. c to d at 8.70 (12 fr) on 'kabhi chhodkar', d holds to the join 9.6.")
shot(5, ["S1-03ha", "S1-03hb"], T[4], T[5], ["S1-03ha", "S1-03hb"], board_cam("S1-03h", L(5)),
     fades=[(0, 1, 9.95, 14)],
     note="His line's last words run over it. Hand lifts 9.95 (14 fr, the hand moves: long dissolve), up and "
          "still from 10.53 to the join.")
shot(6, ["S1-04sa", "S1-04sb"], T[5], T[6], ["S1-04sa", "S1-04sb"], board_cam("S1-04s", L(6)),
     fades=[(0, 1, BEAT["her_shrug"] - 5 * FR, 10)],
     note="'Kaha tha to?' 11.42. a to b centred on the shrug 12.02 (10 fr). Plate c (settle) dropped: it fell "
          "on the join and made three plates in 0.5 s.")
shot(7, ["S1-04ea", "S1-04en"], T[6], T[7], ["S1-04ea", "S1-04en"], (FULL, kbox("S1-04e")[1]),
     fades=[(0, 1, 14.50, 12)],
     note="Join centred on 'Ab' side (13.1, word at 13.22). One continuous push 1.00 to 1.08 over the whole shot "
          "(v1's slow-motion speed change removed). a to b at 14.50 after 'gaya' (12 fr).")
shot(8, ["S1-05ta", "S1-05tb"], T[7], T[8], ["S1-05ta", "S1-05tb"], board_cam("S1-05t", L(8)),
     fades=[(0, 1, 17.75, 14)],
     note="Her exit 17.12 on the join. Push 1.15 to 1.18. a to b (umbrella moves on) at 17.75, 14 fr; the "
          "umbrella slide itself is a later layer.")
shot(9, ["S1-05ja", "S1-05jb"], T[8], T[9], ["S1-05ja", "S1-05jb"], board_cam("S1-05j", L(9)),
     fades=[(0, 1, BEAT["her_puddle_step"] - 4 * FR, 12)],
     note="Her boot breaks his reflection: a to b from 19.10, half way at 19.35 (the step 19.27 sound leads by 2 "
          "frames). Was a hard swap in v1; now 12 fr.")
shot(10, ["S1-05pb", "S1-05pc"], T[9], T[10], ["S1-05pb", "S1-05pc"], board_cam("S1-05p", L(10)),
     fades=[(0, 1, BEAT["her_gone"] - 7 * FR, 14)],
     note="Starts on plate b (she is far, hand lowering); plate a dropped (two dissolves in 1.5 s). b to c "
          "(the dark takes her, hand closes) centred on 'her gone' 21.32, 14 fr.")
shot(11, ["S1-06a", "S1-06b"], T[10], T[11], ["S1-06a", "S1-06b"], board_cam("S1-06", L(11)),
     fades=[(0, 1, 22.55, 12)],
     note="His gaze follows, then drops: a to b at 22.55 (12 fr).")
shot(12, ["S1-07a", "S1-07b"], T[11], T[12], ["S1-07a", "S1-07b"], board_cam("S1-07", L(12)),
     fades=[(0, 1, 24.02, 13)],
     note="Knees give 24.17: a to b 24.02 to 24.56, fully in on the splash 24.57 (13 fr, the body moves). "
          "Push 1.00 to 1.06 with the board's small tilt down.")
shot(13, ["S1-07t"], T[12], T[13], ["S1-07t"], board_cam("S1-07t", L(13)),
     note="Knelt, slow pull back to the full frame (leaving him small in the wet lane).")
shot(14, ["S1-08a", "S1-08da"], T[13], T[14], ["S1-08a", "S1-08da"], (FULL, FULL),
     fades=[(0, 1, 29.20, 14)],
     tracks={"S1-08a": (FULL, toward(1.05, 45, 70), None, None, "soft"),
             "S1-08da": (FULL, toward(1.04, 50, 30), None, None, "soft")},
     note="One shot: wide 08a dissolves into the close 08da at 29.20 (14 fr, done 29.78) so the drop hangs "
          "about 0.6 s before it lands 30.37 (the drop is a later layer). Each plate a slow push (1.05 toward "
          "him, 1.04 toward his chin).")
shot(15, ["S1-08ga", "S1-08gb", "S1-08b", "S1-08c"], T[14], T[15], ["S1-08ga", "S1-08gb", "S1-08b", "S1-08c"],
     (FULL, FULL), fades=[(0, 1, 31.75, 12), (1, 2, 33.05, 14), (2, 3, SCENE_END - 0.5 - 10 * FR, 10)],
     tracks={"S1-08ga": (FULL, toward(1.04, 50, 55), None, 33.7, "soft"),
             "S1-08gb": (FULL, toward(1.04, 50, 55), None, 33.7, "soft"),
             "S1-08b": (kbox("S1-08r")[0], kbox("S1-08r")[1], None, SCENE_END - 0.5, "inout")},
     fixed=["S1-08c"], hold_last=0.5,
     note="The grip (ga to gb at 31.75, 12 fr), then 08b at 33.05 (14 fr) already inside the board push 1.12 to 1.35 (one ease over the whole shot, about 1.20 when it appears), "
          "landing at 36.17 as the drawn match frame c dissolves in (10 fr); c still for the last 0.5 s and held "
          "under the music ring-out.")

DROPPED = [
    ("S1-01f", "her hand tightens on the umbrella"),
    ("S1-03f", "his half step (feet)"),
    ("S1-06w", "him alone, wide"),
    ("S1-07i1", "knee impact insert"),
    ("S1-08i2", "the drop in the puddle"),
]
PLATES_DROPPED = [("S1-04sc", "shot 6 settle after the shrug"), ("S1-05pa", "shot 10 first plate (her nearer)")]


def ease(kind, x):
    x = min(1.0, max(0.0, x))
    c = 0.5 - 0.5 * math.cos(math.pi * x)
    if kind == "inout":
        return c
    return 0.5 * x + 0.5 * c  # "soft": never stops inside the shot, so it keeps moving through the dissolves


def plate_box(s, name, t):
    a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == 15)
    if s["n"] == 15:
        b = s["end"] - s["hold_last"]
    if name in s["tracks"]:
        f, e, t0, t1, ek = s["tracks"][name]
        t0 = a if t0 is None else t0
        t1 = b if t1 is None else t1
        return lerp(f, e, ease(ek, (t - t0) / (t1 - t0)))
    f, e = s["cam"]
    return lerp(f, e, ease(s["ease"], (t - a) / (b - a)))


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, fr in s["fades"]:
        k = ease("inout", (t - st) / (fr * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
    return w


_cache = {}


def plate(name):
    if name not in _cache:
        im = Image.open(BOARD / "frames" / f"{name}.png").convert("RGB")
        pw, ph = im.size
        if pw / ph > 9 / 16:
            bh, bw = ph, ph * 9 / 16
        else:
            bw, bh = pw, pw * 16 / 9
        _cache[name] = (im, (pw - bw) / 2, (ph - bh) / 2, bw, bh)
    return _cache[name]


def render_plate(name, box):
    im, ox, oy, bw, bh = plate(name)
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    x1, y1 = x0 + bw * w / 100, y0 + bh * h / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x1, y1)), dtype=np.float32)


def render_shot(s, t):
    img = None
    for name, k in zip(s["plates"], weights(s, t)):
        if k <= 1e-4:
            continue
        a = render_plate(name, FULL if name in s["fixed"] else plate_box(s, name, t)) * k
        img = a if img is None else img + a
    return img


def frame(t):
    """Shot index i is on screen from T[i]-HALF to T[i+1]+HALF; joins blend the two shots."""
    t = min(t, SCENE_END - 1e-6)
    out = None
    for i, s in enumerate(SHOTS):
        a, b = vis(s["start"], s["end"], i == 0, i == len(SHOTS) - 1)
        if not (a <= t < b):
            continue
        k = 1.0
        if i > 0 and t < s["start"] + HALF:  # fading in over the previous shot
            k = ease("inout", (t - a) / XD)
        if i < len(SHOTS) - 1 and t > s["end"] - HALF:  # fading out into the next
            k = min(k, 1 - ease("inout", (t - (s["end"] - HALF)) / XD))
        if k <= 1e-4:
            continue
        a_img = render_shot(s, t) * k
        out = a_img if out is None else out + a_img
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def boxes_summary(s):
    a, b = vis(s["start"], s["end"], s["n"] == 1, s["n"] == 15)
    res = {}
    for name in s["plates"]:
        if name in s["fixed"]:
            res[name] = "still, full frame"
            continue
        f, e = (s["tracks"][name][:2] if name in s["tracks"] else s["cam"])
        res[name] = f"{zoom(f):.3f} to {zoom(e):.3f}"
    return res


def write_json():
    rows = []
    for s in SHOTS:
        rows.append(dict(shot=s["n"], ids=s["ids"], start=round(s["start"], 3), end=round(s["end"], 3),
                         length=round(s["end"] - s["start"], 3), plates=[f"frames/{p}.png" for p in s["plates"]],
                         zoom=boxes_summary(s),
                         dissolves=[{"from": s["plates"][i], "to": s["plates"][j], "start": round(st, 3),
                                     "frames": fr} for i, j, st, fr in s["fades"]],
                         note=s["note"]))
    json.dump(dict(scene="Thoda Waqt S1", version=2, fps=FPS, scene_end=SCENE_END, join_dissolve_s=XD,
                   note="Shot times are the join centres; each join is a 0.45 s cross-dissolve centred on it. "
                        "Built by build_slideshow_v2.py.", shots=rows,
                   dropped=[dict(id=a, what=b) for a, b in DROPPED],
                   plates_dropped=[dict(id=a, what=b) for a, b in PLATES_DROPPED]),
              open(HERE / "timing-shots-v2.json", "w"), indent=1)


def main():
    write_json()
    if "--json-only" in sys.argv:
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1 = float(sys.argv[i + 1]), float(sys.argv[i + 2])
        d = HERE / "_strip"
        d.mkdir(exist_ok=True)
        for n in range(round(t0 * FPS), round(t1 * FPS)):
            Image.fromarray(frame(n / FPS)).save(d / f"f{n:04d}.png")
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
