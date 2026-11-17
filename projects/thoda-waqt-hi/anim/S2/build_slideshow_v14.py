"""Thoda Waqt S2 v14 = v13 + the remaining QA fixes for Scene 2 (worker qa23, 2026-11-17; anim/JOIN/QA-S1-S5.md,
QA-FIX-BRIEF-ALL.md). v13 (B4 hard cut 14b > 16a) is kept as it is. All times below on the v12/v13 clock unless said.

  N2  shot 1: the zoom-out starts ON the match cut (no 0.5 s turn round in which the camera stood nearly still). The
      first frame is the same registered box as before (M_BOX, zoom 1.407), so Scene 1's last frame still matches.
  S9  shot 3 (eyes close-up): starts wider (cam width 41 of S2-12b, was 33.3; QA said 38.5, measured too tight) with the eyes centred at x ~500 px, so
      the brown eye clears the right button column and the gold eye the left edge; it still ends on v13's framing.
  S10 shot 5 > 6 (12b > 14a, soft 16.70, 8 fr): a HARD CUT on the bed creak (first 14a frame at 16.86: f405 at 24 fps,
      f506 at 30 fps). The lids-shut blink across the change stays as it was.
  S11 shot 7 16a > 16b (21.79): ONE drawn in-between (S2-16ab-lean-1, the drawing made in step 2) on the two frames
      before the cut (v11 f585-586 = v12 f521-522), so her hands do not jump in one frame.
  N3  his face in shots 6-7 (S2-14a, its hand in-between, 14b, 16a): inner brows up, wet lower lids. Features only:
      the eyes-and-brows region of a Codex edit pasted on the locked head (anim/S2/plates/qa23/, make_n3.py).
  N4  the whole scene re-encoded with x264 scenecut=0 (no scene-cut I-frame hitch at 59.75 film / 16c).
  A3  audio: audio/S2/S2-FINAL-v14.wav (mix_s2_v14.py): Mummy's "nahi?" -2 dB, everything else v12's mix.

  .venv-parler/bin/python build_slideshow_v14.py [--fps 24|30] [--still T] [--strip T0 T1 DIR] [--no-n3]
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
sys.path.insert(0, str(HERE))
import build_slideshow_v13 as V13            # noqa: E402  (parses --fps; patches b.frame for B4)

V12 = V13.V12
b = V12.b
RFPS = V12.RFPS
AUDIO = PROJ / "audio/S2/S2-FINAL-v14.wav"
OUT = HERE / ("S2-slideshow-v14.mp4" if RFPS == 24 else f"S2-slideshow-v14-{RFPS}fps.mp4")

# ---- N2: shot 1 zooms out from the cut ------------------------------------------------------------------------
_T, _E, _L = b._T, b._E, b._L
M_OUT2 = -(_L + b.M_VEND * b.M_TE / 2) / (_E + b.M_TE / 2)


def match_logzoom(t):
    if t <= _E:
        return -M_OUT2 * t
    return -M_OUT2 * _E + b._ramp(-M_OUT2, -b.M_VEND, b.M_TE, t - _E)


LZ_MIN = min(match_logzoom(k / 100) for k in range(int(_T * 100) + 1))
assert abs(match_logzoom(_T) - _L) < 1e-6, (match_logzoom(_T), _L)


def match_box(t):
    lz = match_logzoom(t)
    w = b.M_BOX[2] / math.exp(lz)
    f = max(0.0, min(1.0, lz / LZ_MIN))
    w_end = 100 / b.M_ZEND
    x = b.M_BOX[0] + ((100 - w_end) / 2 - b.M_BOX[0]) * f
    y = b.M_BOX[1] * (1 - f) + (100 - w_end) * 0.35 * f
    return [min(max(x, 0.0), 100 - w), min(max(y, 0.0), 100 - w), w, w]


assert max(abs(p - q) for p, q in zip(match_box(0.0), b.match_box(0.0))) < 1e-9      # same first frame
assert max(abs(p - q) for p, q in zip(match_box(_T), b.match_box(_T))) < 1e-6        # same last frame
b.match_box = match_box

# ---- S9: shot 3 starts wider, eyes at x ~500 px -----------------------------------------------------------------
S3 = b.SHOTS[2]
S3_W0 = 41.0   # QA said 38.5; measured: the eye pair is ~900 px wide there, 41 fits it inside 60..940 px
S3["cam"] = (b.aim(b.EYES12, 100.0 / S3_W0, (42.6, 50.0)), b.aim(b.EYES12, 2.30, (46.0, 45.0)))   # EYES12 sits ~40 px right of the true eye midpoint

# ---- S11: one in-between before the lean cut --------------------------------------------------------------------
S7 = b.SHOTS[6]
assert S7["plates"][:2] == ["S2-16a", "S2-16b"], S7["plates"]
S7["plates"] = ["S2-16a", "S2-16ab-lean-1"] + S7["plates"][1:]
S7["fades"] = b.hard(0, [585, 587, 595, 597, 599])

# ---- N3: his features on the locked heads -----------------------------------------------------------------------
N3 = {n: HERE / "plates" / "qa23" / f"{n}.png" for n in ("S2-14a", "S2-14ab-hand-1", "S2-14b", "S2-16a")}
if "--no-n3" not in sys.argv and all(p.exists() for p in N3.values()):
    _fp = b.frame_path

    def frame_path(name):
        return N3.get(name) or _fp(name)
    b.frame_path = frame_path
    b._cache.clear()
    N3_ON = True
else:
    N3_ON = False

# ---- S10: hard cut on the bed creak -----------------------------------------------------------------------------
JC10 = 16.70
JX10 = b.XDS[round(JC10, 3)]
CUT10 = 16.86
S5, S6 = b.SHOTS[4], b.SHOTS[5]
assert abs(S5["end"] - JC10) < 1e-6 and abs(S6["start"] - JC10) < 1e-6
_frame11 = b.frame


def frame11(t):
    if JC10 - JX10 / 2 <= t < JC10 + JX10 / 2:
        s = S5 if t < CUT10 else S6
        return np.clip(b.render_shot(s, t) + 0.5, 0, 255).astype(np.uint8)
    return _frame11(t)


b.frame = frame11
frame = V12.frame
SCENE_END = V12.SCENE_END


def main():
    print("N3 plates on:", N3_ON, " N2 zoom-out speed %.4f/s (log)" % M_OUT2)
    if "--still" in sys.argv:
        t = float(V12.arg("--still", 0))
        Image.fromarray(frame(t)).save(HERE / "work" / f"v14_still_{t:.3f}.png")
        return
    if "--strip" in sys.argv:
        i = sys.argv.index("--strip")
        t0, t1, d = float(sys.argv[i + 1]), float(sys.argv[i + 2]), Path(sys.argv[i + 3])
        d.mkdir(parents=True, exist_ok=True)
        for n in range(round(t0 * RFPS), round(t1 * RFPS)):
            Image.fromarray(frame(n / RFPS)).save(d / f"f{n:04d}.png")
        return
    assert AUDIO.exists(), AUDIO
    nframes = round(SCENE_END * RFPS)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{b.W}x{b.H}", "-r", str(RFPS),
         "-i", "-", "-i", str(AUDIO), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow",
         "-crf", "14", "-x264-params", "scenecut=0", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", str(OUT)], stdin=subprocess.PIPE)
    for n in range(nframes):
        enc.stdin.write(frame(n / RFPS).tobytes())
    enc.stdin.close()
    enc.wait()
    print("frames", nframes, "->", OUT)


if __name__ == "__main__":
    main()
