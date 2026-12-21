# render.sh CACHE NAME : all 507 frames in two processes, then the silent file and the one with the locked sound, under the shared render lock
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s5r2/work/build.py
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 0 254 & a=$!; $PY $B frames $1 254 507 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l)"
[ "$x$y" = 00 ] && $PY $B encode $1 video/s5r2/$2.mp4 0 507 && ffmpeg -v error -n -i video/s5r2/$2.mp4 -i sound/s5/s5-r3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart video/s5r2/$2-sound.mp4; ls -la video/s5r2
