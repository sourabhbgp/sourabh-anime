#!/bin/bash
# r14o: render every changed range (r14m numbers), each inside the shared heavy lock
set -e
cd /Users/sourabh/Desktop/sourabh-anime
L=projects/reel14-darwaza/video/r14o/locked.sh; O=projects/reel14-darwaza/video/r14o/work/R
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o9.py $O/s9 2406 2555 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o9.py $O/s9 2585 2629 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o9.py $O/s9 2698 2732 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o.py $O/s10 3010 3039 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o.py $O/s10 3170 3275 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o.py $O/s10 3504 3528 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o.py $O/s10 3572 3741 --fix
$L /Users/sourabh/Desktop/sourabh-anime/.venv-parler/bin/python projects/reel14-darwaza/video/r14o/build/render_o.py $O/s10 4081 4231 --fix
echo ALLDONE
