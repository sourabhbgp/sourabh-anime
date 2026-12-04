#!/usr/bin/env python3
"""Reel 14 Darwaza, SHORT hook r1 (ROUGH-HOOK-SHORT-BRIEF.md + Sourabh's update, 2026-12-04): 3.80 s, 114 frames.
A re-cut of the approved drawings (no new art) on sound/hook/hook-short-r1.wav (mix_hook_short.py). build.py (v8) is
left untouched; this copies what it needs from it.

Timeline (frames): H1b 0 (already rising, ding on frame 0), H1c 5-16 (lip sync on "aa rahi hoon!" from 0.20) |
H3a 17, H3b 24 (slap), H3c 31 (catch) | THE FALL F1 38, F12 42, F2 45 (9 frames, camera follows down-left,
accelerating; the last fall frame smeared down with the head drop) | H5 47 = HARD CUT ON THE THUD: a 6-frame
decaying jolt (20 px dy + 3 % z kick), then a slow eased pull-out z 1.18 > 1.00 that never stops | frame 113 black
(the bell and everything cut dead).

Usage: .venv-parler/bin/python projects/reel14-darwaza/video/hook/build_short.py <name> [--frames a,b,c]
   writes video/hook/<name>.mp4 (never overwrites), or with --frames only PNG stills into work/<name>-fNNN.png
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

J = json.load(open(SND / "hook-short-r1.json"))
AUDIO = SND / J["files"]["mix"]
NF = J["frames"]                                     # 114
FM = J["frames_map"]
F_THUD = round(J["sounds"]["thud"] * FPS)            # 47
F_BLACK = FM["black"]                                # 113
assert F_THUD == FM["H5"] == 47 and NF == 114 and F_BLACK == 113, (F_THUD, FM, NF)

# id, first frame, camera (z0, z1, fx0, fy0, fx1, fy1)
SHOTS = [
    ("H1", 0, (1.00, 1.05, 0.70, 0.30, 0.70, 0.30)),          # push, anchored right (Beta's photo out of the buttons)
    ("H3", FM["H3a"], (1.00, 1.03, 0.50, 0.60, 0.50, 0.60)),  # feet, low and steady
    ("H4", FM["F1"], (1.00, 1.07, 0.50, 0.48, 0.30, 0.64)),   # the fall: follow down-left, accelerating, never stops
    ("H5", F_THUD, (1.18, 1.00, 0.33, 0.58, 0.50, 0.55)),     # Sourabh: tight on the forehead, slow pull-out to 1.00
]
H1_SEQ = [("S1-H1b", 0), ("S1-H1c", FM["H1c"])]
H3_SEQ = [("S1-H3a", FM["H3a"]), ("S1-H3b", FM["H3b"]), ("S1-H3c-cm", FM["H3c"])]
H4_SEQ = [("S1-H4F1", FM["F1"]), ("S1-H4F12", FM["F12"]), ("S1-H4F2", FM["F2"])]   # no F23, F3 hold or F4
JOLT_N, JOLT_DY, JOLT_Z, JOLT_K = 6, 20.0, 0.03, 0.55

BOARD_NAMES = ["S1-H1b", "S1-H1c", "S1-H3a", "S1-H3b", "S1-H3c", "S1-H4F1", "S1-H4F12", "S1-H4F2"]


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


def frame(f):
    if f >= F_BLACK:
        return Image.new("RGB", (W, H))
    return render(f)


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
