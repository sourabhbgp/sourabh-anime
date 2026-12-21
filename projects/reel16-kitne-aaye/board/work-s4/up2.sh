# waits for the first run to end, then upscales the final set into the new folder
cd "$(dirname "$0")"
while pgrep -f "realesrgan-ncnn-vulkan -i out/final -o out/x4 " >/dev/null; do sleep 2; done
bash up.sh
