# Brief: Scene 3 v5, MOTION DESIGN layers (worker "motion", Opus). Never call the advisor. Do not commit.

Plan (his go-ahead): `anim/S3/MOTION-PLAN-v5.md`. Build every "code" row: M1 to M7, M9 to M11, and the code parts of
M8/M12 (falling leaves, birds, sky deepening, house windows lighting up, clouds). The scooter sprites
(`anim/S3/sprites/scooter-*.png`) come from another worker AFTER his approval: build the placement code now with a
placeholder flag `SCOOTER = False` (path, lane, timing 20.05 and 43.0 centres, motion blur, wheel spin if the wheels are
separate, shadow, the dusk headlight beam on the road) and test it with a plain grey stand-in shape.

## Clock (important)
Use ONLY the v4 clock: joins in `anim/S3/timing-shots-v4.json` (`joins`, `shots` start/end) and the beats in
`audio/S3/timing.json`. The times in `S3-TIMING.md` and in the shots' `note` strings are the OLD v1 clock: ignore them.

## How
- Extend `anim/S3/layers_s3.py` (same style: plate space, scene clock, soft masks, functions of t, continuous over
  joins). Copy `build_slideshow_v4.py` to `build_slideshow_v5.py` (output `S3-slideshow-v5.mp4`); the faces patch stays.
- Another worker is fixing Friend A's arm on S3-07a/b/c and the lips on S3-01b at the same time: do not edit
  `board/frames/` or `anim/S3/faces/`. Re-read the plates at render time (the arm may land mid-way).
- House rules: no wind on hair or cloth, no part warps, faces untouched (mask them), parallax (M9) only on A's shoulder
  and dropped if any edge shows, everything soft and slow, light layers never a texture on skin.
- Light sweeps (M4) sit inside the dissolves only. Dust motes only inside the sunbeam. Birds small and few.
## Check (Mac has 16 GB: render only the shots you test, one at a time)
For each layer: a short render of its shot(s) into `anim/S3/work/motion-v5/`, full-size crops at 0.5 s steps, and a
frame-to-frame change check against v4 (no spikes, no mask edges, nothing crawling on faces). Do NOT render the whole
scene: the orchestrator does the one full v5 build. Write `anim/S3/REPORT-v5-motion.md` (one line per layer: done /
dropped and why, the shot, the times). Report in 3 lines, stop.
