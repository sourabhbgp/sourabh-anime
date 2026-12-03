# v5 cuts (agent v5-cuts), Part 1 (2026-11-28)

Build: `HAIR=v4 CUT=v5 OUT=<dir> .venv-parler/bin/python final/build.py` (OUT keeps `final/render` and `timing.json` untouched;
`OPEN5=1` switches the opening to `open/frames5` for Part 2). Without `CUT=v5` the v4 build is unchanged.
Betrayal pickup + set-down reframes: `v5/build_betrayal5.py` (HAIR=v4, writes `v5/betrayal-frames/`, frames of shots A and C only).
Proof: `look/joins.jpg` (every frame of 198-205, 244-251, 252-255), `look/safe.jpg` (y 1500 red, y 250 blue). Part 1 render: `render-part1/`.

- **02 to 03W (200-208):** hard cut at 200 (no dissolve). A matched brush is impossible: it would need the wide window to run 470 src px past the bottom of the image. No frame shows two brushes.
- **03W (200-248):** source padded with plain counter at the bottom; slow push z 1.00 to 1.10 with the brush head above y 1500 until frame ~242, then an accelerating push (frames 241-247) to the close's head size and place (eye line matched to 03c frame 0).
- **03W to 03c (248-252):** the wide holds the matched framing and dissolves 4 frames (alpha 1/5..4/5) into the close; heads and eyes line up, no double head. Cost: during the final snap-in push (about frames 243-251) the brush head leaves the safe zone downward; it is moving and fading.
- **03c (253-272):** crop raised (y0 100 to 150), brush head above y 1500 the whole shot.
- **Pickup (272-320) and set-down (392-428):** the old crop was clamped to the bottom of the image with the brush at y 1600-1800. Window moved up 250 px (counter extended with a plain wood smear). Brush head above 1500 throughout; the hand and handle touch the line at 285-319. Cost: the barber's forehead and eyes are cropped more at the top of the pickup (his eyes still show from ~290).
- Pickup smile unchanged. Timing unchanged: grip 282, strokes 330/346/362, set-down 401. `final/timing.json` has no diff.
