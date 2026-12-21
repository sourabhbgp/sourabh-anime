# join.sh : round 2's picture copied frame for frame, with s6-r3-subah.wav to 17.90
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; ffmpeg -v error -n -i video/s6door-r2/scene6-to-palm-r2-subah.mp4 -t 17.9 -i sound/s6/s6-r3-subah.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart video/s6door-r3/scene6-to-palm-r3-subah.mp4; echo "join exit $?"
