#!/usr/bin/env python3
"""Join Scene 1 v4 + the day-two transition (dissolving into this Scene 2 render's first frame) + Scene 2, on the
continuous joined audio media/preview/S1S2-join.wav (Scene 1 mix + transition + Scene 2 mix, sample exact).
Usage (repo root): .venv-parler/bin/python projects/reel13-story-copy/s2anim/join.py s2-step2-v1 s1s2-v1"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
PRJ = HERE.parent
sys.path.insert(0, str(PRJ / "s1anim"))
s2name, outname = sys.argv[1], sys.argv[2]
S1 = PRJ / "s1anim/out/s1-step2-v4.mp4"
S2 = HERE / "out" / f"{s2name}.mp4"
TR = HERE / "out" / f"transition-{s2name}.mp4"
AUDIO = PRJ / "media/preview/S1S2-join.wav"
DST = HERE / "out" / f"{outname}.mp4"

sys.argv = ["day2_transition.py", str(S2)]
import day2_transition as D   # noqa: E402  (Scene 1's transition script, unchanged; only its output path differs)
D.OUT = TR
D.main()

lst = HERE / "out" / f"{outname}.txt"
lst.write_text("".join(f"file '{p.resolve()}'\n" for p in (S1, TR, S2)))
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(AUDIO),
                "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", str(DST)], check=True)
lst.unlink()
print(DST)
