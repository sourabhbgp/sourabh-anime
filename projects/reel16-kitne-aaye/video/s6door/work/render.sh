# render.sh CACHE NAME : all 261 frames in two processes, then the silent file and the one with the locked sound (s6-r1.wav, 9.20 to 17.90), under the shared render lock
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s6door/work/build.py
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 0 131 & a=$!; $PY $B frames $1 131 261 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l)"
[ "$x$y" = 00 ] && $PY $B encode $1 video/s6door/$2.mp4 0 261 && ffmpeg -v error -n -i video/s6door/$2.mp4 -ss 9.2 -t 8.7 -i sound/s6/s6-r1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart video/s6door/$2-sound.mp4; ls -la video/s6door
