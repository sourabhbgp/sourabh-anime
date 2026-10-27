#!/bin/zsh
# Upscale face-set crops to 1024x1024 for training: Real-ESRGAN anime 4x, then down to 1024 (crops/NN.png -> hd/NN.png).
bin=~/tools/realesrgan/realesrgan-ncnn-vulkan
PY=~/Desktop/sourabh-anime/.venv-parler/bin/python
for id in "$@"; do
  [[ -f hd/$id.png ]] && continue
  $bin -i crops/$id.png -o hd/$id.tmp.png -m ~/tools/realesrgan/models -n realesr-animevideov3 -s 4 >/dev/null 2>&1
  $PY -c "from PIL import Image; Image.open('hd/$id.tmp.png').convert('RGB').resize((1024,1024), Image.LANCZOS).save('hd/$id.png')"
  rm hd/$id.tmp.png; echo -n "$id "
done; echo
