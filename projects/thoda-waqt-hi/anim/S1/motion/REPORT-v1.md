# Scene 1 motion v1: rain everywhere, visible breeze (report, 2026-11-16)

Brief: `projects/thoda-waqt-hi/ANIM-BRIEF-S1-MOTION-2.md`, plus three notes from Sourabh during the round:

1. Never hold a still picture at the end.
2. The final frame is S1-08c3.
3. The push plate is S1-08b3.

Nothing is committed. Frames, shots, timing and audio are unchanged, except the ending Sourabh asked for.

## Outputs

- `anim/S1/S1-motion-v1.mp4`: 24 fps, 952 frames, 39.67 s, final audio.
- `anim/S1/S1-motion-v1-30fps.mp4`: 30 fps, 1190 frames, rendered natively at 30 fps (not converted from the 24 fps file).
- `watch.html`: new top section "Motion v1: rain everywhere, visible breeze", with a per-shot table. The pilot section
  is kept below it.
- Code:
  - `motion/build_motion_v1.py`
  - `motion/checks_v1.py`
  - `motion/seg_people.py`
  - `motion/shots.py` (V1 table)
  - `motion/layers.py` (Leaves, wind toward the left, steady gust floor)
  - `motion/README.md`
- Check output: `motion/work/v1/checks.json` and `motion/work/v1/checks/` (a changed-pixel map per shot and a phone
  sheet).

## What changed

1. **Rain in every frame, on one clock.** Every shot has the pilot's light rain in 3 depths, rings and splashes on
   wet ground, and drips.
   - The rain stays behind people. Each plate's people matte comes from anime-seg (local and free), plus her umbrella
     and jacket where they are near the camera.
   - Every particle is a function of scene time only, so the rain never fades or restarts at a join. It keeps falling
     after the cut, to the last frame.
   - The lowest rain level in any shot is the hands close-up (shot 14), where he fills the frame. It has more near
     drops so the rain still reads.
2. **The wind is visible.** The breeze blows toward picture LEFT for the whole scene, with a steady floor so it never
   drops to calm.
   - Leaves, creepers, potted plants and flowering bushes are cut-out layers:
     - The edge leaves and small clusters lean downwind and flutter, each cluster with its own phase.
     - The inner mass stays pinned.
     - The background behind them is filled from the picture's own pixels.
     - They are held drawings, a new drawing every 3 frames.
   - Excluded on purpose:
     - the lamps;
     - the moss at the wall base (the first pass moved the wall coping);
     - the reflections in the puddle;
     - dense, dark foliage tangled with the background.
   - Her hair and skirt hem (shot 2) and her skirt (shot 5) move on the same gust. His soaked hair barely moves (shot
     4 only, as in the pilot).
3. **The ending never holds still** (`build_slideshow_vA.py`, the new default; `--hold-end` gives the old ending).
   - The last push slows into a 0.75%-a-second creep instead of landing.
   - S1-08c3 is the full plate at 34.17, zoom 1.0037 at the cut (34.67), and 1.041 at 39.67.
   - Camera-only change between frames at 34.5, 36.0 and 39.6: about 2.0 grey levels a frame. It is never zero.
4. **Final shot drawings.** S1-08b3 is the push plate and S1-08c3 is the final frame (`s1-recut/frames/`). Their
   mattes and face keepouts are rebuilt for the new drawings.

## What moves, per shot (peak tip travel on the 1080 frame; largest step per drawing in brackets, limit 7 px)

| Shot | Plates | Moves | Leaves | Hair/hem |
|---|---|---|---|---|
| 1 | S1-00w | tree canopy at the top, trees and flowering tree on the right, house plants, kerb grass | 5.5 (1.5) | none |
| 2 | S1-01 | her hair and hem drift left; tree, creeper, potted plant, bush behind the wall; umbrella drips | 5.4 (1.5) | hair 8.2 (1.1), hem 5.7 (0.9) |
| 3 | S1-02a | creeper at the top, plant on the left, lit bush behind the gate, vine by the window; umbrella-rim drips | 9.0 (2.4) | none |
| 4 | S1-03c/d | the pilot (hair tips, drips, rings) plus the creeper and the bush on the right | 9.6 (2.7) | 4.2 (0.5) |
| 5 | S1-03ha | her skirt hem (pinned at the waist); bushes behind; 2 drips from his fingertips | 5.6 (1.5) | 5.9 (0.9) |
| 6 | S1-04sa/sb | creeper, plants left and right, vine by the window; umbrella-rim drips | 7.9 (2.1) | none |
| 7 | S1-04ea/en | near drops in front of the lens (off his eyes and brows); drops swell at his hair tips and let go | none in frame | none |
| 8 | S1-05ta | creeper on the house, flower bed on the wall, potted plants; rings (none under her umbrella) | 6.2 (1.7) | none |
| 9 | S1-05ja/jb | rain and rings across the puddle; the reflected plants stay still | none | none |
| 10 | S1-05pb/pc | tree leaves at the top, flowering trees, bushes; a fingertip drip lets go at 20.48 (the drip sound) | 6.1 (1.7) | none |
| 11 | S1-06a/b | creeper, the tree on the right, flower bushes behind the wall | 6.3 (1.7) | none |
| 12 | S1-07a/b/c | tree canopy, creeper over the porch, bush on the wall | 5.7 (1.5) | none |
| 13 | S1-07t | the pilot (rain from above, rings, knee ripples) plus the creeper, potted plants and flower bed | 6.6 (1.8) | none |
| 14 | S1-08ga/gb | rain, extra near drops, rings; nothing in frame that wind would move | none | none |
| 15 | S1-08b3/c3 | potted plant, flowering bush; the camera creeps to the last frame | 7.4 (2.0) | none |

## Checks (pass)

- **Faces:**
  - Rain level on any eyes, brows, nose or mouth box is 0 on every 2nd frame, joins included. Every visible shot's
    rain is counted. Two leaks were found and fixed:
    - at joins: the outgoing shot's rain lay on the incoming face;
    - inside a shot: one drawing's rain lay on the other drawing's face while the two cross-fade.
  - Changed pixels on the person inside face boxes are 0 in 14 shots. Shot 12 has 20 px: the vine beside his bowed
    head, where the person matte's edge is soft. His hair hides his face there.
  - In joins, the other shot's own picture (its leaves, rings and drips) mixes over a face at partial weight, as in
    version A's mix. These are listed apart in `checks.json`.
- **Picture stability:** pixels changed outside the leaf, hair and hem layers = 0 on every plate. The house, wall,
  gate, lamps and people do not move.
- **Visibility:** screen pixels that differ between two drawings 0.5 s apart:

  | Shots | Changed pixels | Note |
  |---|---|---|
  | 1, 2, 4, 5, 8, 10, 13 | 35,000 to 138,000 | the skill says 30,000+ reads as wind |
  | 11, 12, 15 | 21,000 to 26,000 | |
  | 6 | 15,000 | weaker |
  | 3 | 7,500 | weaker |
  | 7, 9, 14 | 0 | nothing in frame that wind would move |

  Shots 3 and 6 are face close-ups. Their leaves are soft-focus edges, so they got a looser leaf test and 1.4 to 1.7x
  travel.
- **Every drawing at full size** (skirt hem, creeper, canopy, potted plants): no seams, holes or smears.
- **Frozen frames:** freezedetect finds no still stretch of 0.3 s or longer in either file.
- **Unchanged since the pilot:** the rain amount and shutter.

## Unsure / for Sourabh

1. **Weakest wind:** shots 3 and 6. They are his close-ups, with only blurred leaves at the frame edges. Raising it
   further means bigger travel on soft leaves, or a breeze element added on purpose (for example a leaf drifting
   past).
2. **No wind in shots 7, 9 and 14:** the eye close-up, the puddle and the hands. Only the rain moves there.
3. **The ending creep is 0.75% a second.** It can go from 0.5% to 1% in one number (`CREEP` in
   `build_slideshow_vA.py`).
4. **Files changed that the orchestrator should know about:**
   - `board/DETAILS.md` still says the wind blows to the RIGHT. Not edited.
   - `timing-shots-vA.json` was rewritten by `build_slideshow_vA.py --json-only`. It now records S1-08b3/c3 and the
     creep.
   - `S1-slideshow-vA.mp4` was not re-rendered.
5. **The pilot builder** pins its own settings (wind to the right, no gust floor) so it still reproduces the pilot.
