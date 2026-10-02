#!/bin/zsh
# usage: slice.sh <scene number>  -> video-v8/s<n>/mix.wav (window from assembly.json, exact scene length)
set -e
cd ${0:A:h}/../..
N=$1; [[ -n "$N" ]] || { echo "usage: slice.sh <scene number>"; exit 1; }
TOTAL=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video-v8/mix/mix-full.wav)
read S E <<< $(python3 - $N $TOTAL <<'PY'
import json, sys
n, total = sys.argv[1], float(sys.argv[2])
a = json.load(open("media/voice/part1/assembly.json"))
sc = []
for x in a:  # scene starts only: a later marker of the same scene ("S7 silent face") is not a new scene
    if x["scene"].startswith("S") and x["scene"][1:2].isdigit() and not (sc and sc[-1][1] == x["scene"].split()[0]):
        sc.append((x["t"], x["scene"].split()[0]))
for i, (t, s) in enumerate(sc):
    if s == "S" + n:
        print(t, sc[i + 1][0] if i + 1 < len(sc) else total)
PY
)
D=$(python3 -c "print(round($E-$S,3))")
mkdir -p video-v8/s$N
ffmpeg -y -v error -i video-v8/mix/mix-full.wav -ss $S -t $D -af "apad" -t $D -ar 48000 video-v8/s$N/mix.wav
echo "S$N: $S to $E ($D s) -> video-v8/s$N/mix.wav"
