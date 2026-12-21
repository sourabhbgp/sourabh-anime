# render.sh CACHE NAME : all 300 frames in three processes, then the silent file, under the shared render lock
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s6bed-r2/work/build.py
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 0 100 & a=$!; $PY $B frames $1 100 200 & b=$!; $PY $B frames $1 200 300 & c=$!; wait $a; x=$?; wait $b; y=$?; wait $c; z=$?; echo "render exit $x $y $z, files $(ls $1 | wc -l)"
[ "$x$y$z" = 000 ] && $PY $B encode $1 video/s6bed-r2/$2.mp4 0 300; ls -la video/s6bed-r2
