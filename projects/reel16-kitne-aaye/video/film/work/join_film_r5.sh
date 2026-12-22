#!/bin/zsh
# join_film_r5.sh S4.mp4 S5.mp4 SOUND.wav OUT.mp4 [plan] : film r5 (r4 with the '100 din pehle' rest: video/s1r8/S1-00-rest.mp4 stands for film-r3 frames 161 to 182) from its parts, one encode, frame-exact. Run from the reel folder. "plan" only checks the parts and frame counts.
S4=$1; S5=$2; A=$3; O=$4; [ -e $O ] && { echo "exists: $O"; exit 1; }
n(){ ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $1 | tr -d ', '; }
P=(video/hook-push/hook-push-v1-alone.mp4 video/film/film-r3.mp4 video/s1r8/S1-00-rest.mp4 video/film/film-r3.mp4 video/s3r3/S3-r3.mp4 $S4 $S5 video/s6bed-r3/S6-1-r3.mp4 video/s6door-r5/S6-3-r5.mp4 video/s6face-r3/S6-4a-r3.mp4 video/s6floor/S6-5-r3.mp4 video/s6last/S6-4b-r3.mp4 video/s6end/S6-6-r2.mp4)
B=(0 138 0 183 0 0 0 0 0 0 0 0 0); L=(159 23 34 1283 426 696 612 300 174 120 78 78 270); F=""; I=(); V=""; t=0
for i in {1..$#P}; do k=$((i-1)); c=$(n $P[$i]); e=$((B[$i]+L[$i])); [ "${c:-0}" -ge $e ] || { echo "short or missing: $P[$i] ${c:-0} < $e"; [ "$5" = plan ] || exit 3; }
  I+=(-i $P[$i]); F+="[${k}:v]trim=start_frame=${B[$i]}:end_frame=${e},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[v$k];"; V+="[v$k]"; echo "$t $P[$i] $B[$i]..$e (file $c)"; t=$((t+L[$i])); done; echo "total frames $t"; [ $t -eq 4253 ] || exit 4
[ "$5" = plan ] && exit 0
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
ffmpeg -nostdin -v error $I -i $A -filter_complex "${F}${V}concat=n=$#P:v=1:a=0,fps=30[v]" -map "[v]" -map "$#P:a" -c:v libx264 -preset medium -crf 15 -profile:v high -threads 6 -pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 -c:a aac -b:a 256k -ar 48000 -movflags +faststart $O && ffprobe -v error -count_packets -show_entries stream=codec_type,nb_read_packets,duration -of csv=p=0 $O
