# 2x like the approved stills (Real-ESRGAN, same model), one at a time. args: names in src1x
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye/video/s2r3d/work
for n in "$@"; do ~/tools/realesrgan/realesrgan-ncnn-vulkan -i src1x/$n.png -o src2x/$n.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s 2 2>/dev/null; done
