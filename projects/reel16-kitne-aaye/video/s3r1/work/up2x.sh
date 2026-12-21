# 2x of the in-between states, same model as the stills; two at a time. States identical to an earlier 1x are taken from old2/
cd "$(dirname "$0")"; export T=~/tools/realesrgan
one(){ n=$1; [ -e src2x/$n ] && exit; cmp -s src1x/$n old2/src1x/$n && cp old2/src2x/$n src2x/$n && exit; $T/realesrgan-ncnn-vulkan -i src1x/$n -o src2x/$n -m $T/models -n realesr-animevideov3 -s 2 >/dev/null 2>&1; }
export -f one; ls src1x | xargs -P 2 -I{} bash -c 'one {}'; ls src2x | wc -l
