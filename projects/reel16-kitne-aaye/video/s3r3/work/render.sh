# render.sh : scene 3 (426 frames), then the bed (300), then round 2's bed again for the proof. One at a time, only while no other render runs. Arg 1 = cache folder
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; C=$1
busy(){ ps ax -o command | grep -v grep | grep -E "(^|/)ffmpeg |chrome-headless|--headless|build[^ ]*\.py (frames|encode)|realesrgan"; }
job(){ # build cache frames out
  while :; do if [ -z "$(busy)" ] && mkdir video/.render-lock 2>/dev/null; then sleep 2; [ -z "$(busy)" ] && break; rmdir video/.render-lock; fi; sleep 5; done
  n=$3; t=$(date +%s); $PY $1 frames $2 0 $((n/3)) & a=$!; $PY $1 frames $2 $((n/3)) $((2*n/3)) & b=$!; $PY $1 frames $2 $((2*n/3)) $n & c=$!; wait $a; x=$?; wait $b; y=$?; wait $c; z=$?
  echo "$1 exit $x $y $z files $(ls $2 | wc -l) $(( $(date +%s)-t )) s"; [ "$x$y$z" = 000 ] && [ -n "$4" ] && $PY $1 encode $2 $4 0 $n; rmdir video/.render-lock; }
job video/s3r3/work/build.py $C/s3 426 video/s3r3/S3-r3.mp4
job video/s6bed-r3/work/build.py $C/s6 300 video/s6bed-r3/S6-1-r3.mp4
job video/s6bed-r2/work/build.py $C/s6old 300 ""
ls -la video/s3r3 video/s6bed-r3
