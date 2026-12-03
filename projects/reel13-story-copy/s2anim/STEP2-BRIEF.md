# Step 2 brief: drawn motion for reel 13 Scene 2 (2026-12-02)

You are a worker agent. Never call the advisor; if stuck, write it in your NOTES and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Scene 2's ten frames, voices and mix are approved by
Sourabh. The cuts and timing are fixed (`timing-s2.json`). You add the drawn motion INSIDE your shots: lip sync,
blinks, small in-between drawings. The lead builder builds the camera, dissolves, rain and the white flash and
assembles your drawings. This is exactly the job Scene 1 got; Scene 1 FINAL (v4) is `s1anim/out/s1-step2-v4.mp4`:
match its quality and avoid every mistake Scene 1 needed a fix round for (listed below).

## Read first
- `s2anim/MOTION-PLAN.md`: what moves in each shot, when, how many drawings. It copies the reference: watch the
  reference's same moment (`projects/reel13-story-copy/ref/dl/ref.mp4`, 27.9 to 54.4 = scene 0.0 to 26.5; extract
  frames with ffmpeg, band crop `crop=1080:608:0:654`) and copy how much and how it moves.
- `s2anim/timing-s2.json`: shot times, word groups, sound times (the motion lands on them). Voice stem for mouth
  open/closed by loudness: `projects/reel13-story-copy/media/s2/stems/S2-voice.wav`; `scripts/lipflap.py` exists.
  The takes alone: `voice/s2/bully-t2.mp3` (placed at 2.058 s), `voice/s2/kid2-t1.mp3` (placed at 5.026 s).
- The approved plates: `projects/reel13-story-copy/board/frames/S2-0*.png` (941x1672); character sheets
  `board/frames/S0-boy.png`, `S0-bully.png`, `S0-kid2.png`, `S0-class.png`, `S0-tiffins.png`.
- Scene 1's finished work of the same kind: `s1anim/shots/0*/` (`seq.json`, `NOTES.md`), Agent A's tools in
  `s1anim/work-a/`, Agent B's in `s1anim/tools-b/` (masks, compositing, Codex jobs). Reuse them; do not reinvent.
  The fix briefs `s1anim/STEP2-FIX-BRIEF*.md` and the reviews in `qa/S1-*` show what went wrong.
- Skills (load): `hand-action`, `reel-expression`, `continuity-check`, `reel-art`.

## Rules that bind (Scene 1's rules plus every lesson from its three fix rounds)
1. **Head locked on talking shots:** change only eyes, brows, mouth. Never redraw a face or hair: an eyes-down edit
   on the boy in Scene 1 shot 02 changed his hair, face and eyes and Sourabh rejected it ("the face looks off").
   Where the plan says the boy's face is the plate, it stays the plate pixel for pixel.
2. **Mouths fully REPLACE the old mouth:** paint out the plate mouth inside one shared lower-face zone first (skin,
   from the closed-mouth edit), then draw the shape in a second zone over it. No ghost second mouth line, no double
   lines, no soft halo edge (Sourabh caught a ghost mouth in Scene 1 shot 03). Check each mouth at 300% and at
   phone size. Codex in-place edits of the face crop, not paint-overs.
3. **Mouths small and in character, but readable at phone size:** one set per character per shot (closed, slight,
   half "aa" with the lower lip dropped and dark inside, "ee" narrow, a small "o" only where the word has it), at the
   scale of the face, clearly different shapes. No tongue. Open only on stressed vowels; "slight" on unstressed
   syllables; shapes lead the sound by 1 to 2 frames; hold each shape at least 2 frames, most 3 to 5. Mouth closed in
   every silence; it never moves on someone else's line. The bully: smug, a sneer with one corner up, at most one
   small O; never a bared-teeth grimace. KID2: a loud, mocking shout (the reference kid is gleeful).
4. **No paste box, ever:** every patch follows the figure with a tight feathered mask, never a rectangle (the
   laughing classmates in Scene 1 shot 05 showed box edges at phone size). If a patch cannot be made invisible,
   keep the plate there.
5. **Every drawing = the approved plate edited IN PLACE:** outside the moving region pixel-identical, so the room and
   the food never shimmer or boil between drawings. Lock the food and the tin to the plate outside the hand matte.
6. **No impossible bodies:** every drawing anatomically possible (Scene 1's bully turned his torso 180 degrees with
   his legs forward; the turn was dropped). If a move is hard and not needed, drop it and say so in NOTES.
7. **In-betweens so nothing pops:** body actions with contact (lid, hand to mouth, fingers on food, pointing arm) by
   the GIF method: one guide sheet of the move, then in-place edits of the sharp plate per drawing. Constant body
   size across in-betweens. Change a face inside a blink.
8. **Hands at full size:** five fingers, right hand is his right, child-sized hands, bare forearms. Zoom every hand
   at full resolution before it goes into seq.json.
9. **The boy's RIGHT eye is GOLD and on the picture LEFT** (in 06's profile the visible eye is his right: gold).
   His eyes are DOWN in every wide. Poor and matte: nothing shiny or new.
10. **Continuity:** day two's food is black all through; the lid leaves shot 01 top-left and lies flat LEFT of his
   tin in 02, 03 and 05; no backpack straps; KID2 keeps his glasses and buck teeth.
11. No part warps (never rotate or skew part of a still); no cloth or hair flutter (indoors); no video models on faces.
12. Use `scripts/codex_image.py` (no --board; outputs into your shot folders). Quality first; Codex budget floor 98%.

## Output contract (the build reads exactly this)
`s2anim/shots/<shot id>/` (ids 01 to 06): the PNGs (941x1672) plus `seq.json`:
`[{"img": "name.png", "from": 12.34}, ...]` sorted by time; at time t the build shows the last entry with
`from <= t`; hold each drawing at least 2 frames (30 fps). The first entry starts at the shot's start.
`NOTES.md` per shot: what moves, drawings used, the lip chart, what is weak. Keep your tools and scratch in your own
folder (Agent A: `s2anim/work-a/`, Agent B: `s2anim/tools-b/`).
Before reporting: render a quick preview of your shots (the lead's `build.py` renders everything; or your own quick
compositor), dump every frame of your shots and look for pops, jumps, shimmer, seams, boxes, ghost lines, colour
shifts, face changes and impossible bodies. Check every mouth against its words at phone size.

## Your shots
- **Agent A (the boy, hands, KID2 close):** 01 (clips and lid lift, lid carried out top-left), 03 (KID2 rises,
  points, KID2 lip sync, blink), 05 (bite, chew, hand down, both hands bring the lid and press it shut, eyes close
  slowly), 06 (window: eyes rise, blinks, eyes well, held back). About 43 drawings.
- **Agent B (bully and class):** 02 (BULLY lip sync, blink, lean on "koyla"; the boy's fingers only), 04 (the class
  turns in three waves (first fix the boy's food in place on both 04 plates: rectangular dabba, not a round dish), KID2's small mouth and laugh, the roar, laughs settling into stares; the boy never moves).
  About 34 patches and the heaviest compositing.
Do not edit the other agent's shots. Time box about 2 hours. When done reply with one line: shots finished and
shots weak.
