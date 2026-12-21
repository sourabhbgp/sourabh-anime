#!/bin/zsh
# film/<slot>.png -> film2x/<slot>.png (1882x3344), same model as the approved stills. args: slots (default: all)
cd ${0:a:h}; [ $# -eq 0 ] && set -- film/*.png(:t:r)
for n in "$@"; do ~/tools/realesrgan/realesrgan-ncnn-vulkan -i film/$n.png -o film2x/$n.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s 2 2>/dev/null; done
