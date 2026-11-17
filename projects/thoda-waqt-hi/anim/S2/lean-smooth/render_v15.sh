#!/bin/sh
# Lean-smooth: compare, then S2 v15 at 24 and 30 fps, each under anim/RENDER.lock.  sh render_v15.sh  (from the repo root)
L=projects/thoda-waqt-hi/anim/S2/lean-smooth
LOCK=projects/thoda-waqt-hi/anim/RENDER.lock
.venv-parler/bin/python $L/compare.py || exit 1
for FPS in 24 30; do
  while [ -e $LOCK ]; do python3 -c "import time;time.sleep(10)"; done
  echo "s2lean v15 $FPS fps $$" > $LOCK
  .venv-parler/bin/python $L/build_slideshow_v15.py --fps $FPS; rm -f $LOCK
done
