#!/usr/bin/env bash
# Contact sheet of a rendered reel, one frame every 2 s, with Instagram's unsafe areas shaded red.
# Any sticker, chat text or face that touches red (or the frame edge) fails the safe-zone gate.
# Usage: safe_zone_sheet.sh <reel.mp4> <out.png>
set -euo pipefail
in="$1"; out="$2"
# enough columns for the whole reel in two rows (a fixed 11x2 grid stopped at 44 s)
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
cols=$(python3 -c "import math;print(math.ceil(math.ceil($dur/2)/2))")
# 1080x1920 frame. Red: top bar (y < 230), caption and buttons (y > 1500),
# right-side action buttons (x > 940, y 900 to 1500), and a 60 px side margin.
ffmpeg -v error -y -i "$in" -vf "fps=1/2,\
drawbox=x=0:y=0:w=iw:h=230:color=red@0.35:t=fill,\
drawbox=x=0:y=1500:w=iw:h=ih-1500:color=red@0.35:t=fill,\
drawbox=x=940:y=900:w=iw-940:h=600:color=red@0.35:t=fill,\
drawbox=x=0:y=230:w=60:h=1270:color=red@0.35:t=fill,\
drawbox=x=1020:y=230:w=60:h=670:color=red@0.35:t=fill,\
scale=270:-1,tile=${cols}x2" "$out"
echo "$out"
