#!/usr/bin/env python3
"""Reel 14 Darwaza, SHORT hook r3 (FIX-S2-MATCHCUT-BRIEF.md, 2026-12-04): a copy of build_short_r2.py (left untouched).
r3: the H9f frames are the -w drawings (S1-H9fa/fb/fc-w: outpainted 80 px to the left, no mirror pad), same timing,
same camera (crop pinned top-left, push toward the door), same bloom from the light under the door; same audio as r2.
r2 docstring follows:
Reel 14 Darwaza, SHORT hook r2 (FIX-HOOK-S2-R2-BRIEF.md, 2026-12-04): 6.73 s, 202 frames. A copy of build_short.py
(r1, left untouched): r1 unchanged to the H5 hold (its pull-out on r1's curve), HARD CUT at 95 (1.6 s after the thud)
to the floor face H9f: fa 95, hand-region crossfade to fb 122-127, to fc 149-154, held. Camera: the plate is padded
55 hd px on the left (mirror) so her fingertips stay >= 40 px inside; the crop is pinned to the left edge and pushes
toward the door (top left): z 1.00 > 1.05 by 165, then 1.12 by 201, softening and warming from 165; a warm-white
bloom grows from the line of light under the door 176-201 to near white (scene 2 r2 opens from it). No black frame.
Audio sound/hook/hook-short-r2.wav (mix_hook_short_r2.py).
r1 docstring follows:
Reel 14 Darwaza, SHORT hook r1 (ROUGH-HOOK-SHORT-BRIEF.md + Sourabh's update, 2026-12-04): 3.80 s, 114 frames.
A re-cut of the approved drawings (no new art) on sound/hook/hook-short-r1.wav (mix_hook_short.py). build.py (v8) is
left untouched; this copies what it needs from it.

Timeline (frames): H1b 0 (already rising, ding on frame 0), H1c 5-16 (lip sync on "aa rahi hoon!" from 0.20) |
H3a 17, H3b 24 (slap), H3c 31 (catch) | THE FALL F1 38, F12 42, F2 45 (9 frames, camera follows down-left,
accelerating; the last fall frame smeared down with the head drop) | H5 47 = HARD CUT ON THE THUD: a 6-frame
decaying jolt (20 px dy + 3 % z kick), then a slow eased pull-out z 1.18 > 1.00 that never stops | frame 113 black
(the bell and everything cut dead).

Usage: .venv-parler/bin/python projects/reel14-darwaza/video/hook/build_short.py <name> [--frames a,b,c]
   writes video/hook/<name>.mp4 (r2: hook-short-r2) (never overwrites), or with --frames only PNG stills into work/<name>-fNNN.png
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PRJ = HERE.parents[1]
ROOT = PRJ.parents[1]
SND = PRJ / "sound/hook"
BOARD = PRJ / "board/frames"
SRC = HERE / "src7"
HD_OLD = HERE / "hd"
FPS, W, H = 30, 1080, 1920

J = json.load(open(SND / "hook-short-r2.json"))
AUDIO = SND / J["files"]["mix"]
NF = J["frames"]                                     # 202
FM = J["frames_map"]
F_THUD = round(J["sounds"]["thud"] * FPS)            # 47
F_BLACK = NF                                         # r2: no black frame
F_H9F, F_FB, F_FC, F_SOFT, F_BLOOM = FM["H9fa"], FM["H9fb"], FM["H9fc"], 165, 176
F_H5_END_R1 = 113                                    # r1's pull-out curve (it continues; we cut at 95)
XF = 6                                               # hand-region crossfades
PAD_ORIG = 80                                        # r3: the -w strip, px at the board's scale (frames 1021 wide)
WW = 1021
assert F_THUD == FM["H5"] == 47 and NF == 202 and F_H9F == 95, (F_THUD, FM, NF)

# id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1)
SHOTS = [
    ("H1", 0, (1.00, 1.05, 0.70, 0.30, 0.70, 0.30)),          # push, anchored right (Beta's photo out of the buttons)
    ("H3", FM["H3a"], (1.00, 1.03, 0.50, 0.60, 0.50, 0.60)),  # feet, low and steady
    ("H4", FM["F1"], (1.00, 1.07, 0.50, 0.48, 0.30, 0.64)),   # the fall: follow down-left, accelerating, never stops
    ("H5", F_THUD, (1.18, 1.00, 0.33, 0.58, 0.50, 0.55)),     # Sourabh: tight on the forehead, slow pull-out to 1.00
    ("H9F", F_H9F, (1.00, 1.10, 0.0, 0.0, 0.0, 0.0)),         # r2: pinned top-left (door), see cam()
]
H1_SEQ = [("S1-H1b", 0), ("S1-H1c", FM["H1c"])]
H3_SEQ = [("S1-H3a", FM["H3a"]), ("S1-H3b", FM["H3b"]), ("S1-H3c-cm", FM["H3c"])]
H4_SEQ = [("S1-H4F1", FM["F1"]), ("S1-H4F12", FM["F12"]), ("S1-H4F2", FM["F2"])]   # no F23, F3 hold or F4
JOLT_N, JOLT_DY, JOLT_Z, JOLT_K = 6, 20.0, 0.03, 0.55

BOARD_NAMES = ["S1-H1b", "S1-H1c", "S1-H3a", "S1-H3b", "S1-H3c", "S1-H4F1", "S1-H4F12", "S1-H4F2",
               "S1-H9fa-w", "S1-H9fb-w", "S1-H9fc-w"]


def sync_sources():
    """Copy any needed board frame newer than its src7 copy, upscale to <name>-hd.png; H3c's colour match as v8."""
    for n in BOARD_NAMES:
        b, s = BOARD / f"{n}.png", SRC / f"{n}.png"
        if not s.exists() or b.stat().st_mtime > s.stat().st_mtime:
            shutil.copy2(b, s)
            print("  refreshed", n)
        hd = SRC / f"{n}-hd.png"
        if not hd.exists() or s.stat().st_mtime > hd.stat().st_mtime:
            subprocess.run(["zsh", str(ROOT / "scripts/upscale_art.sh"), str(s)], check=True)
    cm = SRC / "S1-H3c-cm-hd.png"
    if not cm.exists() or (SRC / "S1-H3c-hd.png").stat().st_mtime > cm.stat().st_mtime:
        subprocess.run([sys.executable, str(HERE / "saree_match.py")], check=True)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


CACHE = {}


def load(name):
    if name not in CACHE:
        p = SRC / f"{name}-hd.png"
        if not p.exists():
            p = HD_OLD / f"{name}-hd.png"
        CACHE[name] = Image.open(p).convert("RGB")
    return CACHE[name]


H9 = {}


def h9():
    """r3: fa, fb, fc = the -w drawings (real outpainted left strip), plus the feathered hand-region masks."""
    if not H9:
        for k in ("fa", "fb", "fc"):
            H9[k] = np.asarray(load(f"S1-H9{k}-w"), np.float32)
        from scipy.ndimage import binary_dilation, gaussian_filter
        for k0, k1 in (("fa", "fb"), ("fb", "fc")):
            d = np.abs(H9[k0] - H9[k1]).max(2) > 12
            d = binary_dilation(d, iterations=12)
            H9[k0 + k1] = gaussian_filter(d.astype(np.float32), 6)[..., None]
    return H9


def h9_plate(f):
    p = h9()
    def xf(a, b, f0):
        u = (f - (f0 - XF // 2) + 1) / (XF + 1)
        if u <= 0: return p[a]
        if u >= 1: return p[b]
        m = p[a + b] * u
        return p[a] * (1 - m) + p[b] * m
    return xf("fa", "fb", F_FB) if f < F_FC - XF // 2 else xf("fb", "fc", F_FC)


def lip(stem):
    out = subprocess.run([sys.executable, str(ROOT / "scripts/lipflap.py"), str(SND / J["files"]["stems"][stem]), "30"],
                         capture_output=True, check=True, text=True).stdout
    return json.loads(out)["states"]


LIP_M = lip("voice-mummy")


def st(states, f):
    return states[f] if f < len(states) else 0


def seq(table, f):
    return [n for n, at in table if at <= f][-1]


def plate_for(sid, f):
    if sid == "H1":
        n = seq(H1_SEQ, f)
        if n == "S1-H1c":
            return load({0: "S1-H1c-m-closed", 1: "S1-H1c-m-parted"}.get(st(LIP_M, f), "S1-H1c"))
        return load(n)
    if sid == "H3":
        return load(seq(H3_SEQ, f))
    if sid == "H4":
        return load(seq(H4_SEQ, f))
    if sid == "H5":
        return load("S1-H5")
    if sid == "H9F":
        return Image.fromarray(np.clip(h9_plate(f) + 0.5, 0, 255).astype(np.uint8))
    raise KeyError(sid)


def view(im, z, fx, fy, dx=0.0, dy=0.0):
    iw, ih = im.size
    cw = iw / z
    ch = cw * H / W
    if ch > ih:
        ch = ih
        cw = ch * W / H
    x = min(max(fx * iw - cw / 2 + dx * cw / W, 0), iw - cw)
    y = min(max(fy * ih - ch / 2 + dy * ch / H, 0), ih - ch)
    return im.resize((W, H), Image.BICUBIC, box=(x, y, x + cw, y + ch))


def shot_index(f):
    return max(i for i, s in enumerate(SHOTS) if s[1] <= f)


def cam(i, f):
    sid, f0, (z0, z1, fx0, fy0, fx1, fy1) = SHOTS[i]
    f1 = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else F_BLACK
    if sid == "H5":
        f1 = F_H5_END_R1                                              # r2: r1's pull-out curve, cut at 95
    if sid == "H9F":                                                  # r2: crop pinned top-left (the door)
        if f < F_SOFT:
            z = 1.00 + 0.05 * ease((f - f0 + 8) / (F_SOFT - f0 + 8))
        else:
            u = (f - F_SOFT) / (NF - 1 - F_SOFT)
            z = 1.05 + 0.07 * u * u
        ph, pw = h9()["fa"].shape[:2]                                 # the padded plate is wider than 9:16: z 1.00 =
        return z * pw / (ph * W / H), 0.0, 0.0, 0.0                    # the full height, so the push starts at once
    if sid == "H4":
        u = ((f - f0 + 1) / (f1 - f0)) ** 2                          # accelerating with the fall, never stops
    elif sid == "H5":
        u = ease((f - f0 + 3) / (f1 - f0 + 20))                       # slow pull-out, still moving on the last frame
        u = u / ease((f1 - 1 - f0 + 3) / (f1 - f0 + 20))              # ... and it reaches z 1.00 on the last picture
    else:
        u = ease((f - f0 + 6) / (f1 - f0 + 12))
    z, fx, fy = z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u
    dy = 0.0
    if sid == "H5":                                                   # the impact: a clearly visible decaying jolt
        k = f - f0
        if k < JOLT_N:
            a = JOLT_K ** k
            dy = JOLT_DY * a * (1 if k % 2 == 0 else -1)
            z += JOLT_Z * a
    return z, fx, fy, dy


def render(f):
    i = shot_index(f)
    sid = SHOTS[i][0]
    z, fx, fy, dy = cam(i, f)
    pl = plate_for(sid, f)
    im = view(pl, z, fx, fy, 0.0, dy)
    if sid == "H4" and f == F_THUD - 1:
        # the last fall frame: the head drop accelerates into the floor. Smear it along the camera's own move into the
        # next instant (5 sub-frames, the camera's accelerating path continued down-left), sharp start, blurred travel.
        acc = np.zeros((H, W, 3), np.float32)
        wsum = 0.0
        for j, s in enumerate(np.linspace(0.0, 0.9, 6)):
            u = ((f - SHOTS[i][1] + 1 + s) / (F_THUD - SHOTS[i][1])) ** 2
            z0, z1, fx0, fy0, fx1, fy1 = SHOTS[i][2]
            w = 1.0 if j == 0 else 0.55
            acc += w * np.asarray(view(pl, z0 + (z1 - z0) * u, fx0 + (fx1 - fx0) * u, fy0 + (fy1 - fy0) * u,
                                       0.0, -60.0 * s), np.float32)
            wsum += w
        im = Image.fromarray((acc / wsum).clip(0, 255).astype(np.uint8))
    return im


def transition(im, f):
    """r2: soften and warm from F_SOFT; a warm-white bloom from the light under the door from F_BLOOM to near white."""
    if f < F_SOFT:
        return im
    from scipy.ndimage import gaussian_filter
    a = np.asarray(im, np.float32)
    u = (f - F_SOFT) / (NF - 1 - F_SOFT)
    s = 4.0 * ease(u)
    if s > 0.2:
        a = gaussian_filter(a, (s, s, 0))
    a = a * np.array([1 + 0.07 * u, 1 + 0.02 * u, 1 - 0.10 * u], np.float32) + 10 * u
    if f >= F_BLOOM:
        z, fx, fy, dy = cam(shot_index(f), f)
        ph, pw = h9()["fa"].shape[:2]
        cw = pw / z; ch = cw * H / W
        sc = W / cw
        k = pw / WW                                                    # hd px per board px (-w frames)
        cx, cy = (80 + PAD_ORIG) * k * sc, 815 * k * sc                # the line of light under the door, in output px
        v = (f - F_BLOOM) / (NF - 1 - F_BLOOM)
        r = 120 + 2600 * v ** 1.6
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        m = np.exp(-(((xx - cx) ** 2 + ((yy - cy) * 0.8) ** 2) / (r * r)))
        amt = np.maximum(0.95 * ease(v) * m, 0.88 * ease((v - 0.55) / 0.45))[..., None]
        a = a * (1 - amt) + np.array([255, 247, 232], np.float32) * amt
    return Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8))


def frame(f):
    if f >= F_BLACK:
        return Image.new("RGB", (W, H))
    return transition(render(f), f)


def main():
    args = sys.argv[1:]
    name = args[0] if args else "hook-short-test"
    sync_sources()
    if "--frames" in args:
        fr = [int(x) for x in args[args.index("--frames") + 1].split(",")]
        (HERE / "work").mkdir(exist_ok=True)
        for f in fr:
            frame(f).save(HERE / "work" / f"{name}-f{f:03d}.png")
        return
    dst = HERE / f"{name}.mp4"
    if dst.exists():
        raise SystemExit(f"{dst} exists: new name per render")
    print(f"frames {NF}  thud {F_THUD}  black {F_BLACK}  audio {AUDIO.name}")
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", f"{NF / FPS:.3f}", str(dst)],
        stdin=subprocess.PIPE)
    for f in range(NF):
        ff.stdin.write(frame(f).tobytes())
    ff.stdin.close()
    ff.wait()
    print(dst)


if __name__ == "__main__":
    main()
