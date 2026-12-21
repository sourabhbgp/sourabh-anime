# render.sh CACHE : all 525 frames, two processes, under the shared render lock
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s4r1/work/build.py
until mkdir video/.render-lock 2>/dev/null; do sleep 5; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 0 262 & a=$!; $PY $B frames $1 262 525 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l)"
