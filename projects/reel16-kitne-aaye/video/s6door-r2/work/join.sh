# join.sh CACHE : S6-1-r1 + new S6-2 + S6-3 (from S6-23-r1, its key frame at 5.20), all pictures copied, nothing encoded again; sound s6-r2-subah.wav to 17.90
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; R=$PWD; O=video/s6door-r2/scene6-to-palm-r2-subah.mp4; C=$1
ffmpeg -v error -n -ss 5.2 -i video/s6door/S6-23-r1.mp4 -c copy -an $C.s63.mp4 || exit 1
printf "file '%s'\n" $R/video/s6bed/S6-1-r1.mp4 $C.silent.mp4 $C.s63.mp4 > $C.txt
ffmpeg -v error -n -f concat -safe 0 -i $C.txt -t 17.9 -i sound/s6/s6-r2-subah.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $O; echo "join exit $?"
