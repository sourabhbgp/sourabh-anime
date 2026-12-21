#!/bin/zsh
# join_film_r2.sh SOUND.wav OUT.mp4 [end] : the whole film (or with "end" only from scene 6, 96.20) from its parts, one encode. Run from the reel folder. Frame counts of the new parts are read from the files.
A=$1; O=$2; [ -e $O ] && { echo "exists: $O"; exit 1; }
n(){ ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $1 | tr -d ', '; }
if [ "$3" = end ]; then P=(); L=(); SS=(-ss 96.2); else P=(video/s2r3d/hook-s1-s2-r3d.mp4 video/s3r2/S3-r2.mp4 video/s4r4/S4-r4.mp4 video/s5r2/S5-r2.mp4); L=(1466 408 505 507); SS=(); fi
Q=(video/s6bed-r2/S6-1-r2.mp4 video/s6door-r5/S6-3-r5.mp4 ${S4A:-video/s6face-r3/S6-4a-r3.mp4} ${S5:-video/s6floor/S6-5-r3.mp4} ${S4B:-video/s6last/S6-4b-r3.mp4} ${S66:-video/s6end/S6-6-r1.mp4})
P+=($Q); L+=(300 $(n $Q[2]) 120 78 78 $(n $Q[6])); F=""; I=(); V=""; k=0; t=0
for i in {1..$#P}; do [ -e $P[$i] ] || { echo "missing $P[$i]"; exit 2; }; c=$(n $P[$i]); [ $c -ge $L[$i] ] || { echo "short: $P[$i] $c < $L[$i]"; exit 3; }; I+=(-i $P[$i]); F+="[$k:v]trim=end_frame=$L[$i],setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v$k];"; V+="[v$k]"; echo "$t $P[$i] $L[$i] (file $c)"; k=$((k+1)); t=$((t+L[$i])); done; echo "total frames $t"
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
ffmpeg -nostdin -v error $I $SS -i $A -filter_complex "${F}${V}concat=n=$k:v=1:a=0,fps=30[v]" -map "[v]" -map "${k}:a" -c:v libx264 -preset medium -crf 15 -profile:v high -threads 6 -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart $O && ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv=p=0 $O
