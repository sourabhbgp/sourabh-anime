# S1-39 (POV, morning: he goes on). Start 2026-11-14 00:03, end 00:20 (about 17 min)
`render/cuts/S1-39.mp4`, project `video/s1-prod/s1-39/`, build `prod/cuts/S1-39/build.py --render` (assets in `assets/`).

## Images: 4 Codex (card 2, brief about 6). `codex-images.jsonl`, quota 13%
| # | Image | Used |
|---|---|---|
| 1 | `key-raw.png`: the back key, transparent cut-out (sheet back view + S1-34 drawing as refs) | ref for 3 and 4 |
| 2 | `guide-raw.png`: 4x4 in-place back walk guide | pose ref (`guide-picked.png` = cells 1,3,..15) |
| 3 | `cycle-raw.png`: 4x2 sheet, 8 whole-figure drawings, cells pre-filled with the key (`cycle-template.png`) | cells 3,1,4,5,6,7 (left leg swing) |
| 4 | `right-raw.png`: 2x2 sheet of the right leg swing, cells pre-filled with cell 3, legs guided by the left-leg drawings MIRRORED (legs-only crops, so no wrong-side gamchha uploaded: `right-guide.png`) | all 4 |
Over the card's 2 because sheet 3 gave a full left-leg swing but only one right-leg drawing (the model ignored the asked cell order).

## Method (S1-34 round 4 A, as asked)
- Focus: his far walk away, legs alternating while he shrinks into the mist.
- 10 whole-figure drawings, one cycle of 2 steps, held 3 f each (15 f per step, about 4.8 steps; card 16 f / 4.5). No legs
  pasted under a frozen body: every drawing is the whole figure. Registered on the upper body: scale 1.000 (one 0.9975),
  shift under 1 px (two right-column cells moved 32 px into place). Head width 54 to 57 px (cell px) on all 10: constant.
- Position and size on ONES every frame: ground point slides, scale 1.00 to 0.67 about it, even walking speed in the
  world (1/height linear). No foreground grass, no cutout glide, no shadow inside the matte.
- Tone code: less colour, cooler, 16% haze (backlit, no rim). Veil: the figure's own silhouette in haze colour over HIS
  layer only, 0% at f0 to 50% at f71. Faint contact shadow (multiply) rides with him. Two far birds (code, 2 wing
  states on threes) cross the top-right sky. Push 1.00 to 1.05 linear, centred, flat plate.
- Tyre and wheel layer of S1-34 NOT reused: from behind the wheels are edge-on (no spokes to turn).

## Card deviations
- Path x moved onto the lane: feet (705, 647) to (675, 578) (card 745 / 690). At 745 he walked on the haystack verge; at
  the lane middle (655) his head sat on the padlock for half the cut. Heights 200 to 134 px as the card.
- Planted foot: NOT held to 2 px. The drawings' planted foot travels unevenly (sole y in cell px 452, 453, 467, 461, 464,
  464, then 485 at the change to the right swing), so at 1:1 the planted foot creeps a few px inside a hold and makes one
  hop of about 9 master px per cycle (f15 to f18, f45 to f48). Average drawn stride (27 cell px) matches the path (32 cell
  px per step). Same kind of small slip as S1-34 r4. If it reads as skating, the card fallback (key alone + bob) costs 0 images.

## Gate (`cutcheck.txt`): 14 PASS, 2 FAIL (picture wins on both)
- matte: holes 135 to 619 = the gaps between the rear stays, carrier and spokes (known-wrong, same as S1-34 all rounds).
- planned swaps: the leg change of a 200 to 134 px figure under the growing veil is under the gate's floor (0 to 59 px
  changed vs floor 40). The swaps are visible at 1:1 (`chk/early.jpg`, `chk/late.jpg`, made on the first render with the card path; same drawings and timing).
- registration 0.0 to 0.7 px, centroid under 0.02, tone step under 1, held slide none, plate outside mattes 0 px.

## Eye check (10 questions; `chk/f00.jpg`, `chk/f71.jpg`, `chk/strip.jpg`, `chk/early.jpg`, `chk/late.jpg`)
1 pass (sheet man from behind, short grey-black hair, check gamchha). 2 pass (back to us, walking to the padlocked house,
left of centre, never looks back; gamchha picture left, bicycle picture right, large can on the carrier at hip height,
small can hidden). 3 pass (plate, lota, mat as painted). 4 n/a. 5 pass (no second person, no sway, no smoke). 6 pass.
7 pass (right hand on the grip every frame; left forearm hidden in front of him). 8 pass (soles on the lane line, faint
shadow; the foot creep above). 9 pass (one head size, no ghost at swaps). 10 pass (plate outside mattes 0 px).
No independent checker run (brief).
