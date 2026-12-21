# render.sh CACHE NAME : 78 frames in two processes under the shared render lock, then the silent file and the one with the locked sound (21.90 to 24.50)
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s6floor/work/build.py; O=video/s6floor/$2
until mkdir video/.render-lock 2>/dev/null; do sleep 3; done; trap 'rmdir video/.render-lock' EXIT
$PY video/s6floor/work/build_r2.py frames $1 0 39 & a=$!; $PY video/s6floor/work/build_r2.py frames $1 39 78 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l)"
[ "$x$y" = 00 ] && $PY $B encode $1 $O.mp4 && ffmpeg -v error -n -i $O.mp4 -ss 21.9 -t 2.6 -i sound/s6/s6-r1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $O-sound.mp4; ls -la video/s6floor
