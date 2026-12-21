# join.sh BED OUT : BED + the morning door (frames 156 to 260 of S6-23-r1), with s6-r4.wav to the palm (300 + 105 frames = 13.50 s)
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; [ -e video/s6bed-r2/$2 ] && { echo "exists: $2"; exit 1; }
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
ffmpeg -v error -n -threads 3 -i video/s6bed-r2/$1 -i video/s6door/S6-23-r1.mp4 -t 13.5 -i sound/s6/s6-r4.wav -filter_complex "[1:v]trim=start_frame=156:end_frame=261,setpts=PTS-STARTPTS[d];[0:v]setpts=PTS-STARTPTS[b];[b][d]concat=n=2:v=1[v]" -map '[v]' -map 2:a -c:v libx264 -preset slow -crf 14 -threads 3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -ar 48000 -movflags +faststart video/s6bed-r2/$2; echo "join exit $?"
ffprobe -v error -count_frames -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_frames,duration -of compact video/s6bed-r2/$2
