# Art map (reel two)

`video/assets/img/` is derived and not in git. Rebuild it from the grids here:

```bash
A=projects/everyday-ai-ac-16-hi/media/art; py=.venv-parler/bin/python
crop() { $py scripts/crop_grid.py $A/$1 $A $2 $3 $4 $5; }
crop grid01.png p01 p02 p03 p04;  crop grid02.png p05 xx p07 xx;   crop grid03.png p09 xx p11 xx
crop grid04.png xx xx xx xx;      crop grid05.png xx xx xx p20;    crop grid06.png xx p22 xx xx
crop grid07.png p25 p26 p27 p28;  crop grid08.png xx xx xx p32;    crop grid09.png xx xx xx p36
crop grid10.png p37 xx xx xx;     crop grid11.png p06 p08 p10 p12; crop grid12.png p13 p14 p15 p16
crop grid13.png p17 p18 p19 p21;  crop grid14.png p23 p24 p38 p39; crop grid15.png p33 p34 p35 p41
crop grid16.png p07 p29 p30 p31   # grid16 replaces the p07 from grid02 (half-frame rule)
# p40 (Papa at the gate) is a single image, kept already upscaled as media/art/p40.png: copy it straight to video/assets/img/
$py scripts/crop_grid.py $A/00-location-sheet.png $A loc-room loc-door loc-lane loc-house
rm -f $A/xx.png
scripts/upscale_art.sh $(ls $A/p??.png | grep -v p40) $A/loc-*.png   # writes *-hd.png (Real-ESRGAN, ~/tools/realesrgan)
for f in $A/*-hd.png; do cp $f projects/everyday-ai-ac-16-hi/video/assets/img/$(basename $f -hd.png).png; done
```

Grids 02 to 10 were partly superseded by grids 11 to 16 (Sourabh's half-frame rule): only the
panels named above are used. `xx` slots are panels that were redrawn later.
