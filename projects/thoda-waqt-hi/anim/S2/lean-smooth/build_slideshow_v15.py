"""Thoda Waqt S2 v15 = v14 with the lean (his head onto Mother's shoulder) redrawn smoother (worker s2lean, 2026-11-18;
ART-BRIEF-S2-LEAN.md, lean-smooth/RESULT.md). A frame-for-frame drop-in: same clock, same camera, same audio.

Only shot 7's pictures on v11 frames 585-598 (v12/v14 clock f521-534 at 24 fps, 21.71 to 22.29 s) change:
  v14: 16a > 16ab-lean-1 (585, 2 fr) > 16b (587, 8 fr) > 16bc-lean-1 (595) > 16bc-lean-2 (597) > 16c (599)
  v15: 16a > LS-D1 .. LS-D7 (585, 587, ... 597; each 2 frames, on twos) > 16c (599)
LS-D1..D7 (lean-smooth/frames/, chart.json) are ONE locked plate (what v14 shows on frame 599: S2-16c + the first sobs
drawing) with only his head/neck and her left forearm + hand redrawn per drawing (Codex in-place edits, tight mattes).
S2-16a before and S2-16c + the sobs drawings after are v14's, untouched (his crying shoulders are not touched).

  .venv-parler/bin/python lean-smooth/build_slideshow_v15.py [--fps 24|30] [--still T] [--strip T0 T1 DIR]
Out: lean-smooth/S2-slideshow-v15.mp4 (24 fps) / S2-slideshow-v15-30fps.mp4. Audio: audio/S2/S2-FINAL-v14.wav.
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import build_slideshow_v14 as V14            # noqa: E402  (parses --fps; v14 and below untouched)

b, V12, RFPS, AUDIO, SCENE_END = V14.b, V14.V12, V14.RFPS, V14.AUDIO, V14.SCENE_END
OUT = HERE / ("S2-slideshow-v15.mp4" if RFPS == 24 else f"S2-slideshow-v15-{RFPS}fps.mp4")
CHART = json.load(open(HERE / "frames" / "chart.json"))
S7 = b.SHOTS[6]
V14_PLATES, V14_FADES = list(S7["plates"]), list(S7["fades"])
assert V14_PLATES == ["S2-16a", "S2-16ab-lean-1", "S2-16b", "S2-16bc-lean-1", "S2-16bc-lean-2", "S2-16c"], V14_PLATES
NEW_PLATES = ["S2-16a"] + [c["image"] for c in CHART["swaps"]] + ["S2-16c"]
NEW_FADES = b.hard(0, [c["frame"] for c in CHART["swaps"]] + [CHART["b_from"]])
assert CHART["swaps"][0]["frame"] == 585 and CHART["b_from"] == 599      # the move window is v14's
_fp = b.frame_path


def frame_path(name):
    return HERE / "frames" / f"{name}.png" if name.startswith("LS-") else _fp(name)


b.frame_path = frame_path


def use(new=True):
    """Switch shot 7 between v15's drawings and v14's (for the compare)."""
    S7["plates"], S7["fades"] = (NEW_PLATES, NEW_FADES) if new else (V14_PLATES, V14_FADES)


use(True)
frame = V14.frame


def main():
    if "--still" in sys.argv:
        t = float(V12.arg("--still", 0))
        Image.fromarray(frame(t)).save(HERE / "work" / f"v15_still_{t:.3f}.png")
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
