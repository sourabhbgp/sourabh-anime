# S7 kitchen shoulder polish (worker shoulder, 2026-11-18): NOT BETTER. Keep v5 / gif2 as is.
Measured (steady.py `measure`, shoulder cap vs D07, translation ECC, track.json "before"): the cap leans
x -12 > -5 > 0 > 0 > +5 > +5 > -1 > -10 > -6 px (D03..D16) and bobs y +3 > -3 > -4 > 0 > -1 > -2 > -1 > +4.5 > +2 px.
The bob (D03>D04, D05>D07, D11>D14) and the cap changing shape/angle per drawing are what read as "shoulder moves".
Tried (no retiming, same 86 frames): rigid shift (no rotation/warp) of his part of each drawing so the cap has no bob
and half the lean (D03..D11; D14/D16 not shifted, potato on the lips). Numbers worked (bob < 1 px), picture failed:
1) whole drawing layer shifted: her ladle doubles (f246, f250), the tap handle doubles, a halo on his back.
2) only his body pixels shifted, gap filled with the clean room: the jacket tears (room cracks) where the drawing's
   matte meets P1's own torso, ladle still doubles in f250. See zoom-ab.png (left gif2, right attempt 2).
Why: each frame is P1 + a matte of the drawing; his torso is half P1, half drawing, so any move of the drawn half
breaks the join (same root as no-part-warps and the stopped shoulder.py / variant_b.py in gif2/AB-COMPARE.md).
Real fix (not done, needs Codex art): redraw D03, D04, D05 (then D14) as in-place edits of D07 with the shoulder
"exactly as image 2", only the arm changed; then rebuild gif2 with the same CHART (timing unchanged).
Code kept as the record: steady.py (measure + attempt), track.json.
