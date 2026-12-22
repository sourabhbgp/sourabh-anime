# render.sh CACHE_S4R5 CACHE_S5R4 OUTDIR : S4-r6 and S5-r5 (silent, and with their untouched sound). One render at a time (shared lock + ps); never overwrites
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python
busy(){ ps -axo command | grep -E "(^|/)ffmpeg |build[a-z0-9_]*\.py .*(frames|encode)|hyperframes render" | grep -v grep | grep -q .; }
until mkdir video/.render-lock 2>/dev/null; do sleep 3; done; trap 'rmdir video/.render-lock' EXIT; while busy; do sleep 3; done; date +%T
$PY video/s4r6/work/build.py $1 $3/s4 & a=$!; $PY video/s5r5/work/build.py $2 $3/s5 & b=$!; wait $a && wait $b || exit 1; date +%T
$PY video/s4r5/work/build.py encode $3/s4 video/s4r6/S4-r6.mp4 0 696 && $PY video/s5r3/work/build.py encode $3/s5 video/s5r5/S5-r5.mp4 0 612 || exit 1
ffmpeg -v error -n -i video/s4r6/S4-r6.mp4 -i video/s4r5/S4-r5-sound.mp4 -map 0:v -map 1:a -c copy -movflags +faststart video/s4r6/S4-r6-sound.mp4
ffmpeg -v error -n -i video/s5r5/S5-r5.mp4 -i video/s5r3/S5-r4-sound.mp4 -map 0:v -map 1:a -c copy -movflags +faststart video/s5r5/S5-r5-sound.mp4; date +%T
