# Art map (fridge remake, "kuch bhi ki saza")

`video/assets/img/` and every `*-hd.png` are derived and not in git. Rebuild them from the grids here
(art chat: brand/characters/README.md):

```bash
A=projects/everyday-ai-fridge-dinner-v2-hi/media/art; V=projects/everyday-ai-fridge-dinner-v2-hi/video; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/00-kitchen-sheet.png $A loc-kitchen loc-dining p13b loc-fridge
$py scripts/crop_grid.py $A/grid01.png $A p01 p02 p03 p06
$py scripts/crop_grid.py $A/grid02.png $A p04 p05 p07 p08
$py scripts/crop_grid.py $A/grid03.png $A p09 p10 p11 p13
$py scripts/crop_grid.py $A/grid04.png $A p12 p14 p15 p16
$py scripts/crop_grid.py $A/grid05.png $A q01 q02 q03 q04   # new opening (v3): tired, exasperated, Beta shrug, writing the note
scripts/upscale_art.sh $A/p??.png $A/p13b.png $A/q0?.png $A/loc-*.png        # writes *-hd.png (1440 wide)
for f in $A/*-hd.png; do cp $f $V/assets/img/$(basename $f -hd.png).png; done
cp $A/01-fridge.png $V/assets/img/fridge-photo.png                  # the photo sent in the real run
```

## Talking mouths (lip flap)

One ChatGPT 2x2 mouth grid per talking panel in `mouths/<panel>/grid.png`; `box.json` holds the face
box (panel pixels of the -hd panel) and the mouth centre. Rebuild:

```bash
M=$A/mouths
for p in p03 p04 p05 p06 p08 p12 p13 p13b p15 q01 q02 q04; do
  read x y s <<< $(python3 -c "import json;print(*json.load(open('$M/$p/box.json'))['box'])")
  read mx my <<< $(python3 -c "import json;print(*json.load(open('$M/$p/box.json'))['mouth'])")
  $py scripts/align_mouths.py crop $A/$p-hd.png $x $y $s $M/$p
  $py scripts/align_mouths.py cut $M/$p $M/$p/grid.png $mx $my
  mkdir -p $V/assets/img/mouths/$p && cp $M/$p/mouth?.png $V/assets/img/mouths/$p/
done
```
Mouth states per beat: `scripts/lipflap.py media/voice/<beat>.wav` into `video/assets/data/mouths/`
(03-kuch-bhi uses `--cap 0 0.95 1`: the hum stays nearly closed). Positions: `video/LIPFLAP.md`.
