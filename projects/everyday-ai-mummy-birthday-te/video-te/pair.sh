#!/bin/zsh
# pair.sh <render> <scene posted start frame> <out.jpg> t1 t2 ... : Hindi (top) vs Telugu (bottom) at scene times, 270 px wide each
R=$1; S=$2; O=$3; shift 3
P=${PAIR_P:-/Users/sourabh/Desktop/sourabh-anime/projects/everyday-ai-mummy-birthday-hi/out/final-instagram-c.mp4}
T=/private/tmp/claude-501/s/681571598548/scratchpad/pair; rm -rf $T; mkdir -p $T; i=0
for t in $@; do
  f=$(python3 -c "print(round($t*30))")
  ffmpeg -v error -y -i $P -vf "select=eq(n\,$((S+f))),scale=360:-1" -frames:v 1 $T/h$i.png
  ffmpeg -v error -y -i $R -vf "select=eq(n\,$f),scale=360:-1" -frames:v 1 $T/t$i.png
  i=$((i+1))
done
python3 - $T $i $O <<'PY'
import sys; from PIL import Image
T,n,O=sys.argv[1],int(sys.argv[2]),sys.argv[3]
im=[Image.open(f"{T}/h{k}.png") for k in range(n)]; w,h=im[0].size
c=Image.new("RGB",(w*n,h*2),"white")
for k in range(n): c.paste(Image.open(f"{T}/h{k}.png"),(k*w,0)); c.paste(Image.open(f"{T}/t{k}.png"),(k*w,h))
c.save(O)
PY
