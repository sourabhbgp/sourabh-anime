"""Agent B quick preview: a shot's seq.json at plate size (no camera) on the approved mix.
python prev.py <shot> [scale]  -> tools-b/prev-<shot>.mp4"""
import json
import subprocess
import sys

P = "projects/reel13-story-copy/s2anim"
T = json.load(open(f"{P}/timing-s2.json"))
sh = sys.argv[1]
sc = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
shot = next(s for s in T["shots"] if s["id"] == sh)
S = json.load(open(f"{P}/shots/{sh}/seq.json"))
lst = f"{P}/tools-b/prev-{sh}.txt"
with open(lst, "w") as fo:
    for a, b in zip(S, S[1:] + [{"from": shot["end"]}]):
        n = round(b["from"] * 30) - round(a["from"] * 30)
        fo.write(f"file '../shots/{sh}/{a['img']}'\nduration {n / 30:.6f}\n")
    fo.write(f"file '../shots/{sh}/{S[-1]['img']}'\n")
w = int(941 * sc) // 2 * 2
h = int(1672 * sc) // 2 * 2
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-ss", str(shot["start"]),
                "-t", str(shot["end"] - shot["start"]), "-i", "projects/reel13-story-copy/media/s2/S2-mix.wav",
                "-vf", f"fps=30,scale={w}:{h}", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-c:a", "aac",
                "-shortest", f"{P}/tools-b/prev-{sh}.mp4"], check=True)
print(f"{P}/tools-b/prev-{sh}.mp4")
