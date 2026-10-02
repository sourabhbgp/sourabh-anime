#!/bin/zsh
# Version B FINAL join (2026-10-03): the eight scene renders trimmed to their B scene lengths IN FRAMES (scene starts from
#   video-v9b/voice/assembly-b.json, rounded to 30 fps frames, like A's join: S1 575, S3 266), one continuous
#   video-v9b/mix/mix-full.wav underneath -> out/final-instagram-b.mp4 (never overwrites out/final-instagram.mp4).
set -e
# audio AAC at 256k: at 192k the encoder overshot one transient (narrator, 1.71 s) to -0.06 dBFS; 256k keeps it at -1.76
cd ${0:A:h}/..
SRC=(out/v8-s1.mp4 out/b-s2.mp4 out/v8-s3.mp4 out/v8-s4.mp4 out/b-s5.mp4 out/v8-s6.mp4 out/b-s7.mp4 out/v8-s8.mp4)
read -A N <<< "$(python3 - <<'PY'
import json, subprocess
a = json.load(open("video-v9b/voice/assembly-b.json"))
st = []
for x in a:
    s = x["scene"].split()[0] if x["scene"] else ""
    if s[:1] == "S" and s[1:].isdigit() and s not in [q for q, _ in st]: st.append((s, x["t"]))
tot = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "video-v9b/mix/mix-full.wav"], capture_output=True, text=True).stdout)
f = [round(t * 30) for _, t in st] + [round(tot * 30)]
print(*[f[i + 1] - f[i] for i in range(8)])
PY
)"
echo "frames per scene: ${N[@]}"
IN=(); FC=""; CAT=""
for i in {1..8}; do IN+=(-i ${SRC[$i]}); FC+="[$((i-1)):v]trim=end_frame=${N[$i]},setpts=PTS-STARTPTS,format=yuv420p[v$i];"; CAT+="[v$i]"; done
ffmpeg -y -v error ${IN[@]} -i video-v9b/mix/mix-full.wav -filter_complex "${FC}${CAT}concat=n=8:v=1:a=0[v]" -map "[v]" -map 8:a \
  -c:v libx264 -preset slow -crf 16 -r 30 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
  -c:a aac -b:a 256k -af apad -shortest -movflags +faststart out/final-instagram-b.mp4
ffprobe -v error -count_frames -show_entries stream=codec_type,nb_read_frames,duration -of csv=p=0 out/final-instagram-b.mp4
