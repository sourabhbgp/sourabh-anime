#!/bin/zsh
# Upscale every e-konte panel used by board/konte.json (Real-ESRGAN ncnn-vulkan, cartoon model realesr-animevideov3,
# the same method as video/s1/tools/upscale.sh). 4x for panels under 960 px wide, 2x for the rest, so every raw
# upscale is at least 1920 wide. Raw upscales are a cache (default video/s1-ek/.up-cache, override with UP_CACHE);
# build_ek.py then fits each one to the size its cut needs and writes video/s1-ek/frames-hd/.
# Usage (from anywhere): video/s1-ek/tools/upscale.sh
set -e
cd ${0:A:h}/../../..
bin=~/tools/realesrgan/realesrgan-ncnn-vulkan
cache=${UP_CACHE:-video/s1-ek/.up-cache}
mkdir -p $cache
python3 - <<'P' > $cache/list.txt
import json
seen = []
for c in json.load(open("board/konte.json"))["cuts"]:
    for p in c["panels"]:
        if p["img"] not in seen: seen.append(p["img"])
print("\n".join(seen))
P
for rel in $(cat $cache/list.txt); do
  f=board/$rel; n=${f:t:r}
  [[ -s $cache/$n.png ]] && continue
  w=$(sips -g pixelWidth $f | awk '/pixelWidth/ {print $2}')
  s=4; (( w >= 960 )) && s=2
  $bin -i $f -o $cache/$n.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s $s >/dev/null 2>&1
  echo "  $n.png ${w}px x$s"
done
echo "upscaled: $(ls $cache/*.png | wc -l) panels in $cache"
