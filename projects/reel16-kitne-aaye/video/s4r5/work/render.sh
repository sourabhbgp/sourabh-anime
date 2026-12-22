# render.sh CACHE NAME : 696 frames in two processes, then the silent file and the one with sound. One render at a time (shared lock + ps check); never overwrites
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; B=video/s4r5/work/build.py; O=video/s4r5/$2
busy(){ ps -axo command | grep -E "(^|/)ffmpeg |build[a-z0-9_]*\.py .*(frames|encode)|hyperframes render" | grep -v grep | grep -q .; }
until mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
while busy; do sleep 4; done; echo "start $(date +%T)"
$PY $B frames $1 0 340 & a=$!; $PY $B frames $1 340 696 & b=$!; wait $a; x=$?; wait $b; y=$?; echo "render exit $x $y, files $(ls $1 | wc -l) $(date +%T)"
[ "$x$y" = 00 ] && $PY $B encode $1 $O.mp4 0 696 && ffmpeg -v error -n -i $O.mp4 -i sound/s4-r8/s4-r8.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $O-sound.mp4; ls -la video/s4r5; date +%T
