# Brief: draw the frames for your scenes (Film 02 part 1). TIME BOX: 25 minutes.

You draw the key frames for ONE block of scenes (named in your prompt). Speed matters: one pass, parallel batches,
redraw only MAJOR visible mistakes (wrong person, wrong side, extra or missing limbs, wrong outfit, wrong age, wrong
emotion at phone size). Small things pass; Sourabh approves frames himself. Repo root /Users/sourabh/Desktop/sourabh-anime.

## Read (fast)

- `.claude/skills/reel-art/SKILL.md` (how to generate with `scripts/codex_image.py`, uploads, poses in words, checks)
  and `.claude/skills/reel-expression/SKILL.md` (face recipe table; Mode A wording).
- `projects/film-02-mummy-birthday/director/DIRECTOR-PLAN.md`: ONLY your scenes' rows, plus "Floor plans and camera
  maps" and "Costumes". Each row's "size + angle", "what we see" and "method" tell you what to draw.
- `projects/film-02-mummy-birthday/chars/FACE-PLAN.md` (emotion floor notes: the old reel's light beats were livelier).

## References to attach (paths)

- Mummy: face `projects/film-02-mummy-birthday/chars/mummy-face-D2.png` (EVERY Mummy image), build and pink saree
  `chars/mummy-sheet-E.png`, expressions `chars/mummy-expr-E.png`, evening sage saree `chars/mummy-sheet-evening-d.png`,
  night nightie and braid `chars/mummy-sheet-night-d.png`. Body exactly as mummy-sheet-E: not slimmer, not heavier.
- The son (the lead, named Sourabh): `chars/lead-sheet-C.png` (face, average build, navy ringer tee with mustard
  collar and cuffs, black shorts). His RIGHT eye honey gold (picture-left when he faces us), left eye dark brown.
  Never muscular. Heights: `chars/lineup-A.png` (him 5'8", her 5'2").
- Set masters (the room must match, only the camera moves): `projects/film-02-mummy-birthday/set/HALL-M.png`,
  `KITCHEN-M.png`, `HISROOM-M.png`, `HERROOM-M.png`; plan `set/SET-PLAN.md`.
- Old reel class 2 photo, for S4/S6 lock screens: `brand/characters/beta-class2-photo.png`
  (reuse, do not redraw).

## Details

Every frame follows `projects/film-02-mummy-birthday/DETAILS.md` (real-life details per scene: footwear, ornaments by time of day, props, the thali, the box). Read your scenes there first.

## How

1. Write your image plan first (`frames/PLAN-<block>.md`): one line per cut: which image(s), refs, out path. Count.
2. 16:9 (`aspect 16:9`), one single full image per main frame (no grids for main frames). Expression parts and mouth
   sets: 6 to 8 per sheet (reel-art). Every prompt: the camera position and look direction from the camera map,
   who is screen left/right, every hand and prop in words, the light for the time of day, the outfit, the face recipe
   words, "eyes dry" unless the plan has the tear, "no text, letters or logos", painted cinematic background with flat
   cel-shaded characters (the masters' look).
3. Start every room's frames from that room's master as image 1 ("same room, new camera position as described").
   Light states (morning, late morning, orange evening, night) as the plan says.
4. Run batches with `--max-parallel 3` (three drawers share the Mac). Jobs that do not depend on each other go in the
   same batch. Talking cuts: also a mouth sheet (closed, slightly open, open, wide, "oo", "ee") off the frame's face.
5. Look at every result at full size once. Redraw only major mistakes (one retry each, then note it and move on).
6. Save frames as `projects/film-02-mummy-birthday/frames/<block>/<cut-id>.png` (extra states `<cut-id>-b.png`,
   mouths `<cut-id>-mouths.png`). Write `frames/<block>/FRAMES.md`: one line per file: cut, what it is, PASS or
   the known issue.

Skip: HTML-only screens (lock screen UI, game UI, clock hands: builders make those), in-betweens (builders), the
twirl GIF frames beyond the start and end pose. At 25 minutes, stop, write FRAMES.md with what is done and what is
left, and reply DONE. Do not commit. Close any tab you open. No em-dashes.
