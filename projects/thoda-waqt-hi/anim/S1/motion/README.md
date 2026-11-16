# Scene 1 motion layers (pilot, 2026-11-16)

Brief: `../../../ANIM-BRIEF-S1-MOTION.md`. Base: version A unchanged (`../build_slideshow_vA.py` is imported, not edited).

- `layers.py`: the one weather system on the scene clock: wind gusts, 3-depth rain, ground rings and splashes, drips,
  hair/cloth cut-out layers (pinned roots, downwind travelling wave, held drawings every 3 frames).
- `shots.py`: per-plate settings (mattes, face keepouts, wet ground, drip points, hair and hem masks, rain geometry).
  Pilot plates: S1-01, S1-03c, S1-03d, S1-07t. Add a plate here to give another shot the same system.
- `build_motion_pilot.py`: renders `../S1-motion-pilot.mp4` (version A with shots 2, 4, 13 in motion) and the three
  shot clips; `--still T`, `--checks` (writes `work/checks/` and `work/checks.json`). Run with `.venv-parler`.
- `checks.py`: changed-pixel map (faces must not change), tip travel per drawing, rain on eyes/mouth, rain clock.

Known for the rollout: S1-01 is DRAWN with her hair and skirt blown to picture LEFT while DETAILS.md says the wind
blows to the RIGHT; the layer only adds a small rightward sway on top of the drawing. In the pilot the rain fades with
its three shots at their joins; once every shot has settings the rain runs unbroken.

## v1 rollout (2026-11-16): every shot

Brief: `../../../ANIM-BRIEF-S1-MOTION-2.md`. Report: `REPORT-v1.md`.

- `build_motion_v1.py`: all 15 shots; renders `../S1-motion-v1.mp4` (`--fps 30` for the 30 fps copy, `--jobs N`
  parallel chunks), `--still T`, `--checks` (`checks_v1.py`, writes `work/v1/checks/` and `work/v1/checks.json`).
- Wind now blows toward picture LEFT (`layers.WIND = -1`) with a steady floor (`layers.GUST_FLOOR = 0.40`); the pilot
  builder pins its own settings (`WIND = 1`, no floor) so it still reproduces the pilot.
- Foliage: `layers.Leaves`, one cut-out layer per plate from leaf-coloured pixels inside hand-set ROIs (`shots.V1`,
  `shots.V1_PILOT_LEAVES`), never on people (anime-seg mattes), lamps or the mossy wall base (`excl`).
- People mattes: `shots.seg` runs `seg_people.py` (skytnt anime-seg, local) on demand and caches per drawing in
  `work/seg/<plate>-<hash>.png`, so a swapped drawing gets its own matte.
- The ending creep lives in version A's build (`../build_slideshow_vA.py`, `CREEP`, `box_for`); the final shot uses
  `s1-recut/frames/S1-08b3.png` and `S1-08c3.png`.

## v2 (2026-11-16): stronger wind, his hair

Brief: `../../../ANIM-BRIEF-S1-MOTION-3.md`. Report: `REPORT-v2.md`.

- `build_motion_v2.py`: v1's builder with travel x2 (`shots_v2.GAIN`), `layers.TEMPO = 1.3`, `layers.HOLD = 2`,
  `layers.SLANT = (0.10, 0.08)`; the final shot uses `s1-recut/frames/S1-08b4q.png` and `S1-08c4q.png` (swapped in the
  builder; version A is untouched). Renders `../S1-motion-v2.mp4` (`--fps 30`), `--still T`, `--checks` (work/v2).
- `shots_v2.py`: his hair per plate (`HIS_HAIR`: rough region, crown root, travel, ear exclusions) and the real face
  features (`FEATURES`, used for the hair keepout, the rain keepout and the checks). `Flutter2` keeps the leaves'
  motion next to the hair and leaves unmoved pixels exactly as drawn.
- `hair_vis_v2.py`: his hair and the whole wind, changed pixels in 0.5 s at full and phone size (work/v2/hair-vis.json).
