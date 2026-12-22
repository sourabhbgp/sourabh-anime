#!/bin/zsh
# join.sh CACHE OUT film|alone : the 159 hook frames (+ film-r3 frames 138 to 317 = 6.0 s from second 4.60) + sound r7. Never overwrites. From the reel folder.
[ -e $2 ] && { echo "exists: $2"; exit 1; }
C="scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp,setsar=1,format=yuv420p"
O=(-c:v libx264 -preset medium -crf 14 -threads 6 -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart)
if [ $3 = film ]; then ffmpeg -nostdin -v error -framerate 30 -i $1/%04d.png -ss 4 -i video/film/film-r3.mp4 -i sound/hook-push/hook-push-r7-into-film.wav -filter_complex "[0:v]${C}[a];[1:v]trim=start_frame=18:end_frame=198,setpts=PTS-STARTPTS,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0,fps=30[v]" -map "[v]" -map 2:a $O $2
else ffmpeg -nostdin -v error -framerate 30 -i $1/%04d.png -i sound/hook-push/hook-push-r7.wav -vf $C -map 0:v -map 1:a $O $2; fi
ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration,width,height -of csv=p=0 $2
