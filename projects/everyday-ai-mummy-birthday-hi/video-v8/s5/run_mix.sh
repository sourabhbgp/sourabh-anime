#!/bin/zsh
# S5 builder: take the reel-wide mix lock, rebuild the mix, check the music stem, slice every built scene.
set -e
cd ${0:A:h}/../..
until mkdir video-v8/mix/.lock 2>/dev/null; do echo "waiting for lock"; sleep 10; done
trap 'rmdir video-v8/mix/.lock' EXIT
zsh video-v8/mix/mix.sh
# music stem must not be silent anywhere from 45 s on (short-term loudness)
ffmpeg -hide_banner -nostats -i video-v8/mix/music-full.wav -af ebur128 -f null - 2>&1 | python3 -c "
import sys,re
bad=[];mn=(0,99)
for l in sys.stdin:
    m=re.search(r't:\s*([\d.]+).*S:\s*(-?[\d.inf]+)',l)
    if not m: continue
    t=float(m.group(1)); s=float(m.group(2)) if 'inf' not in m.group(2) else -120
    if t>=45:
        if s<mn[1]: mn=(t,s)
        if s<-45: bad.append((t,s))
print('music stem min short-term from 45 s:',mn,'; windows under -45:',len(bad), bad[:5])
sys.exit(1 if bad else 0)
"
for n in 1 2 3 4 5 6; do zsh video-v8/mix/slice.sh $n; mkdir -p video-v8/s$n/render/assets/audio; cp video-v8/s$n/mix.wav video-v8/s$n/render/assets/audio/mix.wav; done
echo DONE
