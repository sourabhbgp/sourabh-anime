# Step 2 brief: drawn motion for reel 13 Scene 3 (2026-12-02)

You are a worker agent. Never call the advisor; if stuck, write it in your NOTES and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Scene 3's ten frames, voices and mix are approved. Cuts and
timing are fixed (`s3anim/timing-s3.json`). You add the drawn motion INSIDE your shots (lip sync, blinks, in-between
drawings); the lead builds camera, dissolves, rain, flame light, steam and the tears fade, and assembles your
drawings. Same job as Scenes 1 and 2 (`s1anim/out/s1-step2-v4.mp4` FINAL, `s2anim/out/s2-step2-v1.mp4`): match
their quality and avoid every mistake listed below. Sourabh wants this FASTER without losing quality: reuse the
Scene 2 tools, batch Codex jobs, time box about 90 minutes.

## Read first (only these)
- `s3anim/MOTION-PLAN.md` (your shots' rows: what moves, when, drawing count) and `s3anim/timing-s3.json`.
- The reference at your shot: `s3anim/refsheets/ref-0N.jpg` (4 fps sheets; `ref-04-eyes.jpg` for the boy's eyes);
  for more frames `ffmpeg -ss <54.4 + scene t> -i projects/reel13-story-copy/ref/dl/ref.mp4 -vf crop=1080:608:0:654`.
- Voice stem for mouth open/closed: `projects/reel13-story-copy/media/s3/stems/S3-voice.wav` (`scripts/lipflap.py`).
- Plates `projects/reel13-story-copy/board/frames/S3-0*.png` (941x1672); sheets `S0-boy.png`, `S0-maa.png`,
  `S0-tiffins.png`. Dry pre-tears plates: `art/s3/edits/pre-tears/`.
- Tools to reuse (do not reinvent): Scene 2 Agent A `s2anim/work-a/tools/` (s01 lid/hands group, s03 mouths over one
  lower-face zone, s05 hands, s06 eye zone), Agent B `s2anim/tools-b/` (`lib.py`, `crops.py`, register + colour match
  + threshold matte, Codex job makers). Their `shots/0*/NOTES.md` say what worked.
- Skills (load): `hand-action`, `reel-expression`, `continuity-check`, `reel-art`.

## Rules that bind (Scenes 1 and 2 plus every fix round)
1. **Head locked on talking shots:** change only eyes, brows, mouth. Never redraw a face or hair ("the face looks
   off"). A face change between plates (03a to 03b, 04a to 04b) happens INSIDE closed eyes.
2. **Mouths fully REPLACE the old mouth:** paint the plate mouth out in one shared lower-face zone (skin from a
   closed-mouth edit), draw the shape over it. No ghost second line, no halo. Check at 300% and at phone size.
3. **Mouths small, in character, readable at phone size:** one set per character per shot (closed, slight, aa with
   the lower lip dropped and dark inside, ee narrow, a small o only where the word has it). No tongue. Open on
   stressed vowels, slight on unstressed, shapes lead the sound by 1 to 2 frames, each held 2 frames or more. Closed
   in every silence; never moving on someone else's line. Maa: soft, sad, gentle. The boy in 04b: mouths inside a
   SMILE (the corners stay up: the voice is light, the eyes are wet).
4. **No paste box, ever:** feathered mattes that follow the figure. If a patch cannot be invisible, keep the plate.
5. **Every drawing = the approved plate edited IN PLACE:** outside the moving region pixel-identical (assert max diff
   1 outside the matte). Props register to the plate: Scene 2's closed tin came back 35 px off and a different size
   (a visible jump); lock every prop (the bundle, the pan, the door frame) to its plate position and size.
6. **Constant body size:** Scene 2's torso changed width between in-betweens; lock the torso to one body drawing,
   only the moving arm or hand changes.
7. **No boil:** do not alternate two Codex redraws of a whole figure (Scene 2's roar boiled); change only the part
   that moves. Flame cycles: irregular order, 3 or 4 frames each.
8. **In-betweens so nothing pops:** contact actions (knob, door, bundle, hand to cheek) by the GIF method: one guide
   sheet of the move, then in-place edits of the sharp plate per drawing. A big pose change needs one more
   in-between (Scene 2's KID2 rise was too fast). No impossible bodies; drop a hard move that is not needed (say so).
9. **Hands at full size:** five fingers, right hand is the right, child hands for him, her glass bangles and the burn
   mark on her right wrist. Zoom every hand at full resolution before it enters seq.json.
10. **Faces:** the boy's RIGHT eye GOLD on the picture LEFT. Maa's eyes cloudy white, never meeting his, still
   blinking. Tears ONLY in 04 (04a after 21.7 and all of 04b); 05 and 06 dry. Poor, dim, matte: nothing shiny.
11. No part warps (never rotate or skew part of a still); moving a whole cut-out figure is fine (07's silhouette);
   no cloth or hair flutter (indoors); no video models on faces.
12. `scripts/codex_image.py` (no --board; outputs into your shot folders), batch jobs with `--max-parallel 6`.

## Output contract (the build reads exactly this)
`s3anim/shots/<id>/`: PNGs (941x1672) plus `seq.json`: `[{"img": "name.png", "from": 12.34}, ...]`; at time t the
build shows the last entry with `from <= t`; hold each drawing at least 2 frames (30 fps); the first entry starts at
the shot's start. Optional `"fade": s` on an entry crossfades from the previous entry over s seconds (shot 04's tears:
a dry drawing, then the same drawing wet with `"fade": 1.5` at 20.2; both must differ only in the eyes).
`NOTES.md` per shot: what moves, drawings, the lip chart, what is weak. Tools and scratch in your folder only:
`s3anim/work-a/`, `s3anim/work-b/`, `s3anim/work-c/`.
Before reporting: render your shots (`.venv-parler/bin/python projects/reel13-story-copy/s3anim/build.py <name>` or
your own quick compositor), dump every frame, look for pops, shimmer, seams, boxes, ghost lines, colour shifts, face
changes, prop jumps and impossible bodies; check every mouth against its words at phone size.

## Your shots
- **Agent A (Maa's face):** 02 (turn and offer the bundle, blink, "Le beta, tera tiffin."), 03 (two mouth sets on
  03a and 03b, the shame eye-close with the face change inside it, one blink, the pallu fingers). About 27 drawings.
- **Agent B (the boy):** 04 (dry then wet eyes, brow lift, swallow, eye-close into the 04b smile, smiling lip sync,
  squint-blink), 05 (his hands take the bundle, weight dip, blink, in-breath, "Thank you, Mummy."), 07 (his dark
  soft-focus silhouette crossing the foreground, the near door edge, her blink). About 30 drawings.
- **Agent C (hands and the room):** 01 (flame cycles, knob turn, flame down, door opens on the squeak with the boy
  revealed, her small head turn), 06 (her hand rises and finds his cheek by touch, "Thank you, beta.", thumb stroke,
  his eyes close). About 25 drawings.
Do not edit another agent's shots. When done reply with one line: shots finished and shots weak.
