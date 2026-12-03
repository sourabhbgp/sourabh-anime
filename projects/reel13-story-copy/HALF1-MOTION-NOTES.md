# First half motion design pass: notes (2026-12-02)

Renders: `s1anim/out/s1-step2-v5.mp4` (28.0 s, 840 frames) and `s2anim/out/s2-step2-v2.mp4` (26.5 s, 795 frames), on the
same audio as v4 and v1 (`media/s1/S1-mix.wav`, `media/s2/S2-mix.wav`). Built from v4 and v1 unchanged: same drawings,
mouths, faces, timing, cuts, dissolves, fade and white flash. Only overlays and camera were added.
Code: `motionfx.py` (reusable, how to call it is in its docstring); each build has an `FX` table, one line per shot.
Before/after stills: `qa/half1-motion/s1-0N.jpg`, `s2-0N.jpg` (left = approved, right = new) and three close-ups
(`zoom-s1-02-fan.jpg`, `zoom-s1-03-glass.jpg`, `zoom-s2-06-bars-sill.jpg`).

## What every overlay is
- **Rain on the glass**, three layers, only on glass (the mask keeps bright, blue-grey pixels inside each window box, so
  skin, rust bars and walls never get rain): fine slow far rain (depth), Scene 1's streak layer (same seed, speed and
  rain clock as before), and drops on the glass: small beads that appear and fade, and drops that sit, then run down in
  stop-go slides leaving a faint wet trail.
- **Window light:** slow cloud shadows drift across the room from the windows (about 4% on the nearest walls, a little
  more on the glass); no flicker, the largest frame-to-frame step is under 1 grey level.
- **Dust:** a few soft motes drifting in the window light, faded out away from the light.
- **Fans:** the drawn blades are cut out, the ceiling under them filled, and the same blade redrawn turning (0.7 turns
  a second, motion blurred) around the fan's own axis (found from the rod) in the fan's own circle. The rod, canopy and
  housing are the drawing, untouched. The room never moves (a separate layer, not a warp of the still).
- **Camera:** every shot keeps its push; the emotional closes add a very small handheld drift (about 3 px at 1080, slow,
  never a shake) with +1% zoom so the frame edge never shows.

## Per shot
| Shot | Added |
|---|---|
| S1-01 lid lift (close) | cloud light on the tabletop |
| S1-02 two-shot | rain + drops on the left windows, fan turning, cloud light, dust in the window light |
| S1-03 his lines (close) | rain + bigger drops on the big window behind him, cloud light, dust, micro drift |
| S1-04 bully talks | rain + drops on the window top-left, fan turning, cloud light |
| S1-05 bully laughs | rain + drops on both windows, fan turning, cloud light, dust |
| S1-06 fingers on the burnt food | cloud light on the tabletop, micro drift |
| S1-07 group laugh (wide) | rain + drops on both windows, fan turning, cloud light, dust |
| S2-01 lid lift | cloud light on the tabletop |
| S2-02 two-shot | rain + drops, fan turning, cloud light, dust |
| S2-03 KID2 points | rain + drops on the windows behind, fan turning, cloud light, dust |
| S2-04 high wide (8 s) | rain + drops on the left windows, cloud light. Fans stay still (below) |
| S2-05 bite and lid (close) | rain + drops, fan turning, cloud light, dust, micro drift |
| S2-06 window profile (close) | rain stronger (0.7) in the openings, drops running down all four bars, splashes on the wet sill (about 9 a second, small rings and flecks), fan turning, cloud light, dust above his head, micro drift |

## Not added, and why
- **Parallax** (S1-03 bully's shoulder, S1-04 the boy's head, S2-03 the boy's back): the plates are single flat
  drawings, so a foreground layer needs a clean matte; without one the edges drag the background (the no-part-warps
  rule). The push and the micro drift carry those shots. Worth doing only with a real matte (or a foreground drawn on
  its own layer at the drawing step).
- **Tube light flicker:** a flicker reads as a render fault at phone size and fights "quiet and real"; left steady.
- **S2-04 fans:** the near fan is huge, cut by the frame edge and seen in strong perspective (it cannot be redrawn
  turning convincingly); the far fan is tiny under a tube light (not readable). Both stay still: a fan that is off.
- **Glass drops in S2-06:** that window is open bars (rain falls between them), so drops run on the bars instead.

## Checks done
- Every frame of both renders against the approved versions: frame-to-frame change per shot rises evenly (+0.25 to
  +0.44 grey levels where fans and rain run, about 0 elsewhere), no spike anywhere (no pop, flicker or jump).
- Every cut and dissolve: the same change profile as v4 / v1 (no new step at any join).
- Fans: 8 consecutive frames per fan at full size: blades whole, no strobing, no stubs, ceiling still.
- Overlay difference maps (new minus drawing, amplified) for S1-02, S1-03, S2-04, S2-05, S2-06: rain only on glass,
  drops on the bars' lines, splashes on the sill, nothing on faces, hands, mouths or bodies.
- Durations and frame counts exact; audio streams untouched.

## For the next steps
- The joined Scene 1 + 2 preview needs a rebuild (`s2anim/join.py s2-step2-v2 s1s2-v2`): S2-01's first frame now has
  the tabletop light, and join.py re-renders the transition into the real first frame.
- Scene 3: copy the `FX` table pattern from `s2anim/build.py`; check new fans with a few `Fan.layer(t)` frames and new
  window boxes with `motionfx.debug_masks()` before rendering (see the docstring).
