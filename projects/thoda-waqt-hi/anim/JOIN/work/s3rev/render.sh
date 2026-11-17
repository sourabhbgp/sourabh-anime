#!/bin/zsh
cd /Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/anim
P=/Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python
L=JOIN/work/s3rev
while [ -e RENDER.lock ]; do sleep 20; done
echo "s3rev S3 v5f + S1-S5 qafix join $(date +%H:%M)" > RENDER.lock
trap "rm -f RENDER.lock" EXIT
set -e
(cd S3 && $P build_slideshow_v5f.py --fps 24 > ../$L/s3-24.log 2>&1 && $P build_slideshow_v5f.py --fps 30 > ../$L/s3-30.log 2>&1)
(cd JOIN && JOIN_SUFFIX=-qafix $P join_s1_s5.py --fps 24 > work/s3rev/j5-24.log 2>&1 && JOIN_SUFFIX=-qafix $P join_s1_s5.py --fps 30 > work/s3rev/j5-30.log 2>&1)
(cd JOIN && JOIN_SUFFIX=-qafix $P qa_join_s1_s5.py --fps 24 > work/s3rev/qa5-24.log 2>&1; JOIN_SUFFIX=-qafix $P qa_join_s1_s5.py --fps 30 > work/s3rev/qa5-30.log 2>&1) || true
rm -f RENDER.lock
echo ALLDONE
