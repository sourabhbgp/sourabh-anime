#!/bin/zsh
# Step 4: save the live scene to the .blend, render the hero frames headless (transparent film),
# then composite over the still plate (step 5).
# Usage: tools/cutout/04_render.sh [walk_v1] [frames per drawing for the strip: 2 | 3] [plate file: plate.png | plate_v2b.png]
set -e
FINAL=/Users/sourabh/Desktop/sourabh-anime/projects/youtube-01-intro/final
VER=${1:-walk_v1}
DSTEP=${2:-2}
PLATE=${3:-plate.png}
BLEND=$FINAL/art/wip/cutout/blend/walk_cutout.blend
OUT=$FINAL/art/wip/cutout/render/$VER
mkdir -p $OUT
python3 /Users/sourabh/Desktop/blender-experiments/tools/bl.py -c "
import bpy
bpy.ops.wm.save_as_mainfile(filepath='$BLEND', copy=True, relative_remap=True)
print('saved')"
rm -f $OUT/hero_*.png(N)
/Applications/Blender.app/Contents/MacOS/Blender -b $BLEND -S WalkCutout -o $OUT/hero_#### -F PNG -a > $OUT/render.log 2>&1
ls $OUT/hero_*.png | wc -l
/Users/sourabh/Desktop/blender-experiments/.venv/bin/python $FINAL/tools/cutout/05_composite.py $VER $DSTEP $PLATE
