#!/bin/zsh
# YouTube copy of video-v8/mix/foley.sh: foley.txt (shared, read only) -> video-v8/yt/foley-full-yt.wav (all cues placed at reel time, full length)
set -e
cd ${0:A:h}/../..
TOTAL=$(ffprobe -v error -show_entries format=duration -of csv=p=0 ${VOICE:-video-v8/yt/voice-full-yt.wav})
python3 - "$TOTAL" <<'PY'
import sys, subprocess
total = sys.argv[1]; ins = []; fl = []; mix = []
for ln in open("video-v8/mix/foley.txt"):
    ln = ln.split("#")[0].split()
    if not ln: continue
    t, f, g = float(ln[0]), ln[1], ln[2]; i = len(ins) // 2; ins += ["-i", f]
    chain = f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo"
    if len(ln) >= 5:
        s, d = float(ln[3]), float(ln[4])
        chain += f",atrim={s}:{s+d},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={d-0.12:.2f}:d=0.12"
    ms = int(round(t * 1000))
    chain += f",volume={g},adelay={ms}|{ms}[f{i}]"; fl.append(chain); mix.append(f"[f{i}]")
if not fl:
    fl = ["anullsrc=r=48000:cl=stereo[f0]"]; mix = ["[f0]"]
graph = ";".join(fl) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,apad,atrim=0:{total}[o]"
subprocess.run(["ffmpeg", "-y", "-v", "error"] + ins + ["-filter_complex", graph, "-map", "[o]", "-ar", "48000", "video-v8/yt/foley-full-" + __import__("os").environ.get("TAG","yt") + ".wav"], check=True)
print("foley-full.wav built,", len(mix), "cues")
PY
