cd "$(dirname "$0")"
~/tools/realesrgan/realesrgan-ncnn-vulkan -i out/final -o out/x4-r1 -m ~/tools/realesrgan/models -n realesr-animevideov3 -s 4 -f png && echo ESRGAN-OK
