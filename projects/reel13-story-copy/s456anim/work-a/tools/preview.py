"""Plate-size preview of shot 61 from shots/61/seq.json with the approved Scene 6 set (s6v3-set.mp3 starts at 30.5).
python preview.py [scale] [crop w:h:x:y]"""
import json, subprocess, sys
from pathlib import Path
WA = Path(__file__).resolve().parents[1]; S = WA.parent / "shots/61"
T0, T1 = 30.5, 42.57
seq = json.load(open(S / "seq.json"))
lst = WA / "chk/seq61.txt"
with open(lst, "w") as f:
    for i, e in enumerate(seq):
        end = seq[i + 1]["from"] if i + 1 < len(seq) else T1
        f.write(f"file '{S / e['img']}'\nduration {end - e['from']:.4f}\n")
    f.write(f"file '{S / seq[-1]['img']}'\n")
sc = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
crop = (f"crop={sys.argv[2]}," if len(sys.argv) > 2 else "")
out = WA / f"chk/prev61{'-crop' if crop else ''}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(WA / "s6v3-set.mp3"),
                "-vf", crop + f"scale=trunc(iw*{sc}/2)*2:trunc(ih*{sc}/2)*2,fps=30,format=yuv420p", "-t", f"{T1 - T0:.3f}",
                "-c:v", "libx264", "-crf", "16", "-c:a", "aac", str(out)], check=True)
print(out)
