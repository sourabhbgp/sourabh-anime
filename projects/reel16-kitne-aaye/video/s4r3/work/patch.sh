# patch.sh CACHE : round 3, only frames 291-341 over a copy of the round 2 cache, then the two files, under the lock
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s4r3/work/build.py; n=0
until mkdir video/.render-lock 2>/dev/null; do n=$((n+1)); [ $n -gt 110 ] && { echo "lock busy, not rendered"; exit 1; }; sleep 5; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 291 316 & a=$!; $PY $B frames $1 316 342 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "exit $x $y, files $(ls $1 | wc -l)"
[ "$x$y" = 00 ] && $PY $B encode $1 video/s4r3/S4-r3.mp4 0 525 && ffmpeg -v error -n -i video/s4r3/S4-r3.mp4 -i sound/s4/s4-r3.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart video/s4r3/S4-r3-sound.mp4
