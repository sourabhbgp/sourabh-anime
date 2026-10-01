# Art map (Mummy ka birthday, part 1)

Art chat for this reel (fresh chat, brand/characters/README.md): https://chatgpt.com/c/6abe9f07-c184-83ee-9edd-8ec03d343660
References uploaded first: brand/characters/mummy-beta-sheet.png, home-location-sheet.png. Sheets made here and
copied to brand/characters/ for reuse: 00-sh1-mummy-saree.png (mummy-saree-sheet.png), 00-sh2-night-locations.png
(home-night-sheet.png). Prompts: storyboard.md, section 1 (ART LIST).

`video/assets/img/` and every `*-hd.png` are derived and not in git. Rebuild:

```bash
A=projects/everyday-ai-mummy-birthday-hi/media/art; py=.venv-parler/bin/python
$py scripts/crop_grid.py $A/00-sh3-props.png $A p09 sh3-ref p14 p22
$py scripts/crop_grid.py $A/00-sh2-night-locations.png $A loc-hall loc-hall-rev loc-bed loc-bed-dark
$py scripts/crop_grid.py $A/grid01.png $A p01 p03 p04 p06
$py scripts/crop_grid.py $A/grid02.png $A p02 p05 p10 p11
$py scripts/crop_grid.py $A/grid03.png $A p07 p08 p28 p29
$py scripts/crop_grid.py $A/grid04.png $A p12 p13 p15 p16
$py scripts/crop_grid.py $A/grid05.png $A p17 p18 p19 p20
$py scripts/crop_grid.py $A/grid06.png $A p21 p23 p24 p25
$py scripts/crop_grid.py $A/grid07.png $A p26 p27 p31 p32
scripts/upscale_art.sh $A/p??.png $A/loc-*.png
```

Notes from the contact sheet: p19 (crooked fold) already shows the pink paper on the front; p25's tiny scribble is
covered by an overlay; p02 and p05 faces are small for lip flap (see mouths/).
