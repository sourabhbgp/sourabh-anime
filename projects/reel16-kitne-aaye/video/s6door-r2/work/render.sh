# render.sh CACHE : S6-2-r2 (156 frames) in two processes, then S6-1 + new S6-2 + S6-3 as it is with s6-r2-subah.wav to 17.90, under the shared render lock. bash, any folder
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s6door-r2/work/build.py; D=video/s6door-r2; W=sound/s6/s6-r2-subah.wav
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
$PY $B frames $1 0 78 & a=$!; $PY $B frames $1 78 156 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l)"; [ "$x$y" = 00 ] || exit 1
$PY $B encode $1 $1.silent.mp4 0 156 || exit 1
ffmpeg -v error -n -i $1.silent.mp4 -ss 9.2 -t 5.2 -i $W -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $D/S6-2-r2.mp4 || exit 1
bash $D/work/join.sh $1
