"""Quick plate-size preview of one shot from its seq.json (no camera), with the voice guide. python prev.py 41"""
import json, subprocess, sys
from pathlib import Path
P = Path("projects/reel13-story-copy/s456anim")
sid = sys.argv[1]
T = json.load(open(P / "timing-s456.json")); sh = next(s for s in T["shots"] if s["id"] == sid)
seq = json.load(open(P / "shots" / sid / "seq.json"))
lst = P / "work-c" / f"prev-{sid}.txt"
with open(lst, "w") as f:
    for i, e in enumerate(seq):
        end = seq[i + 1]["from"] if i + 1 < len(seq) else sh["end"]
        f.write(f"file '{(P / 'shots' / sid / e['img']).resolve()}'\nduration {end - e['from']:.4f}\n")
    f.write(f"file '{(P / 'shots' / sid / seq[-1]['img']).resolve()}'\n")
out = P / "work-c" / f"prev-{sid}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-ss", str(sh["start"]),
                "-t", str(sh["end"] - sh["start"]), "-i", str(P / "voice-guide.wav"), "-vf", "crop=940:1672:0:0,fps=30,format=yuv420p",
                "-c:v", "libx264", "-crf", "16", "-c:a", "aac", "-shortest", str(out)], check=True)
print(out)
