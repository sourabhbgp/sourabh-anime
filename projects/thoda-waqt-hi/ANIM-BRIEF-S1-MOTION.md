# Brief: Scene 1 motion design, pilot (rain, light wind, hair and cloth)

Worker agent: never call the advisor. Do not commit. Do not change any approved frame, the shot list, the timing or
the audio. Base: the FINAL version A (`anim/S1/build_slideshow_vA.py`, `S1-TIMING-vA.md`, `timing-shots-vA.json`,
`VERSION-A.md`). Load the skills `hair-wind` (method and wind table) and `reel-direction`; read
`docs/research/smooth-shot-changes-2026-11-16.md` (Part 2: one weather layer on one clock above the joins; something
moves right after every join), `board/DETAILS.md` (light: one porch lamp behind him; wind LIGHT, ONE direction, left
to right; no rain is drawn in the frames, rain and splashes are motion layers), memories in the brief: in-betweens
come LAST (not in this job).

## Sourabh's ask (2026-11-16)

"Work on the rain, the wind, all the motion design. Rain is there, so there is a little wind: hair and clothes move
a LITTLE, not much. Make it smooth." Not a storm: a light, steady breeze in a steady rain at night.

## Pilot first (3 shots), then he judges, then the rest

Do these three shots of version A as a pilot, rendered as a short clip each AND inside the full version A:
1. **S1-01** (over her shoulder, him at his gate): rain layers; her hair tips and skirt hem drift a little to the
   right; drips off her umbrella rim; his hair still (soaked hair is heavy: at most a few tip strands).
2. **S1-03c/d** (his close-up, his line): rain in front and behind (depth), his wet fringe barely stirring (breeze
   setting or less: soaked hair), drips forming and falling from hair tips and chin, a slow blink if the plate allows.
3. **S1-07t** (top view, him kneeling): rain streaks and rain rings on the road and puddles, ripples near him.

## The layers (one system for the whole scene, built so every shot can use it)

- **Rain:** 3 depth layers (far fine streaks, mid, near big soft streaks), angled slightly left to right by the
  breeze, speed and size by depth, lit warm near the porch lamp and cool blue elsewhere; ground: rain rings and small
  splashes on wet surfaces (perspective-correct per shot), never on dry areas (under her umbrella). ONE clock across
  the whole scene: the rain never restarts at a join. Not too dense: it must not hide faces.
- **Wind:** light breeze, left to right, slow gusts (ease in and out). Hair by the `hair-wind` method (cut-out layer,
  roots pinned, travelling wave, held drawings, breeze numbers or less for wet hair); cloth (her skirt hem, umbrella
  canopy edge, his wet tee barely) by small pinned deformations only at free edges, same gust clock. Nothing on a
  rigid object moves.
- **Drips:** from her umbrella rim, his hair tips, chin, fingertips; small, gravity-correct.
- **After each join:** something moves within 6 frames of the new shot being fully in (a drip, a hair tip, a ripple).
- Smooth: 24 fps renders with no strobing; streaks with motion blur; held drawings for hair per the skill.

## Output and checks

`anim/S1/motion/` (layers code, per-shot settings), `S1-motion-pilot.mp4` (the full version A with the 3 pilot shots
done and the rest unchanged) and the three shot clips; add it to the top of `watch.html` as "Motion pilot: rain, light
wind" (re-read the page first). Checks: the changed-pixel map shows faces untouched; hair tip travel per drawing under
7 px; rain never covers eyes or mouth; the rain clock is continuous across joins; it reads at phone size.
Report in 6 lines (what moves in each pilot shot, anything unsure). Then stop.
