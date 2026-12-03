# Step 2 brief: drawn motion for reel 13 Scenes 4, 5, 6 (2026-12-02)

You are a worker agent. Never call the advisor; if stuck, write it in your NOTES and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Scenes 4 to 6 frames and voices are approved (Scene 6 = v3,
`voice/s456/TONE-s6v3.md`); still build every lip chart as offsets from its line's start (a re-time = one number). Cuts and
timing are fixed (`s456anim/timing-s456.json`). You add the drawn motion INSIDE your shots (lip sync, blinks,
in-betweens); the lead builds camera, dissolves, sun shafts, dust, fans, the Scene 5 grade, flame light and steam, and
assembles your drawings. Same job as Scene 3 (`s3anim/out/s3-step2-v1.mp4`): match its quality, avoid every mistake
below. Sourabh wants speed without losing quality: reuse the Scene 3 tools, batch Codex jobs, time box about 90 min.

## Read first (only these)
- `s456anim/MOTION-PLAN.md` (your shots' rows: what moves, when, drawing count) and `s456anim/timing-s456.json`.
- The reference at your shot: `s456anim/refsheets/ref-NN.jpg` (4 fps, both clocks printed); for more frames
  `ffmpeg -ss <96.0 + scene t> -i projects/reel13-story-copy/ref/dl/ref.mp4 -vf crop=1080:608:0:654`.
- Voice for mouth open/closed: `s456anim/voice-guide.wav` (scene clock; `scripts/lipflap.py`); takes: Scene 4
  `voice/s456/takes/` (s4bully-e at 0.76, s4boy-e at 17.54), Scene 6 `voice/s456/s6v3/takes/` (s6l1-v3h at 32.36,
  s6l2-v3b at 35.32, s6l3-v3a at 37.83). Once the mix exists, use its voice stem (`media/half2/`).
- Plates `projects/reel13-story-copy/board/frames/S4-*, S5-*, S6-*.png` (941x1672; S6-01* are 940x1672); sheets
  `S0-boy.png`, `S0-bully.png`, `S0-maa-dawn.png`, `S0-kitchen-tools.png`, `S0-tiffins.png`.
- Tools to reuse (do not reinvent): Scene 3 `s3anim/work-a/tools/` (faces.py: mouth and eye sets in fixed zones;
  comp.py), `s3anim/work-b/tools/` (s04.py: dry/wet blend baked per drawing, line shifts at the top; s05.py hands),
  `s3anim/work-c/` (c.py, crops.py: flame cycles, knob, door, hand reach by the GIF method), Scene 2
  `s2anim/tools-b/` (register + colour match + threshold matte). Their `s3anim/shots/0*/NOTES.md` say what worked.
- Skills (load): `hand-action`, `reel-expression`, `continuity-check`, `reel-art`.

## Rules that bind (Scenes 1 to 3 plus every fix round)
1. **Head locked on talking shots:** change only eyes, brows, mouth. Never redraw a face or hair. A face change
   between plates (41 bully 01a to 01b, 44 04a to 04b, 61 01c to 01d) happens INSIDE closed eyes.
2. **Mouths fully REPLACE the old mouth:** paint the plate mouth out in one shared lower-face zone (skin from a
   closed-mouth edit), draw the shape over it. No ghost second line, no halo. Check at 300% and at phone size.
3. **Mouths small, in character, readable at phone size:** one set per character per shot (closed, slight, aa with
   the lower lip dropped and dark inside, ee narrow, a small o only where the word has it). No tongue. Open on
   stressed vowels, slight on unstressed, shapes lead the sound by 1 to 2 frames, each held 2 frames or more. Closed in
   every silence. The bully: smug, lazy, "aaaj" drawn out. The boy in 44: calm, puzzled. The boy in 61: low, breathy, held back,
   crying mouths (corners down, small; never a smile).
4. **No paste box, ever:** feathered mattes that follow the figure. If a patch cannot be invisible, keep the plate.
5. **Every drawing = the approved plate edited IN PLACE:** outside the moving region pixel-identical (assert max diff
   1 outside the matte). Props register to the plate (Scene 2's tin came back 35 px off and resized: a visible jump):
   lock the tiffin, lid, gamchha, the bully's box, knob, clock, tawa and paratha to their plate position and size.
6. **Constant body size:** lock the torso to one body drawing, only the moving arm or hand changes. The bully's
   sit-back (43) is the one whole-body move: GIF method, and if it cannot stay solid say so (the lead dissolves).
7. **No boil:** never alternate two Codex redraws of a whole figure; change only the part that moves. Flame cycles:
   irregular order, 3 or 4 frames each.
8. **In-betweens so nothing pops:** contact actions (lid, fingers on the lid, knob, chimta, the bite) by the GIF
   method: one guide sheet of the move, then in-place edits of the sharp plate per drawing. A big pose change needs one
   more in-between. Drop a hard move that is not needed (say so).
9. **Hands at full size:** five fingers, right hand is the right, child hands for the boys, her glass bangles and the
   burn marks up her right forearm (S0-maa-dawn v4). He eats by hand (right hand). Zoom every hand at full resolution
   before it enters seq.json.
10. **Faces:** the boy's RIGHT eye GOLD on the picture LEFT. **No red under the boy's eyes, ever** (no red rims, no
   blush, no red cheeks or nose: wet eyes and tear lines only; S456-DECISIONS "Changes"). Tears only in 61; 62 eyes
   still wet, not red; 41 to 44 dry. Maa's eyes stay closed in 52. Poor, matte: nothing shiny (no butter, at most a
   little ghee sheen on the golden paratha).
11. No part warps (never rotate or skew part of a still; a rigid knob or arm cut-out moved whole is fine); no cloth
   or hair flutter (indoors, no wind); no video models on faces.
12. `scripts/codex_image.py` (no --board; outputs into your work folder), batch jobs with `--max-parallel 6`.
13. **Memory:** the Mac has 16 GB. Do not run more than one heavy job (render, upscale, model) at a time.

## Output contract (the build reads exactly this)
`s456anim/shots/<id>/`: PNGs at the plate's size plus `seq.json`: `[{"img": "name.png", "from": 12.34}, ...]` on the
SCENE clock (timing-s456.json); at time t the build shows the last entry with `from <= t`; hold each drawing at least
2 frames (30 fps); the first entry starts at the shot's start. Optional `"fade": s` crossfades from the previous
entry over s seconds. Add a `"beat"` label per entry (word or action) so the lead can re-time.
`NOTES.md` per shot: what moves, drawings, the lip chart (offsets from each line's start), what is weak. Tools and
scratch in your folder only: `s456anim/work-a/` ... `work-d/`. Do not edit another agent's shots or `build.py`.
Before reporting: render your shots (`.venv-parler/bin/python projects/reel13-story-copy/s456anim/build.py <name>
--from <shot start> --to <shot end> --guide`, or your own quick compositor), dump every frame, look for pops,
shimmer, seams, boxes, ghost lines, colour shifts, face changes, prop jumps and impossible bodies; check every mouth
against its words at phone size.

## Your shots
- **Agent A (the boy crying, S6 close): 61.** Chew, swallow, line 1 while the eyes fill (dry and wet drawings,
  blend baked in), brow lift, line 2, lip tremble, eyes squeeze shut (01c) with the face change to 01d inside, line 3
  on 01d with a wet blink and in-breath in the gap, the hand lifts the next bite. About 26 drawings.
- **Agent B (the boy eating, the lid, the last two-shot): 44, 42, 62.** 44: the bite, chew, swallow, the 04a to 04b
  face change in a blink, calm lip sync, the smile grows a touch. 42: the lid lifts off (2 in-betweens). 62: one
  blink each (the boy's eyes wet, not red). About 23 drawings.
- **Agent C (the two-shot, the bully): 41, 43.** 41: the bully's lip sync, his face change inside a blink, a smug
  blink; the boy's blink, eye drop, fingers to the lid edge, the lid crack. 43: the bully's smirk drops, he sits back
  and turns away (GIF method), a blink; the boy's pinch and blink. About 27 drawings.
- **Agent D (Maa's kitchen before dawn, Scene 5): 51, 52, 53.** 51: knob turn, flame up and cycling, both arms
  slide out as one cut-out over 01b. 52: flame flicker, lips part. 53: the chimta comes in, pinches, lifts, the flip
  through 03b to the golden 03c, the chimta lifts away; flame flicker. Work on the plates as drawn (the build darkens
  them); check your drawings after the grade too (`build.py --still T`). About 22 drawings.
When done reply with one line: shots finished and shots weak.
