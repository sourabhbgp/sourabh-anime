# Brief: Scene 1 motion design, round 2: rain in EVERY shot, and wind you can SEE

Worker agent: never call the advisor. Do not commit. Do not change approved frames, shots, timing or audio.
Start from the pilot: `anim/S1/motion/` (`layers.py`, `shots.py`, `build_motion_pilot.py`, `README.md`) and its
report `anim/S1/motion/REPORT-pilot.md`. Load the `hair-wind` skill. Read the memories in this brief's rules below.

## Sourabh on the pilot (2026-11-16)

1. "Rain amount is good (light rain is good), but rain must be visible in ALL the frames." Roll the rain out to every
   shot of version A, on one unbroken clock (it never fades at a join).
2. "I cannot see the wind anywhere. If there is wind, the environment moves: tree leaves move a little, flowers,
   plants, the surroundings. Nothing is moving." Make the light breeze VISIBLE in the surroundings of every shot that
   shows them: tree leaves and branch tips, the creeper/vines on the house, potted plants, flowering bushes, her
   skirt hem and hair, loose hair tips; small and calm, but clearly readable at phone size.
3. Wind direction: blow to picture LEFT for the whole scene (the approved S1-01 drawing has her hair and skirt already
   blown left; matching the drawings needs no redraw).

## How (rules that protect the picture)

- **Never warp a region of the still** (memory `no-part-warps`: warping part of a still drags the background and the
  room "shakes"). Foliage moves only as a CUT-OUT LAYER with the background filled behind it (the `hair-wind` method:
  mask, fill behind from the picture's own pixels, pinned roots, travelling wave, held drawings). Branch tips and leaf
  clusters at the edges (against sky, wall or dark) first; leave dense, background-tangled foliage still rather than
  smear it.
- Pinned at branches/stems; leaves sway and flutter a few px with the gust, tips more than the inner mass; one gust
  clock for everything (leaves, hair, skirt, rain slant, drips), easing in and out, never a back-and-forth swing
  against the wind.
- Held drawings (2 to 3 frames) as in the skill; tip travel per step under 7 px; check every frame: house, wall, gate,
  people and faces must be pixel-stable (the changed-pixel map shows only foliage, hair, cloth edges, rain, drips).
- Wet, heavy things move least (his soaked hair and tee: almost nothing).
- Memory `parallax-and-cloth-motion`: cloth moves only with wind (there is wind now: small, smooth, no 2-drawing loop).

## Output

All shots of version A done (rain everywhere, visible breeze where there are plants or hair or cloth), rendered as
`anim/S1/S1-motion-v1.mp4` (+ a 30 fps copy), on top of `watch.html` as "Motion v1: rain everywhere, visible breeze"
(keep the pilot below it). Checks as in the pilot plus: per shot, which elements move (list in the report). Write the
report to `anim/S1/motion/REPORT-v1.md`. Report in 5 lines. Then stop.
