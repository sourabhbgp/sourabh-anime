"""Darwaza Scene 1, video step 1: the approved board frames on the Scene 1 audio. Slideshow only
(no lip sync, no in-betweens, no motion design). Same method as anim/H/build_slideshow.py: sub-pixel LANCZOS
zoom boxes, cosine-eased dissolves, every shot a slow continuous push (S1-07: the scene's one move, a pull back).

Clock = the reel clock (the Hook starts at 0; audio/S1/timing.json). Scene 1 = reel 5.5 to 40.91 (frames 165 to
1226 at 30 fps). From 5.5 the picture is the Hook's H-04 floor frame (locked, as in the Hook), the young voice
starts over it, then the 0.8 s time dissolve 6.0 to 6.8 into S1-01 (timing.json "dissolve", konte S1-01).
Every other join: 0.4 s dissolve centred on the cut in timing.json. Pose swaps: 10 to 14 frame dissolves.

Writes S1-slideshow-v1.mp4 (Scene 1 alone, its own audio file from 5.5) and HS1-joined-v1.mp4 (the approved
Hook step 2 frames 0 to 164, rendered by anim/H/build_step2.py, then this, one encode; audio = H-mix.wav to 5.5 s, then the Scene 1 file).
Run: ../H/py build_slideshow.py [--audio A|B|path.wav] [--strip T0 T1] [--no-joined]
"""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]
FR_DIR = PROJ / "board/frames"
TJ = json.load(open(PROJ / "audio/S1/timing.json"))
W, H, FPS = 1080, 1920, 30
FR = 1 / FPS
T0, T_END = TJ["file_starts_at"], TJ["file_ends_at"]          # 5.5, 40.91
N0, N_END = round(T0 * FPS), round(T_END * FPS)               # 165, 1227
B = TJ["beats"]
XD = 0.4
HALF = XD / 2
FULL = [0.0, 0.0, 100.0, 100.0]


def toward(s, cx, cy):
    w = 100.0 / s
    return [min(max(cx - w / 2, 0.0), 100 - w), min(max(cy - w / 2, 0.0), 100 - w), w, w]


def kbox(cid, i=0):
    p = KONTE[cid]["panels"][i]
    return p.get("box"), p.get("end")


KONTE = {c["id"]: c for c in json.load(open(PROJ / "board/konte.json"))["cuts"]}

# cut times (join centres) from timing.json; S1-01 starts with the 0.8 s time dissolve from H-04
CUT = [B["cut_s1_02"], B["cut_s1_03"], B["cut_s1_04"], B["cut_s1_05"], B["cut_s1_06"], B["cut_s1_07"],
       B["cut_s1_08"]]
DIS0, DIS1 = B["dissolve"]                                      # 6.0, 6.8

# shots: id, plates, visible (a, b), camera kind, pose fades [(i, j, start, frames)], note
SHOTS = [
    dict(id="H-04", plates=["H-04"], a=T0, b=DIS1, cam=("still",), fades=[],
         note="The Hook's floor frame, locked; the young voice 'Haan...' starts over it at 5.50."),
    dict(id="S1-01", plates=["S1-01"], a=DIS0, b=CUT[0] + HALF, cam=("box", *kbox("S1-01")), fades=[],
         note="0.8 s time dissolve from H-04 (6.0 to 6.8), the door in the same place; push 1.00 to 1.04."),
    dict(id="S1-02", plates=["S1-02a", "S1-02b"], a=CUT[0] - HALF, b=CUT[1] + HALF, cam=("box", *kbox("S1-02")),
         fades=[(0, 1, 11.30, 14)],
         note="a under 'Wahan ki thand alag hoti hai, beta' (pats 9.23, 10.51); fold 11.07; a to b 11.30 to 11.77 "
              "(14 fr), b in on the lift 11.74, holds under his line. Push 1.00 to 1.06."),
    dict(id="S1-03", plates=["S1-03a", "S1-03b"], a=CUT[1] - HALF, b=CUT[2] + HALF, cam=("box", *kbox("S1-03")),
         fades=[(0, 1, B["hurt_hold"][1], 12)],
         note="'Yahin rehne do. Aake pehnunga.' 18.04 to 19.73; her hurt holds 19.73 to 20.73; a to b (the small "
              "smile) 20.73 to 21.13 (12 fr), the horn 20.78. Push 1.00 to 1.04 toward her (konte box)."),
    dict(id="S1-04", plates=["S1-04"], a=CUT[2] - HALF, b=CUT[3] + HALF, cam=("box", *kbox("S1-04")), fades=[],
         note="Close-up at the door: 'Jao, beta. Khoob bada banna. Meri chinta mat karna.' 22.95 to 26.87. "
              "Push 1.00 to 1.02 (konte box)."),
    dict(id="S1-05", plates=["S1-05"], a=CUT[3] - HALF, b=CUT[4] + HALF, cam=("box", FULL, toward(1.04, 62, 58)),
         fades=[], note="He touches her feet (bend 27.13), her hand on his head. 1.80 s. Push 1.00 to 1.04."),
    dict(id="S1-06", plates=["S1-06a", "S1-06b"], a=CUT[4] - HALF, b=CUT[5] + HALF, cam=("box", *kbox("S1-06")),
         fades=[(0, 1, 29.65, 12)],
         note="'Bas two-three saal, Mummy. Phir wapas aa jaunga.' 29.35 to 32.15; her hand leaves his head 29.65 to "
              "30.05 (12 fr). Push 1.00 to 1.04 (konte box)."),
    dict(id="S1-07", plates=["S1-07a", "S1-07b", "S1-07c"], a=CUT[5] - HALF, b=CUT[6] + HALF, cam=("pull",),
         fades=[(0, 1, 34.25, 12), (1, 2, 36.60, 12)],
         note="From the lane, on the crop [18,26,64,64] with a slow drift. 'Mudna nahi!' 33.63; a to b (grin, hand "
              "back over his shoulder) 34.25 to 34.65; b to c (he has got in) 36.60 to 37.00, before the car door "
              "37.01. THE ONE MOVE: pull back 37.31 to 39.11, scale 1.56 to 1.00 (log-eased), she small in the door."),
    dict(id="S1-08", plates=["S1-08a", "S1-08b"], a=CUT[6] - HALF, b=T_END, cam=("box_stop", *kbox("S1-08")),
         fades=[(0, 1, B["door_shut"] - 10 * FR, 10)],
         note="Inside, the master: the door shuts, b fully in on the door sound 39.61 (10 fr); holds 1.3 s to "
              "40.91. Push 1.00 to 1.02, easing to a stop at the end."),
]
CROP7 = [18.0, 26.0, 64.0, 64.0]
DRIFT7 = [18.8, 26.0, 64.0, 64.0]         # a slow drift right while he walks (content moves left)
PULL0, PULL1 = B["pull"], B["pull"] + 1.8


def cos_ease(x):
    x = min(1.0, max(0.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def soft(x):
    x = min(1.0, max(0.0, x))
    return 0.5 * x + 0.5 * cos_ease(x)


def lerp(a, b, u):
    return [a[i] + (b[i] - a[i]) * u for i in range(4)]


def cam_box(s, t):
    kind = s["cam"][0]
    u = (t - s["a"]) / (s["b"] - s["a"])
    if kind == "still":
        return FULL
    if kind == "box":
        return lerp(s["cam"][1], s["cam"][2], soft(u))
    if kind == "box_stop":
        return lerp(s["cam"][1], s["cam"][2], cos_ease(u))
    # S1-07: drift on the crop, then the log-eased pull back to the full plate
    if t < PULL0:
        return lerp(CROP7, DRIFT7, (t - s["a"]) / (PULL0 - s["a"]))
    k = cos_ease((t - PULL0) / (PULL1 - PULL0))
    s0, s1 = 100.0 / DRIFT7[2], 1.0
    sc = math.exp(math.log(s0) + (math.log(s1) - math.log(s0)) * k)
    c0 = (DRIFT7[0] + DRIFT7[2] / 2, DRIFT7[1] + DRIFT7[3] / 2)
    cx, cy = c0[0] + (50 - c0[0]) * k, c0[1] + (50 - c0[1]) * k
    return toward(sc, cx, cy)


def weights(s, t):
    w = [1.0] + [0.0] * (len(s["plates"]) - 1)
    for i, j, st, n in s["fades"]:
        k = cos_ease((t - st) / (n * FR))
        if k > 0:
            w = [x * (1 - k) for x in w]
            w[j] += k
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
    if pw / ph > 9 / 16:
        bh, bw = ph, ph * 9 / 16
    else:
        bw, bh = pw, pw * 16 / 9
    ox, oy = (pw - bw) / 2, (ph - bh) / 2
    x, y, w, h = box
    x0, y0 = ox + bw * x / 100, oy + bh * y / 100
    return np.asarray(im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw * w / 100, y0 + bh * h / 100)),
                      dtype=np.float32)


def render_shot(s, t):
    box = cam_box(s, t)
    img = None
    for name, k in zip(s["plates"], weights(s, t)):
        if k > 1e-4:
            a = render_plate(name, box) * k
            img = a if img is None else img + a
    return img


def frame(n):
    """n = reel frame (165 .. 1226)."""
    t = n / FPS
    out = None
    for i, s in enumerate(SHOTS):
        if not (s["a"] <= t < s["b"]):
            continue
        k = 1.0
        if i == 1:                                    # time dissolve in from H-04
            k = cos_ease((t - DIS0) / (DIS1 - DIS0))
        elif i > 1 and t < s["a"] + XD:
            k = cos_ease((t - s["a"]) / XD)
        if i == 0 and t >= DIS0:
            k = 1 - cos_ease((t - DIS0) / (DIS1 - DIS0))
        elif 0 < i < len(SHOTS) - 1 and t > s["b"] - XD:
            k = min(k, 1 - cos_ease((t - (s["b"] - XD)) / XD))
        if k <= 1e-4:
            continue
        a = render_shot(s, t) * k
        out = a if out is None else out + a
    return np.clip(out + 0.5, 0, 255).astype(np.uint8)


def audio_arg():
    a = sys.argv[sys.argv.index("--audio") + 1] if "--audio" in sys.argv else "A"
    if a in TJ["files"]:
        return a, PROJ / "audio/S1" / TJ["files"][a]
    return Path(a).stem, Path(a)


def encoder(path, audio_inputs, afilter):
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-"]
    for a in audio_inputs:
        cmd += ["-i", str(a)]
    cmd += ["-filter_complex", afilter, "-map", "0:v", "-map", "[aout]", "-c:v", "libx264", "-preset", "slow",
            "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-shortest",
            "-movflags", "+faststart", str(path)]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE)


def write_timing(tag):
    rows = []
    starts = [T0, DIS0] + [c for c in CUT]
    ends = [DIS0, CUT[0]] + CUT[1:] + [T_END]
    for s, st, en in zip(SHOTS, starts, ends):
        rows.append(dict(id=s["id"], plates=s["plates"], start=round(st, 3), end=round(en, 3),
                         length=round(en - st, 3), fades=[dict(frm=s["plates"][i], to=s["plates"][j],
                         start=round(a, 3), frames=n) for i, j, a, n in s["fades"]], note=s["note"]))
    json.dump(dict(scene="Darwaza S1", clock="reel seconds", fps=FPS, audio=tag, join_dissolve=XD,
                   time_dissolve=[DIS0, DIS1], shots=rows), open(HERE / "timing-shots-v1.json", "w"), indent=1)


def main():
    tag, AUDIO = audio_arg()
    write_timing(tag)
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        a, b = round(float(sys.argv[i + 1]) * FPS), round(float(sys.argv[i + 2]) * FPS)
        d = HERE / "_strip"
        d.mkdir(exist_ok=True)
        for n in range(a, b):
            Image.fromarray(frame(n)).save(d / f"f{n:04d}.png")
        return
    sfx = "" if tag == "A" else f"-{tag}"
    enc1 = encoder(HERE / f"S1-slideshow-v1{sfx}.mp4", [AUDIO], "[1:a]anull[aout]")
    joined = "--no-joined" not in sys.argv
    if joined:
        HMIX = PROJ / "audio/H/H-mix.wav"
        enc2 = encoder(HERE / f"HS1-joined-v1{sfx}.mp4", [HMIX, AUDIO],
                       f"[1:a]atrim=0:{T0},asetpts=PTS-STARTPTS[h];[2:a]asetpts=PTS-STARTPTS[s];"
                       f"[h][s]concat=n=2:v=0:a=1[aout]")
        # the Hook frames come straight from the approved Hook step 2 build (same deterministic render as
        # H-step2-v1.mp4), not decoded from the mp4: decoding gave a 1.3-level brightness step at the seam
        sys.path.insert(0, str(PROJ / "anim/H"))
        import build_step2 as hook
        for n in range(N0):
            enc2.stdin.write(hook.frame(n).tobytes())
    for n in range(N0, N_END):
        fb = frame(n).tobytes()
        enc1.stdin.write(fb)
        if joined:
            enc2.stdin.write(fb)
    for e in [enc1] + ([enc2] if joined else []):
        e.stdin.close()
        e.wait()
    print("scene frames", N_END - N0, "audio", AUDIO.name)


if __name__ == "__main__":
    main()
