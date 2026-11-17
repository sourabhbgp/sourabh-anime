# Art brief: Scene 3 v5, the passing SCOOTER sprite (worker "scooter", Opus). Never call the advisor. Do not commit.

Load `reel-art`, `continuity-check`, `studio`; follow `studio/CONTRACT.md`. Plan: `anim/S3/MOTION-PLAN-v5.md` M8, M12.
A scooter with a rider passes along the road in S3-06 (day, sound 20.05) and S3-12 (dusk, sound 43.0, headlight ON).
This is a new person + prop, so it is a REF he approves in Studio first (rule: characters and places approved first).

1. Look at `board/frames/S3-06.png` and `S3-12.png`: the road lane in the foreground, the light direction, the scale (a
   scooter in the lane would be about the size of the parked scooter or a little smaller), the style (the board's rich
   illustrated anime, the same line and colour).
2. Draw ONE side-view image (`scripts/codex_image.py`): a young man (generic, helmet on, face not readable, plain
   clothes, no logos) riding a grey/blue Indian scooter, moving LEFT to RIGHT, on a flat plain light background so it
   cuts out cleanly; daylight version. Then an EDIT of it for dusk (warmer/darker, headlight ON, tail light).
3. Add them as refs: konte S0-REF panels `frames/S0-scooter-day.png`, `frames/S0-scooter-dusk.png` (name
   "Passing scooter"), write the pngs into the slots. Cut-outs with alpha go to `anim/S3/sprites/scooter-day.png`,
   `scooter-dusk.png` (clean edges at full size, no background fringe; the wheels separate if possible so they can spin).
Report in 3 lines, stop. Do not animate (the layers worker places it).
