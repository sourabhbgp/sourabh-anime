#!/bin/zsh
# side_v7 step 6 (from 06_render.sh): save the live SideWalk scene to blend/side_walk.blend, render the hero headless (transparent film,
# ones), then composite (step 7). Usage (from lab/blender-walk/): tools/56_render_v7.sh side_v7
set -e
LAB=/Users/sourabh/Desktop/sourabh-anime/lab/blender-walk
VER=${1:-side_v7}
OUT=$LAB/render/$VER
mkdir -p $OUT/hero
python3 /Users/sourabh/Desktop/blender-experiments/tools/bl.py -c "
import bpy
bpy.ops.wm.save_as_mainfile(filepath='$LAB/blend/side_walk.blend', copy=True, relative_remap=True)
print('saved')"
rm -f $OUT/hero/h_*.png(N)
/Applications/Blender.app/Contents/MacOS/Blender -b $LAB/blend/side_walk.blend -S SideWalk -o $OUT/hero/h_#### -F PNG -a > $OUT/render.log 2>&1
ls $OUT/hero/h_*.png | wc -l
/Users/sourabh/Desktop/blender-experiments/.venv/bin/python $LAB/tools/55_composite_v7.py $VER
