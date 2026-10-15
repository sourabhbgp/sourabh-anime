#!/bin/zsh
# Version B. usage: slice.sh <scene number | open>  -> video-v9b/s<n>/mix.wav (or video-v9b/open/mix.wav)
#   window from video-v9b/voice/assembly-b.json, exact length; "open" = B 0 to the S2 start (pre-roll, hook, rewind, S1).
set -e
cd ${0:A:h}/../..
N=$1; [[ -n "$N" ]] || { echo "usage: slice.sh <scene number | open>"; exit 1; }
TOTAL=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video-v9b/mix/mix-full.wav)
read S E <<< $(python3 - $N $TOTAL <<'PY'
import json, sys
n, total = sys.argv[1], float(sys.argv[2])
a = json.load(open("video-v9b/voice/assembly-b.json"))
sc = []
for x in a:  # scene starts only: a later marker of the same scene ("S7 silent face") is not a new scene
    if x["scene"].startswith("S") and x["scene"][1:2].isdigit() and not (sc and sc[-1][1] == x["scene"].split()[0]):
        sc.append((x["t"], x["scene"].split()[0]))
if n == "open":
    print(0, dict((s, t) for t, s in sc)["S2"])
for i, (t, s) in enumerate(sc):
    if s == "S" + n:
        print(t, sc[i + 1][0] if i + 1 < len(sc) else total)
PY
)
D=$(python3 -c "print(round($E-$S,3))")
[[ "$N" == "open" ]] && O=video-v9b/open || O=video-v9b/s$N
mkdir -p $O
ffmpeg -y -v error -i video-v9b/mix/mix-full.wav -ss $S -t $D -af "apad" -t $D -ar 48000 $O/mix.wav
echo "$N: $S to $E ($D s) -> $O/mix.wav"
