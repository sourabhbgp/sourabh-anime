#!/bin/sh
# render.sh <cut folder under video/s1-prod> <CUT id>: one render at a time across all builders (shared lock), 1 worker.
# Then dumps every frame to prod/cuts/<CUT>/fr/ for the frame-by-frame check.
cd "$(dirname "$0")/../.." || exit 1
D=video/s1-prod/$1; OUT=$(pwd)/render/cuts/$2.mp4
until mkdir /tmp/s1-render.lock 2>/dev/null; do sleep 5; done
(cd $D && npx --yes hyperframes@0.9.20 render --fps 24 --quality high --workers 1 --output "$OUT" . > render.log 2>&1); rc=$?
rmdir /tmp/s1-render.lock
[ $rc -ne 0 ] && { tail -20 $D/render.log; exit $rc; }
FR=prod/cuts/$2/fr; rm -rf $FR; mkdir -p $FR
ffmpeg -v error -i "$OUT" $FR/%04d.png
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,nb_frames,duration -of csv=p=0 "$OUT"
