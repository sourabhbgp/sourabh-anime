#!/bin/bash
# finish.sh <clip>: raw mp4 (16 fps) -> 2x realesr-animevideov3 -> 1080x1920, 15 drawings a second, each held two frames (30 fps)
# + contact sheet (6 a second). Never overwrites another worker's clip: out/clips2/model-<clip>.mp4 only.
set -e; cd "$(dirname "$0")"; c=$1; w=work/$c; O=../../out/clips2; rm -rf $w; mkdir -p $w/a $w/b
ffmpeg -v error -i raw/$c.mp4 $w/a/%03d.png
~/tools/realesrgan/realesrgan-ncnn-vulkan -i $w/a -o $w/b -n realesr-animevideov3 -s 2 -f png -m ~/tools/realesrgan/models >$w/esr.log 2>&1
ffmpeg -v error -y -framerate 15 -i $w/b/%03d.png -vf "scale=1080:1920:flags=lanczos:out_color_matrix=bt709:out_range=tv,setsar=1,fps=30" -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an $O/model-$c.mp4
ffmpeg -v error -y -i $O/model-$c.mp4 -vf "fps=6,scale=270:-1,tile=8x4:padding=4" -frames:v 1 $O/model-$c-sheet.jpg
ffprobe -v error -count_frames -select_streams v -show_entries stream=width,height,r_frame_rate,nb_read_frames -of csv=p=0 $O/model-$c.mp4
