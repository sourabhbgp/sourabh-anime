# render.sh CACHE : all 525 frames in two processes, then the silent file, under the shared render lock
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s4r3/work/build.py
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 0 262 & a=$!; $PY $B frames $1 262 525 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l)"
[ "$x$y" = 00 ] && $PY $B encode $1 video/s4r3/S4-r2.mp4 0 525 && ffmpeg -v error -n -i video/s4r3/S4-r2.mp4 -i sound/s4/s4-r3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart video/s4r3/S4-r2-sound.mp4; ls -la video/s4r3
