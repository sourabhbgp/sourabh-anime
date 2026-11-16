# Scene 1 motion v2: stronger wind, his hair moving (report, 2026-11-16)

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S1-MOTION-3.md`, plus one change during the round: the final shot uses
`s1-recut/frames/S1-08b4q.png` (push plate) and `S1-08c4q.png` (final frame), his quiet-crying drawings on the
original S1-08b/c. S1-08b3 and S1-08c3 are no longer used.

Nothing is committed. Shots, timing and audio are unchanged. The only frame change is the final shot's two drawings,
which are swapped in the v2 builder only (`build_slideshow_vA.py` is not edited).

## Outputs

- `anim/S1/S1-motion-v2.mp4`: 24 fps, 952 frames, 39.67 s, final audio.
- `anim/S1/S1-motion-v2-30fps.mp4`: rendered natively at 30 fps.
- `watch.html`: new top section "Motion v2: stronger wind", with v1 below it.
- Code:
  - `motion/build_motion_v2.py`: the v1 builder with the v2 settings and the final-shot swap.
  - `motion/shots_v2.py`: doubled travel, his hair layers, the face features, Flutter2.
  - `motion/hair_vis_v2.py`: checks how visible his hair and the wind are, at full size and phone size.
  - `motion/layers.py`: two new settings, `TEMPO` and `SLANT`. Their defaults keep v1 and the pilot reproducible.
  - `motion/checks_v1.py`: now writes to the builder's own check folder.
- Check output:
  - `motion/work/v2/checks.json`, `motion/work/v2/hair-vis.json`;
  - `motion/work/v2/checks/`: changed-pixel maps, a phone sheet, and `hair-phone-shotNN.png` (calm | strong | changed,
    phone size).

## What changed

1. **The wind is twice as strong.** Travel is doubled for everything that moved in v1:
   - leaves, creepers and plants (`LEAF_AMP` 5.5 to 11);
   - her hair and skirt hem (shot 2) and her skirt (shot 5).

   The flutter runs 1.3x faster, the 'steady' row of the hair-wind table. Held drawings change every 2 frames
   instead of 3, so twice the travel still moves in small steps. The rain slants a bit more: dx/dy 0.10 + 0.08 x gust,
   was 0.07 + 0.06. Wind still blows to picture LEFT.
2. **His hair moves** in every shot where it is seen. It is a cut-out layer, as the hair-wind skill describes:
   - the person matte gives the outline;
   - roots are pinned at the crown;
   - the outer strands and tips move fully, the wet mass 30%;
   - the gap the hair leaves is filled from the picture's own pixels.

   The layer leans downwind only, and a travelling wave moves the outer strands. Shots that have it:
   - shot 2, at the gate (top only);
   - the close-ups: shots 3, 4, 6 and 11;
   - shot 7, the eye close-up (the wet strands above the brows);
   - the wides: shots 8 and 12 (all three fall drawings);
   - shot 13, the kneel;
   - shot 15, the final shot (both new drawings).

   His eyes, brows, nose, mouth and ears never move: the hair's weight is 0 on them plus a 12 px margin.
3. **Face boxes fixed.** The v1 face boxes on some plates sat on the fringe (S1-01, S1-02a, S1-06a) or off the head
   (S1-07b, S1-07c). v2 uses the real visible features (`shots_v2.FEATURES`) for both the face check and the rain
   keepout. Before the fix, rain fell on his mouth and chin in shots 2 to 6 (level about 50 in the new check). It is
   now 0 everywhere.

## Numbers (1080 frame; v1 in brackets)

| Shot | Leaves peak (max step) | Hair/hem peak | His hair: px changed in 0.5 s (phone size) | Picture changed in 0.5 s |
|---|---|---|---|---|
| 1 | 10.9 (2.6) [5.5] | | | 114,883 [77,392] |
| 2 | 11.0 (2.6) [5.4] | her hair 16.7 [8.2], hem 11.8 [5.7], his 4.4 | 1,028 (102) | 142,343 [97,760] |
| 3 | 18.5 (4.2) [9.0] | his 13.8 | 33,531 (3,450) | 50,938 [7,510] |
| 4 | 19.5 (4.6) [9.6] | his 18.1 [4.2] | 44,059 (4,708) | 69,445 [42,500] |
| 5 | 11.1 (2.6) [5.6] | skirt 11.9 [5.9] | | 195,411 [138,301] |
| 6 | 15.4 (3.7) [7.9] | his 14.6 | 50,125 (5,309) | 77,840 [15,324] |
| 7 | none | his 10.8 | 104,402 (11,485) | 109,428 [0] |
| 8 | 12.5 (2.9) [6.2] | his 7.9 | 1,247 (119) | 82,312 [56,434] |
| 9 | none | | | 0 [0] |
| 10 | 12.1 (2.9) [6.1] | | | 50,571 [35,541] |
| 11 | 12.7 (3.0) [6.3] | his 10.8 | 21,598 (2,275) | 55,068 [20,906] |
| 12 | 11.3 (2.6) [5.7] | his 8.9 | 5,998 (556) | 45,557 [26,061] |
| 13 | 13.3 (3.2) [6.6] | his 5.5 | 1,248 (122) | 101,759 [61,303] |
| 14 | none | | | 0 [0] |
| 15 | 15.0 (3.5) [7.4] | his 14.7 / 12.4 | 65,058 (6,186) | 105,027 [26,458] |

- **Largest step per drawing:** 4.6 px (leaves, shot 4). His hair: 1.9 px. All under the 7 px limit.
- **Shots past the skill's 30,000 'reads as wind' mark:** 13 of the 15 now pass. v1 had 7, plus 3 more between 20,000
  and 26,000. The two left are 9 and 14, the puddle and the hands, where nothing would move in wind.

## Checks (pass)

- **Faces:**
  - Changed pixels on his eyes, brows, nose, mouth and ears are 0 on the drawing on screen, in every shot.
  - The checker reports 382 (shot 12) and 4,674 (shot 15). Both come from inside-shot cross-fades: the incoming
    drawing's moving hair passes over the outgoing drawing's face box (07a to 07b, b4q to c4q). The visible face is
    untouched; this was confirmed with a red-marked frame at the end of the b4q-to-c4q cross-fade (34.17).
  - Rain on any face box is 0 in every shot, joins included.
- **Picture stability:** pixels changed outside the moving layers = 0 on every plate.
- **Frozen frames:** freezedetect finds no still stretch of 0.3 s or longer.
- **Ending:** zoom is 1.0 at 34.17, 1.0037 at 34.67 and 1.041 at 39.67. The camera-only change is about 2 grey levels a
  frame and never 0.
- **Full size, calm vs strong:** the hair was checked on S1-01, 02a, 03c, 06a, 07a/b/c, 07t, 05ta, 08b4q and 08c4q.
  - Two problems were found and fixed: a dark seam across the forehead where the hair region was cut, and a smeared
    side lock on S1-01.
  - Now there are no seams, holes or smears.

## Unsure / for Sourabh

1. **In the wides, his head is small** (about 40 px on a phone). In shots 2, 8 and 13 his hair moves 4 to 8 px. It
   reads only if you look at him. More travel there smeared the hair next to his face.
2. **The rain change is small** (the slant). The rain amount is unchanged.
3. **Close-ups:** the hair peaks at 14 to 18 px, about the skill's 'steady' row. 'Strong' (30 px) would move the wet
   mass visibly. That is the next step if he still cannot see it.
