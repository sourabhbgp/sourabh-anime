# render.sh CACHE a b [a b ...] : frames in parallel, one process per pair (max 3), only when nothing else renders
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; PY=../../.venv-parler/bin/python; C=$1; shift
until ! pgrep -fl "ffmpeg|build.*\.py|render\.sh" | grep -v "^$$ \|^$PPID \|s5r3\|pgrep" | grep -q . && mkdir video/.render-lock 2>/dev/null; do sleep 4; done; trap 'rmdir video/.render-lock' EXIT
s=$(date +%s); P=(); while [ $# -gt 1 ]; do $PY video/s5r3/work/build.py frames $C $1 $2 & P+=($!); shift 2; done; r=; for p in ${P[@]}; do wait $p; r="$r $?"; done; echo "exit$r, files $(ls $C | wc -l), $(( $(date +%s)-s )) s"
