# Scene 1 motion pilot: rain, light wind (report, 2026-11-16)

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S1-MOTION.md`. Base: version A FINAL, unchanged (`build_slideshow_vA.py` is
imported, not edited). Nothing committed.

## Outputs

- `anim/S1/S1-motion-pilot.mp4`: full version A (39.67 s, 24 fps, final audio) with shots 2, 4 and 13 in motion.
- Shot clips: `S1-motion-pilot-shot02-S1-01.mp4` (1.85 to 3.95), `S1-motion-pilot-shot04-S1-03cd.mp4` (6.18 to 9.85),
  `S1-motion-pilot-shot13-S1-07t.mp4` (24.40 to 29.50).
- `watch.html`: new top section "Motion pilot: rain, light wind" (page re-read first; the old sections are unchanged).
- Code in `anim/S1/motion/`: `layers.py` (the weather system), `shots.py` (per-plate settings),
  `build_motion_pilot.py` (render, `--still T`, `--checks`), `checks.py`, `README.md`. Check output in `work/checks/`
  and `work/checks.json`.

## What moves, per pilot shot

1. **Shot 2, S1-01 (over her shoulder, him at his gate):**
   - Rain falls in 3 depths, slanting left to right with the gust. The far layer is behind both of them, the mid layer
     is behind her, and a few soft near streaks are in front.
   - Rain rings and small splashes cover the wet road. None land on the dry patch under her umbrella, on her or on him.
   - Drips form on 7 umbrella rim points, swell, let go and fall, then land with a small ring. One lets go at 2.20,
     just after the shot is fully in (2.15).
   - Her hair tips drift right, up to 6.6 px at the peak; the roots are pinned at the crown. Her skirt hem drifts right
     up to 4.7 px; it is pinned at the waist and held still beside her legs. Both are held drawings, one every 3 frames.
   - His hair stays still.
2. **Shot 4, S1-03c/d (his close-up, his line):**
   - The far and mid rain fall behind him; a few soft near streaks pass in front. No rain ever touches his face.
   - Drips form and fall from 5 hair-tip points, 1 right-side hair point and his chin. The chin drop lets go at 6.62,
     just after the shot is fully in (6.52). No drip falls during the c to d swap (8.62 to 8.78).
   - Only his outer wet hair tips stir, up to 4.0 px. The fringe over his forehead and eyes does not move.
   - Rain rings show on the lane behind him.
   - No blink: the plate has no closed-eye drawing. A blink needs a new drawing, which I did not make.
3. **Shot 13, S1-07t (top view, him kneeling):**
   - Rain falls away from the high camera, as short streaks running toward the nadir below the frame.
   - Rain rings and splashes spread across the whole road (perspective-squashed ellipses), never on him or on the
     pavement.
   - On the knee splash (24.57), ring sets spread from both knees, with a second smaller pair at 24.92. After that,
     small ripples keep coming from beside his knees about every 0.32 s (drips off him into the water).

## How it is built (one system for the whole scene)

- **One clock:** every layer is a pure function of scene time. Rain particles depend only on time, so the rain never
  restarts at a join. A join only blends each shot's light, mattes and keepouts.
- **Wind:** a light breeze from picture left to right with slow eased gusts (swells of 3.7 to 11.9 s; strength 0.12 to
  0.90, never calm, never a storm). Hair answers 0.15 s after the air, smoothed. Hair and cloth always lean downwind,
  never back.
- **Rain:** 3 layers:
  - far: 420 streaks, 1 px
  - mid: 150 streaks, 2 px
  - near: 16 soft streaks, 4 px, blurred

  Streak length is the speed times a 200-degree shutter, which gives the motion blur. Each streak is tinted by a light
  map blurred from the plate itself, so it is warm near the porch lamp and cool blue elsewhere.
- **Hair and hem:** the hair-wind method:
  - The layer is cut out and composited over a fill.
  - The roots are pinned and a slow wave travels downwind, lagging from root to tip.
  - Pixels that do not move keep the exact drawn plate.

  His hair uses a thin warp band at the hair edge (soaked hair), cut off within 22 px of the hair, so the lamp-lit
  wall does not move.
- **Faces:** every face has a keepout (an ellipse plus the eye, brow, nose and mouth boxes grown by 30 px). Nothing
  draws there: no rain, warp or drips.

## Checks (all pass)

| Check | Shot 2 | Shot 4 | Shot 13 |
|---|---|---|---|
| Changed pixels on eyes, brows, nose, mouth (every 2nd frame) | 0 | 0 | 0 (no face visible) |
| Rain level on eyes and mouth | 0 | 0 | 0 |
| Hair/hem tip travel per drawing, max (limit 7 px) | hair 0.83, hem 0.73 | 0.47 | none |
| Peak tip travel (1080 frame) | hair 6.6, hem 4.7 | 4.0 | none |

- **Rain clock:** the same particles appear at the same time whatever is asked in between. The mean change from one
  frame to the next stays even (0.0017 to 0.0019), so there is no jump.
- **Unchanged shots:** frames at 1.0, 5.0, 15.0 and 30.5 s are identical to version A.
- **Movement after each join:** a drip at 2.20 (shot 2), a drip at 6.62 (shot 4) and the knee ripples at 24.57
  (shot 13). The rain moves on every frame too.
- **Visibility:** two of her hair drawings within shot 2 differ by about 116,000 pixels on screen. The hair-wind
  skill says 30,000 to 40,000 already reads as wind, so the sway shows.
- **Full-size inspection:** a calm and a peak drawing compared at full size, plus a phone-size sheet in
  `work/checks/phone-sheet.png`. Two artifacts were found and fixed before the render:
  - dark specks in the hem where flower shading fell out of the mask (fixed with solid masks and hole fill);
  - the lamp-lit wall and leaves moving next to his hair (fixed by limiting the warp to the hair outline).

## Unsure / for Sourabh

1. **S1-01 wind direction conflict:** the plate draws her hair and skirt blown to picture LEFT, but `DETAILS.md` (and
   this brief) say the wind blows to the RIGHT. As briefed, the layer adds a small rightward sway on top, which can
   read as the hair settling back. Options:
   - accept it;
   - redraw S1-01 with the hair and hem drifting right;
   - flip the wind for this one shot (this breaks the scene's single wind direction).
2. **Rain density:** it is deliberately light and shows mostly against lit areas and the sky. If he wants it to read
   more on the phone, the far and mid alpha can rise about 30%.
3. **Pilot only:** the rain is on shots 2, 4 and 13 only, so it fades in and out at their joins, and shot 3 between 2
   and 4 has none. After approval every shot gets settings in `shots.py`, and the rain then runs unbroken through
   every join.
4. **His hair (4 px) is subtle by design** (soaked hair, "barely stirring"). It could go to about 6 px if it reads as
   still.
5. **No blink in S1-03c/d:** a blink needs a closed-eye drawing of that plate.
6. **Render time:** about 0.3 s per frame for a pilot shot. The full pilot took about 10 minutes on the Mac.
