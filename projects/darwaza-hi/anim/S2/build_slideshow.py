"""Darwaza Scene 2, video step 1: the approved board frames on the approved Scene 2 audio. Slideshow only (no lip
sync, no in-betweens, no motion design). Same method as anim/H and anim/S1: sub-pixel LANCZOS zoom boxes,
cosine-eased dissolves, every shot a slow continuous push; S2-08 carries the scene's one move (the push on her face
as the call dies).

Reel clock (audio/S2/timing.json): Scene 2 = reel 40.91 to 73.28. It opens with the 0.8 s time dissolve on the same
master plate from S1-08b (40.91 to 41.71; S2-01a registers on S1-08b within 0.1 px, and S2-01's push starts from
S1-08's end framing so the room never moves). Joins are 0.4 s dissolves; S2-04 to S2-05 is the 0.8 s years dissolve
(timing.json dissolve2). Pose swaps 10 to 14 frames.

S2-02 (the bell box) is 0.58 s in the audio plan, under the 1.5 s floor: it is held 43.71 to 44.89 (1.18 s, the
plan's "1.0 s"), its dissolve in ending ON the first tone 43.91 so the bell rings on a clean picture of the box, and
S2-03 starts on her laugh 44.89 (the chair 44.59 is heard over the bell box). No 2 px tremble (no shake).

Writes S2-slideshow-v1.mp4 (Scene 2 alone, S2-mix.wav from its first sample) and HS12-joined-v1.mp4 (reel 0 to
73.28: the Hook step 2 frames from anim/H/build_step2.py, Scene 1 from anim/S1/build_slideshow.py, then Scene 2, one
encode; audio = H-mix.wav to 5.50, S1-mix.wav to 40.78, S1-tail.wav to 40.91, S2-mix.wav, 10 ms crossfades placed on
the reel clock, the audio/S2 join recipe without its 20 ms drift).
Run: ../H/py build_slideshow.py [--strip T0 T1] [--no-joined]
"""
import importlib.util, json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FR_DIR = PROJ / "board/frames"
TJ = json.load(open(PROJ / "audio/S2/timing.json"))
AUDIO = PROJ / "audio/S2" / TJ["files"]["A"]
W, H, FPS = 1080, 1920, 30
FR = 1 / FPS
T0, T_END = TJ["file_starts_at"], TJ["file_ends_at"]            # 40.91, 73.28
B = TJ["beats"]
FULL = [0.0, 0.0, 100.0, 100.0]
KONTE = {c["id"]: c for c in json.load(open(PROJ / "board/konte.json"))["cuts"]}


def kend(cid):
    return KONTE[cid]["panels"][0].get("end")


def toward(s, cx, cy):
    w = 100.0 / s
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def j(c, d=0.4):
    return (c - d / 2, c + d / 2)


# joins between consecutive shots (start, end of the dissolve)
JOINS = [
    (B["dissolve"][0], B["dissolve"][1]),        # S1-08b -> S2-01: time dissolve, same plate
    (B["bell3"] - 0.4, B["bell3"]),              # S2-01 -> S2-02: the box clean on the first tone
    j(44.89),                                    # S2-02 -> S2-03: on her laugh
    j(B["cut_s2_04"]),                           # S2-03 -> S2-04
    (B["dissolve2"][0], B["dissolve2"][1]),      # S2-04 -> S2-05: years pass
    j(B["cut_s2_06"]),
    j(B["cut_s2_07"]),
    j(B["cut_s2_08"]),
    j(B["cut_s2_09"]),
]
S108_END = [1.0, 1.0, 98.0, 98.0]                # S1-08's push end (anim/S1)
S208_END = kend("S2-08")                         # [6, 2, 90, 90]: 1.11 toward her face
SHOTS = [
    dict(id="S1-08b", plates=["S1-08b"], cam=("still", S108_END), fades=[],
         note="Scene 1's last frame, held at its end framing under the time dissolve."),
    dict(id="S2-01", plates=["S2-01a", "S2-01b"], cam=("box", S108_END, [2.5, 2.5, 95.0, 95.0]),
         fades=[(0, 1, B["plate"] - 12 * FR, 12)],
         note="Time dissolve 40.91 to 41.71 on the same plate. 'Mummy! Aaj pehli salary aayi hai!' 41.06 to 43.48; "
              "her laugh 42.31; a to b (she draws his plate back) 42.61 to 43.01, in on the plate sound. Push 1.02 to "
              "1.05 (continuing S1-08's)."),
    dict(id="S2-02", plates=["S2-02"], cam=("box", FULL, toward(1.02, 50, 50)), fades=[],
         note="The bell box: dissolve in 43.51 to 43.91, clean on bell 3 (43.91) and the dong (44.41), out on her "
              "laugh. 1.18 s (the plan's 1.0 s; the audio cut list had 0.58 s). Push 1.00 to 1.02."),
    dict(id="S2-03", plates=["S2-03a", "S2-03b"], cam=("box", FULL, kend("S2-03")),
         fades=[(0, 1, 45.30, 10)],
         note="Half out of her chair, eyes on the door; she laughs at herself 44.89, a to b 45.30 to 45.63. "
              "'Ghanti baji toh laga... tum aa gaye.' 46.30 to 48.88; his laugh and 'Main nahi hoon, Mummy!' from "
              "48.53. Push 1.00 to 1.05."),
    dict(id="S2-04", plates=["S2-04a", "S2-04b"], cam=("box", FULL, kend("S2-04")),
         fades=[(0, 1, B["hug"] - 14 * FR, 14)],
         note="The door: the courier's hands, 'Parcel hai, maine bheja hai.' to 52.57; box taken 51.97; a to b "
              "52.30 to 52.77, in on the hug; hug held to 53.77. Push 1.00 to 1.03."),
    dict(id="S2-05", plates=["S2-05"], cam=("box", FULL, kend("S2-05")), fades=[],
         note="Years dissolve 54.07 to 54.87. The wide, paler, five boxes, the thermometer; ring 54.42, cough "
              "55.07, she answers 55.62. Push 1.00 to 1.04."),
    dict(id="S2-06", plates=["S2-06"], cam=("box", FULL, kend("S2-06")), fades=[],
         note="'Mummy, two minutes mein meeting hai... tabiyat theek hai?' 55.87 to 59.68, her eyes on the "
              "thermometer. Push 1.00 to 1.04."),
    dict(id="S2-07", plates=["S2-07a", "S2-07b"], cam=("box", FULL, kend("S2-07")),
         fades=[(0, 1, B["therm"] - 10 * FR, 10)],
         note="Her hand: a to b (the thermometer face down) 60.30 to 60.63, in on the tap 60.63; held to 61.63. "
              "Push 1.00 to 1.02."),
    dict(id="S2-08", plates=["S2-08a", "S2-08b", "S2-08c"], cam=("s208",),
         fades=[(0, 1, B["hold_phone"][0], 10), (1, 2, B["bell4"], 10)],
         note="'Bilkul theek hoon, beta. Abhi so ke uthi thi.' 61.93 to 65.38; 'Achha. Main call back karta hoon.' "
              "65.56 to 67.23; the line dies 67.38. Very slow push 1.00 to 1.02, then THE ONE MOVE 67.38 to 69.28, "
              "1.02 to 1.11 toward her face, easing out. a to b (the smile goes) 67.58 to 67.91; b to c (her head to "
              "the door) on bell 4, 68.88 to 69.21."),
    dict(id="S2-09", plates=["S2-09a", "S2-09b"], cam=("box_stop", FULL, kend("S2-09")),
         fades=[(0, 1, B["box_set"] - 14 * FR, 14)],
         note="The door again: nobody, a box on the mat; lift 70.88, a to b 71.31 to 71.78, in on the set; held to "
              "73.28. Push 1.00 to 1.03, easing to a stop."),
]
for i, s in enumerate(SHOTS):
    s["a"] = JOINS[i - 1][0] if i else T0
    s["b"] = JOINS[i][1] if i < len(JOINS) else T_END
    if i == 0:
        s["b"] = JOINS[0][1]


def cos_ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def soft(x):
    x = min(1.0, max(0.0, x))
    return 0.5 * x + 0.5 * cos_ease(x)


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def s208_box(t, s):
    m0 = B["call_drop"]
    m1 = m0 + 1.9
    if t < m0:
        z = 1.0 + 0.02 * (t - s["a"]) / (m0 - s["a"])
    else:
        u = min(1.0, (t - m0) / (m1 - m0))
        e = 1 - (1 - u) ** 2                       # starts moving at once, eases out
        z = 1.02 + (100.0 / S208_END[2] - 1.02) * e
    p = (1 - 1 / z) / (1 - S208_END[2] / 100.0)
    w = 100.0 / z
    return [S208_END[0] * p, S208_END[1] * p, w, w]


def cam_box(s, t):
    k = s["cam"][0]
    u = (t - s["a"]) / (s["b"] - s["a"])
    if k == "still":
        return s["cam"][1]
    if k == "box":
        return lerp(s["cam"][1], s["cam"][2], soft(u))
    if k == "box_stop":
        return lerp(s["cam"][1], s["cam"][2], cos_ease(u))
    return s208_box(t, s)


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, jj, st, n in s["fades"]:
        k = cos_ease((t - st) / (n * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[jj] += k
    return w


_cache = {}


def plate(name):
    if name not in _cache:
        im = Image.open(FR_DIR / f"{name}.png").convert("RGB")
        if im.size != (941, 1672):
            im = im.resize((941, 1672), Image.LANCZOS)
        _cache[name] = im
    return _cache[name]


def render_plate(name, box):
    im = plate(name)
    pw, ph = im.size
    bw, bh = (ph * 9 / 16, ph) if pw / ph > 9 / 16 else (pw, pw * 16 / 9)
    ox, oy = (pw - bw) / 2, (ph - bh) / 2
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


def frame_t(t):
    t = min(t, T_END - 1e-6)
    out = None
    for i, s in enumerate(SHOTS):
        if not (s["a"] <= t < s["b"]) and not (i == 0 and t < s["a"]):
            continue
        k = 1.0
        if i > 0:
            a, b = JOINS[i - 1]
            k = cos_ease((t - a) / (b - a))
        if i < len(JOINS):
            a, b = JOINS[i]
            k = min(k, 1 - cos_ease((t - a) / (b - a)))
        if k <= 1e-4:
            continue
        box = cam_box(s, t)
        img = None
        for name, wgt in zip(s["plates"], weights(s, t)):
            if wgt > 1e-4:
                r = render_plate(name, box) * wgt
                img = r if img is None else img + r
        out = img * k if out is None else out + img * k
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(Path(path).parent))
    spec.loader.exec_module(m)
    return m


def wav_read(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "2", "-ar", "48000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


def joined_audio(out_path):
    """Reel 0 to T_END: H-mix to 5.50, S1-mix to 40.78, S1-tail to 40.91, S2-mix; 10 ms linear crossfades, every
    file placed at its own reel time (no drift)."""
    SR = 48000
    S1T = json.load(open(PROJ / "audio/S1/timing.json"))
    n = round(T_END * SR)
    mix = np.zeros((n, 2), np.float64)
    xf = 0.01

    def place(x, t_file0, t_from, t_to, fade_in, fade_out):
        i0, i1 = round(t_from * SR), min(n, round(t_to * SR))
        seg = x[i0 - round(t_file0 * SR): i1 - round(t_file0 * SR)].astype(np.float64)
        g = np.ones(len(seg))
        tt = (np.arange(i0, i0 + len(seg))) / SR
        if fade_in:
            g *= np.clip((tt - t_from) / xf, 0, 1)
        if fade_out:
            g *= np.clip((t_to - tt) / xf, 0, 1)
        mix[i0:i0 + len(seg)] += seg * g[:, None]

    place(wav_read(PROJ / "audio/H/H-mix.wav"), 0.0, 0.0, 5.5, False, False)
    c1 = 40.78
    place(wav_read(PROJ / "audio/S1/S1-mix.wav"), S1T["file_starts_at"], 5.5, c1 + xf / 2, False, True)
    place(wav_read(PROJ / "audio/S1/S1-tail.wav"), S1T["tail_for_join"]["starts_at"], c1 - xf / 2, T0 + xf, True, True)
    place(wav_read(AUDIO), T0, T0, T_END, True, False)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-c:a", "pcm_s24le", str(out_path)], input=mix.astype(np.float32).tobytes(), check=True)


def encoder(path, audio):
    return subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf",
         "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest", "-movflags",
         "+faststart", str(path)], stdin=subprocess.PIPE)


def write_timing():
    rows = []
    for i, s in enumerate(SHOTS[1:], 1):
        st = (JOINS[i - 1][0] + JOINS[i - 1][1]) / 2 if i > 1 else T0
        en = (JOINS[i][0] + JOINS[i][1]) / 2 if i < len(JOINS) else T_END
        rows.append(dict(id=s["id"], plates=s["plates"], start=round(st, 3), end=round(en, 3), length=round(en - st, 3),
                         visible=[round(s["a"], 3), round(s["b"], 3)],
                         fades=[dict(frm=s["plates"][a], to=s["plates"][b], start=round(c, 3), frames=n)
                                for a, b, c, n in s["fades"]], note=s["note"]))
    json.dump(dict(scene="Darwaza S2", clock="reel seconds", fps=FPS, joins=[[round(a, 3), round(b, 3)] for a, b in JOINS],
                   shots=rows), open(HERE / "timing-shots-v1.json", "w"), indent=1)


def main():
    write_timing()
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        a, b = float(sys.argv[i + 1]), float(sys.argv[i + 2])
        d = HERE / "_strip"
        d.mkdir(exist_ok=True)
        n = 0
        while a + n * FR < b:
            Image.fromarray(frame_t(a + n * FR)).save(d / f"t{a + n * FR:07.3f}.png")
            n += 1
        return
    n_alone = round((T_END - T0) * FPS)
    enc1 = encoder(HERE / "S2-slideshow-v1.mp4", AUDIO)
    for k in range(n_alone):
        enc1.stdin.write(frame_t(T0 + k * FR).tobytes())
    enc1.stdin.close()
    enc1.wait()
    print("scene 2 alone:", n_alone, "frames")
    if "--no-joined" in sys.argv:
        return
    tmp = Path(sys.argv[sys.argv.index("--tmp") + 1]) if "--tmp" in sys.argv else HERE / "_joined-audio.wav"
    joined_audio(tmp)
    hook = load_module("hook_step2", PROJ / "anim/H/build_step2.py")
    s1 = load_module("s1_slideshow", PROJ / "anim/S1/build_slideshow.py")
    n_end = round(T_END * FPS)
    enc2 = encoder(HERE / "HS12-joined-v1.mp4", tmp)
    for n in range(n_end):
        if n < s1.N0:
            f = hook.frame(n)
        elif n < s1.N_END:
            f = s1.frame(n)
        else:
            f = frame_t(n / FPS)
        enc2.stdin.write(f.tobytes())
    enc2.stdin.close()
    enc2.wait()
    tmp.unlink()
    print("joined:", n_end, "frames")


if __name__ == "__main__":
    main()
