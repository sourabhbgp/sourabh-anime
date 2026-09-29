#!/bin/zsh
# Sharpen cropped art panels for 1080x1920: Real-ESRGAN (free, BSD-3; cartoon model
# realesr-animevideov3) at 4x, then down to 1440 px wide so Ken Burns moves have room.
# Grid panels come out about 464 px wide; stretched straight to 1080 they look soft.
# Usage: scripts/upscale_art.sh <in.png>... (writes <name>-hd.png next to each)
# Install once: the macOS release zip of Real-ESRGAN ncnn-vulkan unpacked into ~/tools/realesrgan
set -e
bin=~/tools/realesrgan/realesrgan-ncnn-vulkan
for f in "$@"; do
  out=${f:r}-hd.png
  $bin -i $f -o $out.tmp.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s 4 >/dev/null 2>&1
  python3 -c "
from PIL import Image; im=Image.open('$out.tmp.png'); w,h=im.size
im.resize((1440, round(h*1440/w)), Image.LANCZOS).save('$out')"
  rm $out.tmp.png
  echo "  $out"
done
