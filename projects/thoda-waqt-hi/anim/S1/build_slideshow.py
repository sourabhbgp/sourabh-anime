"""Thoda Waqt S1, animation Step 1: timed slideshow of the approved board frames on the FINAL audio.

Writes timing-cuts.json and renders S1-slideshow-v1.mp4 (1080x1920, 24 fps, H.264 + AAC).
Run from anywhere:  python3 build_slideshow.py [--json-only]

Times: cut starts are audio/S1/timing.json "cuts" (made on the final mix; "picture follows this").
Camera moves: the konte.json box -> end box (percent x, y, w, h of the 9:16 plate), eased. On a cut that got
shorter than the board, the move keeps the board's SPEED: it travels only (new length / board length) of the way.
Dissolves: board times in frames at 30 fps; in-cut times retimed (anchored to a sound where the board ties
them, otherwise proportional).
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
BOARD = PROJ / "board"
AUDIO = PROJ / "audio/S1/S1-FINAL-snehithane.wav"
OUT = HERE / "S1-slideshow-v1.mp4"
W, H, FPS = 1080, 1920, 24
F30 = 1 / 30.0  # board frame

konte = {c["id"]: c for c in json.load(open(BOARD / "konte.json"))["cuts"]}
tj = json.load(open(PROJ / "audio/S1/timing.json"))
SCENE_END = tj["total"]  # 36.67
starts = {c["id"]: c["start"] for c in tj["cuts"]}
order = [c["id"] for c in tj["cuts"]]


def centered(s):
    w = 100.0 / s
    return [(100 - w) / 2, (100 - w) / 2, w, w]


FULL = [0, 0, 100, 100]

# Per cut: plates, camera (box, end, frac of the way, ease), dissolves [(from_plate, to_plate, start_t, dur)],
# swaps (hard), and the plain-language note for S1-TIMING.md. t = seconds from the cut's new start.
P = {}


def cut(cid, plates, box=None, end=None, frac=None, ease="inout", fades=(), note="", flags=(), fixed=()):
    P[cid] = dict(plates=plates, box=box, end=end, frac=frac, ease=ease, fades=list(fades), note=note,
                  flags=list(flags), fixed=set(fixed))  # fixed = plates always shown full frame


def kbox(cid):
    p = konte[cid]["panels"][0]
    return p.get("box"), p.get("end")


def ratio(cid):
    n = new_len(cid)
    return min(1.0, n / konte[cid]["secs"])


def new_len(cid):
    i = order.index(cid)
    e = starts[order[i + 1]] if i + 1 < len(order) else SCENE_END
    return e - starts[cid]


S = starts
cut("S1-00w", ["S1-00w"], FULL, centered(1.04), 1.0,
    note="Same length. Very slow push 1.00 to 1.04 (camera note). Her first line starts at 0.35.")
b, e = kbox("S1-01")
cut("S1-01", ["S1-01"], b, e, ratio("S1-01"),
    note="Her line 1 runs on over it; cut moved to the hand-tightens beat 3.087. Push goes only part way "
         "(about 1.00 to 1.045, same speed as the board). Her shoulder parallax needs layers: later.")
cut("S1-01f", ["S1-01ia", "S1-01ib"], FULL, centered(1.05), ratio("S1-01f"),
    fades=[(0, 1, 0.20, 6 * F30)],
    note="Her hand on the umbrella; ia to ib (fingers tighten) at 0.20 s, 6 frames (the board gives no time; "
         "its motion line still describes the old feet shot).",
    flags=["DROP CANDIDATE (0.70 s)"])
t_mujhe = 4.40 - S["S1-02"]  # 'mujhe' measured in voice/02-girl.wav (voice 3.86 to 4.70)
b, e = kbox("S1-02")
cut("S1-02", ["S1-02a", "S1-02b", "S1-02c"], b, e, ratio("S1-02"),
    fades=[(0, 1, t_mujhe, 10 * F30), (1, 2, 3.2 * ratio("S1-02"), 10 * F30)],
    note="'Bhool jao mujhe' at 3.87; a to b on 'mujhe' (4.40); b to c proportional (board 3.2 s) at 5.76, "
         "before his breath and line. Pause before his line shortened by the audio.")
b, e = kbox("S1-03c")
cut("S1-03c", ["S1-03c", "S1-03d"], b, e, ratio("S1-03c"),
    fades=[(0, 1, 9.62 - S["S1-03c"], 10 * F30)],
    note="His line 6.71 to about 9.6. c to d starts as 'jaogi' ends (9.62) instead of 4.1 s in, so d holds "
         "only about 0.35 s. The board's after-line wait is gone with the shortened gap.")
cut("S1-03f", ["S1-01f", "S1-03fb"], FULL, centered(1.03), ratio("S1-03f"),
    fades=[(0, 1, 0.08, 4 * F30)],
    note="Feet, his half step: a 0.08 s then b. Only 0.31 s left between his line and her answer.",
    flags=["DROP CANDIDATE (0.31 s)"])
b, e = kbox("S1-03h")
cut("S1-03h", ["S1-03ha", "S1-03hb"], b, e, ratio("S1-03h"),
    fades=[(0, 1, 0.10, 8 * F30)],
    note="The reach: hand lifts at 0.10 s; the board's 1.9 s wait is now about 0.35 s (gap 9.9 to 11.4 "
         "cut to 1.5 s by him).",
    flags=["NEAR DROP (0.73 s)"])
t_shrug = tj["beats"]["her_shrug"] - S["S1-04s"]
b, e = kbox("S1-04s")
cut("S1-04s", ["S1-04sa", "S1-04sb", "S1-04sc"], b, e, ratio("S1-04s"),
    fades=[(0, 1, t_shrug - 3 * F30, 6 * F30), (1, 2, 1.4 * ratio("S1-04s"), 8 * F30)],
    note="'Kaha tha to?' from 11.42; a to b centred on the shrug beat 12.02; b to c proportional at 12.59.")
cut("S1-04e", ["S1-04ea", "S1-04en"], None, None, None, ease="stunned",
    fades=[(0, 1, 1.4, 12 * F30)],
    note="Same length. Cut 0.10 s before 'Ab' (13.22). Push 1.00 to 1.06 by 1.4 s ('gaya' ends 14.45), "
         "a to b at 1.4 s, then the push eases to a stop at 1.08. Hard cut out on her exit 17.12.")
b, e = kbox("S1-05t")
cut("S1-05t", ["S1-05ta", "S1-05tb"], b, e, 1.0,
    fades=[(0, 1, 0.80, 15 * F30)],
    note="Same length, hard cut in on her exit 17.12. Push 1.15 to 1.18. The umbrella's slide is a cut-out "
         "layer job (later); here a to b is a 0.5 s dissolve at 0.8 s.")
b, e = kbox("S1-05j")
cut("S1-05j", ["S1-05ja", "S1-05jb"], b, e, 1.0,
    fades=[(0, 1, tj["beats"]["her_puddle_step"] - S["S1-05j"], 0.0)],
    note="Same length. Hard swap a to b on the puddle step 19.27.")
b, e = kbox("S1-05p")
cut("S1-05p", ["S1-05pa", "S1-05pb", "S1-05pc"], b, e, ratio("S1-05p"),
    fades=[(0, 1, 0.6 * ratio("S1-05p"), 10 * F30),
           (1, 2, tj["beats"]["her_gone"] - S["S1-05p"] - 6 * F30, 12 * F30)],
    note="Starts on 'colder' 20.02. a to b proportional (20.49); b to c centred on 'her gone' 21.32 so the "
         "hand-closed plate gets about 0.3 s alone.")
b, e = kbox("S1-06")
cut("S1-06", ["S1-06a", "S1-06b"], b, e, ratio("S1-06"),
    fades=[(0, 1, 0.9 * ratio("S1-06"), 10 * F30)],
    note="Halved by the cut gap (her gone to his knees: 2.85 s). Gaze drops (b) at 0.46 s.")
cut("S1-06w", ["S1-06w"], FULL, FULL, 1.0,
    note="Halved by the same gap. Held still (board).")
b, e = kbox("S1-07")
t_knees = tj["beats"]["knees_give"] - S["S1-07"]
cut("S1-07", ["S1-07a", "S1-07b"], b, e, ratio("S1-07"), ease="in",
    fades=[(0, 1, t_knees, 12 * F30)],
    note="Hold on a, b (knees give) from the knees-give beat 24.17, fully in at the impact cut. Creeping "
         "push, faster at the end (part way, board speed).")
b, e = kbox("S1-07i1")
cut("S1-07i1", ["S1-07i1"], b, e, 1.0,
    note="Same length. Hard cut on the knee splash 24.57.")
b, e = kbox("S1-07t")
cut("S1-07t", ["S1-07t"], b, e, 1.0,
    note="Same length. Starts on S1-05t's last box, pulls back to full.")
cut("S1-08a", ["S1-08a"], FULL, FULL, 1.0, note="Same length. Held still (board gives no move).")
cut("S1-08d", ["S1-08da"], FULL, FULL, 1.0,
    note="Same length. Locked camera. The drop lands at 1.0 s = 30.37 (the drop is the motion layer, later).")
cut("S1-08g", ["S1-08ga", "S1-08gb"], FULL, FULL, 1.0,
    fades=[(0, 1, 0.50, 10 * F30)],
    note="Same length, still. The grip (b) at 0.5 s (the board gives no time).")
cut("S1-08i2", ["S1-08i2"], FULL, FULL, 1.0, note="Same length, still. The puddle drop at 0.3 s (33.07).")
b, e = kbox("S1-08r")
cut("S1-08r", ["S1-08b", "S1-08c"], b, e, 1.0, ease="hold_last", fixed=["S1-08c"],
    fades=[(0, 1, 2.20, 9 * F30)],
    note="Same length (3.0 s; its motion line's 4.8 s is from before the retime). Push 1.12 to 1.35 over "
         "2.5 s, dissolving into the drawn match frame c as it lands; c still for the last 0.5 s and held "
         "under the music ring-out to the end of the audio.")


def ease_fn(kind, x):
    x = min(1.0, max(0.0, x))
    if kind == "in":
        return 1 - math.cos(x * math.pi / 2)
    return 0.5 - 0.5 * math.cos(math.pi * x)


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def camera(cid, t, L):
    c = P[cid]
    if c["ease"] == "stunned":  # S1-04e: 1.00->1.06 by 1.4 s (ease in), then decays toward 1.08
        endbox = kbox("S1-04e")[1]  # 1.08
        u1 = (100 - 100 / 1.06) / (100 - endbox[2])
        if t <= 1.4:
            u = u1 * (1 - math.cos((t / 1.4) * math.pi / 2))
        else:
            v0 = u1 * (math.pi / 2) / 1.4
            k = v0 / (1 - u1)  # matches the speed at 1.4 s
            T = L - 1.4
            u = u1 + (1 - u1) * (1 - math.exp(-k * (t - 1.4))) / (1 - math.exp(-k * T))
        return lerp(FULL, endbox, u)
    if c["ease"] == "hold_last":
        u = ease_fn("inout", t / (L - 0.5))
    else:
        u = ease_fn(c["ease"], t / L)
    return lerp(c["box"], c["end"], u * c["frac"])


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


def weights(cid, t):
    c = P[cid]
    w = [1.0] + [0.0] * (len(c["plates"]) - 1)
    for a, b, st, du in c["fades"]:
        if du == 0:
            k = 1.0 if t >= st else 0.0
        else:
            k = ease_fn("inout", (t - st) / du)
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[b] += k
    return w


def timing_rows():
    rows = []
    for cid in order:
        c = P[cid]
        L = new_len(cid)
        st = starts[cid]
        if c["ease"] == "stunned":
            boxes = (FULL, kbox("S1-04e")[1])
        else:
            boxes = (c["box"], lerp(c["box"], c["end"], c["frac"]))
        rows.append(dict(
            id=cid, start=round(st, 3), length=round(L, 3), board_secs=konte[cid]["secs"],
            shortened_by=round(konte[cid]["secs"] - L, 3),
            plates=[f"frames/{p}.png" for p in c["plates"]],
            camera={"from_box": [round(v, 2) for v in boxes[0]], "to_box": [round(v, 2) for v in boxes[1]],
                    "ease": c["ease"], "fraction_of_board_move": round(c["frac"], 3) if c["frac"] else 1.0},
            dissolves=[{"from": c["plates"][a], "to": c["plates"][b], "start": round(st + s, 3),
                        "length": round(d, 3), "kind": "hard swap" if d == 0 else "crossfade"}
                       for a, b, s, d in c["fades"]],
            note=c["note"], flags=c["flags"]))
    return rows


def main():
    rows = timing_rows()
    json.dump(dict(scene="Thoda Waqt S1", fps=FPS, audio=str(AUDIO.relative_to(PROJ)), scene_end=SCENE_END,
                   note="Cut starts from audio/S1/timing.json (final mix). Boxes are percent x, y, w, h of the "
                        "9:16 plate. Built by build_slideshow.py.", cuts=rows),
              open(HERE / "timing-cuts.json", "w"), indent=1)
    if "--json-only" in sys.argv:
        return
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", str(AUDIO)]).decode())
    nframes = round(dur * FPS)
    frame_cut = []
    for n in range(nframes):
        t = n / FPS
        cid = order[0]
        for c in order:
            if round(starts[c] * FPS) <= n:
                cid = c
        frame_cut.append(cid)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
         str(OUT)], stdin=subprocess.PIPE)
    end_frame = round(SCENE_END * FPS)
    last = None
    for n in range(nframes):
        if n >= end_frame and last is not None:  # music ring-out: hold the last frame
            enc.stdin.write(last)
            continue
        cid = frame_cut[n]
        t = n / FPS - starts[cid]
        L = new_len(cid)
        box = camera(cid, t, L)
        w = weights(cid, t)
        img = None
        for name, k in zip(P[cid]["plates"], w):
            if k <= 1e-4:
                continue
            a = render_plate(name, FULL if name in P[cid]["fixed"] else box) * k
            img = a if img is None else img + a
        last = np.clip(img + 0.5, 0, 255).astype(np.uint8).tobytes()
        enc.stdin.write(last)
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
