"""Thoda Waqt S2 v12 (worker "trim2", 2026-11-17) = v11 with 2.667 s of dead time cut between her sitting down and his
lean (Sourabh, on the S1-S4 join at 0:55: "too long a pause... can we reduce a few seconds here?"). Plan and reasons:
TRIM-PROPOSAL.md (orchestrator GO).

Four cuts on held drawings and room tone only (v11 clock, audio/S2/mix_s2_v12.py CUTS):
  C1 17.833 + 7/6 s (S2-14a still, the silence)   C2 20.833 + 3/6 s (S2-16a, before his breath)
  C3 22.300 + 2/6 s (S2-16a, breath to swallow)   C4 23.400 + 4/6 s (S2-16a, swallow to lean)
Every cut is a multiple of 1/6 s, so a v12 frame at 24 or 30 fps maps to a whole v11 frame: the PICTURE CONTENT of
every frame (plate, swap, blink, lip flap, sobs drawing, window layer) is v11's frame() at the mapped time, unchanged.
Only the CAMERA of shots 6 and 7 (the two shots the cuts fall in) is evaluated on the v12 clock at v11's own speed:
no jump and no speed change at any cut. Shot 6 therefore ends a little wider (zoom ~1.115, v11 1.14) and shot 7 ends at
~1.285 (v11 1.30). Shots 1 to 5 are v11's frames exactly.
Audio: audio/S2/S2-FINAL-v12.wav (the same stems cut at the same points, 60 ms equal-power splices in the room bed).

Run:  .venv-parler/bin/python projects/thoda-waqt-hi/anim/S2/build_slideshow_v12.py [--fps 24|30] [--json-only]
      [--still T] [--strip T0 T1 DIR]
Out:  S2-slideshow-v12.mp4 (24 fps) / S2-slideshow-v12-30fps.mp4, timing-shots-v12.json
`live(t)` renders past the end (the S2 > S3 dissolve in anim/JOIN): shot 7's push continued, the last sobs drawing held.
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]


def arg(name, default):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


RFPS = int(arg("--fps", 24))
_argv = sys.argv
sys.argv = [_argv[0], "--fps", str(RFPS)]
sys.path.insert(0, str(HERE))
import build_slideshow_v11 as b                                # noqa: E402  (v11 untouched; its main() is not run)
sys.argv = _argv

AUDIO = PROJ / "audio/S2/S2-FINAL-v12.wav"
OUT = HERE / ("S2-slideshow-v12.mp4" if RFPS == 24 else f"S2-slideshow-v12-{RFPS}fps.mp4")
CUTS = [(17.8333333, 7 / 6), (20.8333333, 3 / 6), (22.3, 2 / 6), (23.4, 4 / 6)]   # = mix_s2_v12.py
CUT_TOTAL = sum(d for _, d in CUTS)
END11 = b.SCENE_END
SCENE_END = END11 - CUT_TOTAL                                  # 28.096


def src_of(t):
    """v12 time -> v11 time."""
    off = 0.0
    for a, d in CUTS:
        if t + off >= a - 1e-9:
            off += d
    return t + off


def out_of(ts):
    off = 0.0
    for a, d in CUTS:
        if ts >= a + d - 1e-9:
            off += d
        elif ts >= a:
            return None
    return ts - off


# ---- camera on the v12 clock for the shots the cuts fall in: cam time = v12 time + the offset at the shot's start
CAM_OFF = {}
for s in b.SHOTS:
    a, _ = b.vis(s["start"], s["end"], s["n"] == 1, s["n"] == len(b.SHOTS))
    if s["n"] in (6, 7):
        CAM_OFF[s["n"]] = a - out_of(a)               # 0.0 for shot 6, 7/6 for shot 7
assert abs(CAM_OFF[6]) < 1e-9 and abs(CAM_OFF[7] - 7 / 6) < 1e-6, CAM_OFF
_box_at = b.box_at
_T_OUT = [0.0]


def box_at(s, t):
    if s["n"] in CAM_OFF:
        a, e = b.vis(s["start"], s["end"], False, s["n"] == len(b.SHOTS))
        u = (_T_OUT[0] + CAM_OFF[s["n"]] - a) / (e - a)
        f, g = s["cam"]                               # profile "lin" (both shots): log-zoom width, linear position
        w = f[2] * (g[2] / f[2]) ** u
        return [f[0] + (g[0] - f[0]) * u, f[1] + (g[1] - f[1]) * u, w, w]
    return _box_at(s, t)


b.box_at = box_at


def frame(t):
    t = min(t, SCENE_END - 1e-6)
    _T_OUT[0] = t
    return b.frame(src_of(t))


def live(t):
    """Past the end (t >= SCENE_END): shot 7 alone, its push continued, the last sobs drawing held."""
    by = b.SOBS_BY_FRAME()
    if "ext" not in b._sobs:
        last = by[max(by)]
        for k in range(max(by) + 1, max(by) + 60):
            by[k] = last
        b._sobs["ext"] = True
    _T_OUT[0] = t
    return np.clip(b.render_shot(b.SHOTS[-1], src_of(t)) + 0.5, 0, 255).astype(np.uint8)


def zoom_at(n, t):
    _T_OUT[0] = t
    s = b.SHOTS[n - 1]
    return 100.0 / box_at(s, src_of(t))[2]


def write_json():
    v11 = json.load(open(HERE / "timing-shots-v11.json"))

    def o(x):
        y = out_of(x)
        return None if y is None else round(y, 3)
    joins = [dict(j, centre=o(j["centre"]), start=o(j["start"]), end=o(j["end"])) for j in v11["joins"]]
    shots = []
    for r in v11["shots"]:
        r = dict(r, start=o(r["start"]), end=o(r["end"]) if r["end"] < END11 else round(SCENE_END, 3))
        vis = [o(r["visible"][0]), o(r["visible"][1]) if r["visible"][1] < END11 else round(SCENE_END, 3)]
        r["visible"], r["frames"] = vis, [round(vis[0] * 24), round(vis[1] * 24)]
        r["swaps"] = [dict(w, start=o(w["start"]), end=o(w["end"])) for w in r["swaps"]]
        if r["shot"] in CAM_OFF:
            r["zoom_v12"] = [round(zoom_at(r["shot"], vis[0] + 1e-3), 3), round(zoom_at(r["shot"], vis[1] - 1e-3), 3)]
            r["note"] += " v12: the camera keeps v11's speed on the v12 clock (cuts inside this shot)."
        shots.append(r)
    json.dump(dict(scene="Thoda Waqt S2", step="v12 (v11 trimmed)", fps=24, scene_end=round(SCENE_END, 3),
                   audio=str(AUDIO.relative_to(PROJ)),
                   cuts=[dict(v11_start=round(a, 4), length=round(d, 4),
                              v12_at=round(a - sum(dd for aa, dd in CUTS if aa < a), 4)) for a, d in CUTS],
                   joins=joins, shots=shots, plates_dropped=v11["plates_dropped"],
                   note="v12 clock. Picture content = v11 frame() at the mapped time; build_slideshow_v12.py."),
              open(HERE / "timing-shots-v12.json", "w"), indent=1)


def main():
    write_json()
    if "--json-only" in sys.argv:
        return
    if "--still" in sys.argv:
        t = float(arg("--still", 0))
        Image.fromarray(frame(t)).save(HERE / "work" / f"v12_still_{t:.2f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:04d}.png")
        return
    nframes = round(SCENE_END * RFPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{b.W}x{b.H}", "-r", str(RFPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
         str(OUT)], stdin=subprocess.PIPE)
    for n in range(nframes):
        enc.stdin.write(frame(n / RFPS).tobytes())
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
