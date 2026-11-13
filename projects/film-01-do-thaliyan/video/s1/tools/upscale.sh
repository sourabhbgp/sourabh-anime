#!/bin/zsh
# Upscale the Scene 1 board frames for the 1920x1080 picture cut.
# Real-ESRGAN ncnn-vulkan, cartoon model realesr-animevideov3 (same model as scripts/upscale_art.sh), 4x
# (S1-11 is already 1672 wide: 2x). Output keeps the full upscale (no downsize) so pushes up to 1.2 stay sharp.
# Usage (from the project folder): video/s1/tools/upscale.sh
set -e
bin=~/tools/realesrgan/realesrgan-ncnn-vulkan
out=video/s1/frames-hd
mkdir -p $out
for f in board/frames/S1-*.png; do
  n=${f:t:r}
  s=4; [[ $n == S1-11 ]] && s=2
  $bin -i $f -o $out/$n.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s $s >/dev/null 2>&1
  echo "  $out/$n.png (x$s)"
done
