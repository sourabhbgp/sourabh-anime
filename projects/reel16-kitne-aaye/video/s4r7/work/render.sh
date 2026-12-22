# render.sh CACHE : from the reel folder, under the shared render lock. r6 frames again (proof), r7 = r6 + the 279 changed frames, encode. Never overwrites
PY=../../.venv-parler/bin/python; C=$1; O=video/s4r7/S4-r7; [ -e $O.mp4 ] && exit 1
until mkdir video/.render-lock 2>/dev/null; do sleep 3; done; trap 'rmdir video/.render-lock' EXIT INT TERM; mkdir -p $C/r6 $C/r7; date +%T
cat > $C/old.py <<'P'
import sys; sys.path.insert(0,'video/s4r7/work'); import build as N, cv2
for f in range(int(sys.argv[2]),int(sys.argv[3])): cv2.imwrite(f'{sys.argv[1]}/{f:04d}.png',N.frame(f,False),[cv2.IMWRITE_PNG_COMPRESSION,1])
P
for r in "0 180" "180 350" "350 520" "520 696"; do ( PYTHONPATH=. $PY $C/old.py $C/r6 ${=r} && $PY video/s4r7/work/build.py frames $C/r7 ${=r} ) & done; wait
[ $(ls $C/r6 | wc -l) -eq 696 ] && [ $(ls $C/r7 | wc -l) -eq 696 ] || { echo missing; exit 3; }
$PY video/s4r5/work/build.py encode $C/r7 $O.mp4 0 696 && echo done; date +%T
