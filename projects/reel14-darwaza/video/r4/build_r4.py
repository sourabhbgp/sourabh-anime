#!/usr/bin/env python3
"""Reel 14 Darwaza r4 (BUILD-R4-BRIEF.md, 2026-12-04): hook + scene 2 + shoe time jump + scene 3 on the emotional
pace of director/EMOTION-PACING.md, one picture, audio sound/r4/hook-s2-s3-r4.wav (mix_r4.py). 1480 frames, 49.33 s.
Every frame used is approved; nothing is drawn or edited here. Sources: hook video/hook/src7 (build_short_r3.py),
scene 2 video/s2/src (build_s2_r3.py), new and changed frames video/r4/src (board copies + upscale_art.sh).

Reel frames:
  0-222    hook = build_short_r3 with +0.7 s still on H9f: output 155-185 plays hook 155-165 slowly (the camera keeps
           creeping), then hook frame = output - 21 (soften from 186, bloom from 197).
  223-480  scene 2 = build_s2_r3's shots retimed: 03b held 1.0 s (bell dead 150, +0.6 s silence), 02c 180, 02d 198
           held 2.0 s; scene 2 local 258 = the shoes.
  481-708  THE JUMP, one camera (z 1.00 > 1.10, centred on the shoes, fx 0.47, never drifting right): S2-04b 3.0 s >
           30-frame fade to S2S3-b1 (registered, warm afternoon > cool morning) > b2 (foot in, 6-frame dissolve) under
           "Mummy, flight chhoot jayegi!" > b3 (the step, 4-frame dissolve) on "flight".
  709-1479 scene 3 on sound/s3/scene3-r4.json's clock (local = reel - 571): 01a | 02f | 02b, 02c | 03a | SLAM: 03c,
           push through to 03c-cu (registered crop: zoom on the wide to the crop box, 4-frame dissolve), cu push, back
           out to the wide as 03c > 03b (features), the tease with lip flap | cab close 04f/04g | wide 04c, the cab off
           left | 05a, 05b (face), push through to 05b-cu, 05c-cu (features, 8 frames), ONE catch open-close, slow
           push | 12-frame dissolve to black, 1.0 s black.
Usage: .venv-parler/bin/python projects/reel14-darwaza/video/r4/build_r4.py <name> [--frames a,b,c]
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
SRC = HERE / "src"
FPS, W, H = 30, 1080, 1920
AUDIO = PRJ / "sound/r4/hook-s2-s3-r4.wav"
F_HOOK, F_S2 = 223, 348
F_S3 = F_HOOK + F_S2                                   # 571: scene 3 mix local 0 (the fade starts)
F_JUMP = F_HOOK + 258                                  # 481: the shoes
S3J = json.load(open(PRJ / "sound/s3/scene3-r4.json"))
FR = S3J["frames_map"]
NF = F_S3 + S3J["frames"]                              # 1480


def mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


HK = mod("hook_r3", PRJ / "video/hook/build_short_r3.py")
S2 = mod("s2_r3", PRJ / "video/s2/build_s2_r3.py")
S3 = mod("s3_r3", PRJ / "video/s3/build_s3_r3.py")

# ---------------- scene 2, retimed ----------------
S2.NF = 258
S2.SHOTS = [
    ("A", 0, (1.14, 1.18, 0.50, 1.00, 0.45, 1.00)),
    ("S2", 60, (1.00, 1.05, 0.56, 0.38, 0.56, 0.36)),
    ("S3", 141, (1.00, 1.06, 0.50, 0.42, 0.50, 0.42)),   # the switch insert: 03b held 1.0 s (bell dead + 0.6 s)
    ("S4", 180, (1.02, 1.07, 0.52, 0.40, 0.50, 0.38)),   # the jump into her arms; 02d held 2.0 s
]
S2.SEQ = {"A": [("S2-00-plate-up", 0, 0), ("S2-00a-up", 15, 0), ("S2-00b-up", 39, 0)],
          "S2": [("S2-02a", 60, 0), ("S2-02b", 123, 0)],
          "S3": [("S2-03a", 141, 0), ("S2-03b", 150, 0)],
          "S4": [("S2-02c", 180, 0), ("S2-02d", 198, 0)]}

# ---------------- plates ----------------
CACHE = {}


def load(name):
    if name not in CACHE:
        for d in (SRC, PRJ / "video/s3/src", PRJ / "video/s2/src"):
            p = d / f"{name}-hd.png"
            if p.exists():
                break
        im = Image.open(p).convert("RGB")
        if im.size != (1440, 2559):
            im = im.resize((1440, 2559), Image.LANCZOS)
        CACHE[name] = np.asarray(im, np.float32)
    return CACHE[name]


S3.load = load                                         # r3's wide(), swapmask(), facemask() use the approved r4 plates
S3.CACHE = CACHE


def lip(stem):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(PRJ / "sound/s3" / S3J["files"]["stems"][stem]),
                          "30"], capture_output=True, check=True, text=True).stdout
    return S3.cap_open(json.loads(out)["states"])


LIP_M, LIP_B = lip("voice-mummy"), lip("voice-beta")
S3.LIP_M, S3.LIP_B = LIP_M, LIP_B
S3.ROLL0, S3.ROLL1 = FR["cab_roll"], FR["ungli"] - 4


def st(states, f):
    return states[f] if 0 <= f < len(states) else 0


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


# ---------------- camera as a box (x, y, w) in plate px; h = w * 16 / 9 ----------------
PW, PH = 1440, 2559


def zbox(z, fx, fy):
    cw = PW / z; ch = cw * H / W
    if ch > PH:
        ch = PH; cw = ch * W / H
    x = min(max(fx * PW - cw / 2, 0), PW - cw)
    y = min(max(fy * PH - ch / 2, 0), PH - ch)
    return np.array([x, y, cw])


def lerp_box(a, b, u):
    """zoom geometrically (log width), centre linearly in the normalised path: a smooth push"""
    wa, wb = a[2], b[2]
    w = wa * (wb / wa) ** u
    ca = a[:2] + wa * np.array([0.5, 0.5 * H / W]); cb = b[:2] + wb * np.array([0.5, 0.5 * H / W])
    k = 0.0 if wa == wb else (wa - w) / (wa - wb)              # the centre follows the zoom
    c = ca + (cb - ca) * (k if wa != wb else u)
    return np.array([c[0] - w / 2, c[1] - w * H / W / 2, w])


def view(arr, box):
    x, y, w = box
    w = min(w, PW); h = w * H / W
    if h > PH:
        h = PH; w = h * W / H
    x = min(max(x, 0), PW - w); y = min(max(y, 0), PH - h)       # safety only: the paths stay inside
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return np.asarray(im.resize((W, H), Image.BICUBIC, box=(x, y, x + w, y + h)), np.float32)


def reg_box(scale, tx, ty, inner=None):
    """a box in a cu plate's px -> the same view in its wide plate's px (cu pt * scale + t = wide pt)"""
    b = inner if inner is not None else np.array([0.0, 0.0, PW])
    return np.array([b[0] * scale + tx, b[1] * scale + ty, b[2] * scale])


def to_cu(box, scale, tx, ty):
    return np.array([(box[0] - tx) / scale, (box[1] - ty) / scale, box[2] / scale])


R3 = (0.4038, 328.7, 827.2)                            # S3-03c-cu in S3-03c (measured: SIFT + partial affine, 98 inliers)
R5 = (0.4181, 377.4, 828.0)                            # S3-05b-cu in S3-05b (97 inliers)


# ---------------- the jump: one camera over S2-04b > b1 > b2 > b3 ----------------
J_N = F_S3 + FR["s01a"] - F_JUMP                       # 228 frames
J_FADE, J_B2, J_B3 = 90, F_S3 + FR["b2"] - F_JUMP, F_S3 + FR["b3"] - F_JUMP


def jump(j):
    u = (j + 6) / (J_N + 12)
    z = 1.00 + 0.10 * (0.7 * u + 0.3 * ease(u))                  # moving from the first frame (a pure ease froze 3 frames)
    box = zbox(z, 0.47, 0.58)
    def mix(a, b, j0, n):
        u = min(1.0, max(0.0, (j - j0 + 1) / (n + 1)))
        return load(a) * (1 - u) + load(b) * u
    if j < J_FADE:
        p = load("S2-04b")
    elif j < J_FADE + 30:
        p = mix("S2-04b", "S2S3-b1", J_FADE, 30)
    elif j < J_B2 - 3:
        p = load("S2S3-b1")
    elif j < J_B3 - 2:
        p = mix("S2S3-b1", "S2S3-b2", J_B2 - 3, 6)
    else:
        p = mix("S2S3-b2", "S2S3-b3", J_B3 - 2, 4)
    return view(p, box)


# ---------------- scene 3 shots (local frames = reel - F_S3) ----------------
def push(f, f0, f1, z0, z1, a, b):
    u = ease((f - f0 + 6) / (f1 - f0 + 12))
    return zbox(z0 + (z1 - z0) * u, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)


def s03(f):
    """slam > 03c wide, push through to 03c-cu, cu push, back out to the wide (03c > 03b), the tease"""
    c0, z0, cu0, p0 = FR["cab_door"], FR["zoom03"], FR["zoom03"] + 18, FR["pull03"]
    back = p0 + 4 + 15                                         # the wide is back at z 1.00
    W0 = zbox(1.00, 0.43, 0.45)
    RB = reg_box(*R3)
    CU1 = reg_box(*R3, inner=zbox(1.04, 0.50, 0.40))           # the cu's own slow push, toward her eyes
    A = zbox(1.015, 0.43, 0.45)
    if f < z0:
        box = lerp_box(W0, A, (f - c0) / (z0 - c0))
    elif f < cu0:
        box = lerp_box(A, RB, ease((f - z0 + 1) / (cu0 - 4 - z0)))   # at the crop box before the dissolve
    elif f < p0:
        box = lerp_box(RB, CU1, ease((f - cu0 + 4) / (p0 - cu0 + 4)))
    elif f < back:
        box = lerp_box(CU1, W0, ease((f - p0 - 3) / (back - p0 - 3)))
    else:
        box = push(f, back, FR["s04"], 1.00, 1.03, (0.36, 0.45), (0.35, 0.44))
    # the cu weight: in over cu0-4..cu0, out over p0..p0+4
    wcu = 0.0
    if cu0 - 4 <= f < p0 + 4:
        wcu = min(1.0, (f - (cu0 - 4) + 1) / 5) if f < p0 else max(0.0, 1 - (f - p0 + 1) / 5)
    # the wide plate: 03c, then features to 03b (lip flap) from p0 + 6 over 8 frames
    fd = min(1.0, max(0.0, (f - (p0 + 6) + 1) / 9))
    tease = load("S3-03b" if st(LIP_M, f) >= 2 else "S3-03b-m-closed")
    wide = load("S3-03c") * (1 - fd) + tease * fd if fd < 1 else tease
    out = view(wide, box) if wcu < 1 else 0
    if wcu > 0:
        cu = view(load("S3-03c-cu"), to_cu(box, *R3))
        out = cu if wcu >= 1 else out * (1 - wcu) + cu * wcu
    return out


def s05(f):
    """05a, 05b (face only, r3's mask), push through to 05b-cu, 05c-cu (features), one catch, slow push to black"""
    g0, sm, z0 = FR["ungli"], FR["smile"], FR["zoom05"]
    cu0, c5, ca, out_ = z0 + 21, FR["s05c"], FR["catch"], FR["out"]
    G0, G1 = zbox(1.00, 0.42, 0.46), zbox(1.03, 0.43, 0.455)
    RB = reg_box(*R5)
    CU1 = reg_box(*R5, inner=zbox(1.07, 0.50, 0.38))
    if f < z0:
        box = lerp_box(G0, G1, ease((f - g0 + 6) / (z0 - g0 + 6)))
    elif f < cu0:
        box = lerp_box(G1, RB, ease((f - z0 + 1) / (cu0 - 4 - z0)))
    else:
        box = lerp_box(RB, CU1, ease((f - cu0 + 6) / (out_ + 12 - cu0 + 6)))      # slow push only, to the black
    # wide plate: 05a > 05b face only (r3), 6 frames centred on smile
    a = min(1.0, max(0.0, (f - (sm - 3) + 1) / 7))
    fm = S3.facemask() * a
    wide = load("S3-05a") * (1 - fm) + load("S3-05b") * fm
    wcu = min(1.0, max(0.0, (f - (cu0 - 4) + 1) / 5))
    # cu plate: 05b-cu > 05c-cu (8-frame features dissolve on c5), catch: 3 in, 2 held, 3 out
    u = min(1.0, max(0.0, (f - (c5 - 4) + 1) / 9))
    cu = load("S3-05b-cu") * (1 - u) + load("S3-05c-cu") * u if u < 1 else load("S3-05c-cu")
    k = f - (ca - 3)
    cw = (k + 1) / 4 if 0 <= k < 3 else 1.0 if 3 <= k < 5 else max(0.0, 1 - (k - 4) / 4) if 5 <= k < 8 else 0.0
    if cw > 0:
        cu = cu * (1 - cw) + load("S3-05c-catch-cu") * cw
    out = view(wide, box) if wcu < 1 else 0
    if wcu > 0:
        c = view(cu, to_cu(box, *R5))
        out = c if wcu >= 1 else out * (1 - wcu) + c * wcu
    if f >= out_:
        out = out * max(0.0, 1 - (f - out_ + 1) / 13)            # 12-frame dissolve to black
    return out


def s3frame(f):
    if f < FR["s02f"]:
        return view(load("S3-01a"), push(f, FR["s01a"], FR["s02f"], 1.00, 1.04, (0.50, 0.45), (0.54, 0.44)))
    if f < FR["s02b"]:
        return view(load("S3-02f"), push(f, FR["s02f"], FR["s02b"], 1.00, 1.04, (0.50, 0.42), (0.50, 0.40)))
    if f < FR["s03a"]:
        p = "S3-02c" if f >= FR["touch"] else "S3-02b"
        return view(load(p), push(f, FR["s02b"], FR["s03a"], 1.00, 1.03, (0.55, 0.50), (0.58, 0.52)))
    if f < FR["cab_door"]:
        return view(load("S3-03a"), push(f, FR["s03a"], FR["cab_door"], 1.00, 1.06, (0.55, 0.40), (0.58, 0.38)))
    if f < FR["s04"]:
        return s03(f)
    if f < FR["wide"]:
        if st(LIP_B, f) >= 2:
            p = load("S3-04f")
        else:
            m = S3.swapmask("S3-04f", "S3-04g")
            p = load("S3-04f") * (1 - m) + load("S3-04g") * m
        return view(p, push(f, FR["s04"], FR["wide"], 1.00, 1.03, (0.55, 0.45), (0.57, 0.44)))
    if f < FR["ungli"]:
        return view(S3.wide(f), push(f, FR["wide"], FR["ungli"], 1.00, 1.03, (0.50, 0.50), (0.46, 0.50)))
    if f < FR["black"]:
        return s05(f)
    return np.zeros((H, W, 3), np.float32)


# ---------------- the hook with the still hold ----------------
def hook(f):
    if f < 155:
        g = f
    elif f < 186:
        g = 155 + (f - 155) * 10 / 31
    else:
        g = f - 21
    a = np.asarray(HK.frame(g), np.float32)
    if f >= 150:                                                  # the still hold: the hook's push flattens there, so
        e = 1 + 0.015 * ease((f - 150) / 72)                      # a slow extra creep toward the door, pinned top-left
        im = Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))   # (as the hook's crop; fingertips keep their margin)
        a = np.asarray(im.resize((W, H), Image.BICUBIC, box=(0, 0, W / e, H / e)), np.float32)
    return a


def frame(f):
    if f < F_HOOK:
        return hook(f)
    if f < F_JUMP:
        g = f - F_HOOK
        return S2.opening(S2.frame(g), g)
    if f < F_S3 + FR["s01a"]:
        return jump(f - F_JUMP)
    return s3frame(f - F_S3)


def out(f):
    return Image.fromarray(np.clip(frame(f) + 0.5, 0, 255).astype(np.uint8))


def main():
    args = sys.argv[1:]
    name = args[0] if args else "r4-test"
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
        for f in fr:
            out(f).save(HERE / "work" / f"{name}-f{f:04d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  audio {AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(out(f).tobytes())
        if f % 100 == 0:
            print(" ", f, flush=True)
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
