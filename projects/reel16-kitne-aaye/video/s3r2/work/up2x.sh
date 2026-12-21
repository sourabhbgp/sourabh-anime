# 2x of the new in-between states, same model as the stills; two at a time; existing files are kept
cd "$(dirname "$0")"; export T=~/tools/realesrgan
one(){ n=$1; [ -e src2x/$n ] && exit; $T/realesrgan-ncnn-vulkan -i src1x/$n -o src2x/$n -m $T/models -n realesr-animevideov3 -s 2 >/dev/null 2>&1; }
export -f one; ls src1x | xargs -P 2 -I{} bash -c 'one {}'; ls -la src2x
