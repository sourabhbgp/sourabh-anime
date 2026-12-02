# Step 2 brief: drawn motion for reel 13 Scene 1 (2026-12-02)

You are a worker agent. Never call the advisor; if stuck, write it in your NOTES and stop. No em-dashes.
Scene 1's frames and audio are approved by Sourabh. The cuts and timing are fixed (`timing-s1.json`). You add the
drawn motion INSIDE your shots: lip sync, blinks, small in-between drawings. The orchestrator builds the camera,
transitions and overlays and assembles your drawings.

## Read first
- `MOTION-PLAN.md` (this folder): what moves in each shot and when. It copies the reference: watch the reference's
  same moment (`projects/reel13-story-copy/ref/dl/ref.mp4`, 0:00 to 0:28; extract frames with ffmpeg, band crop
  `crop=1080:608:0:654`) and copy how much and how it moves.
- `timing-s1.json` (shot times, line times, sound times: the motion lands on them). Voice stem for open/closed by
  loudness: `projects/reel13-story-copy/media/s1/stems/S1-voice.wav`; `scripts/lipflap.py` exists.
- The approved plates: `projects/reel13-story-copy/board/frames/S1-0*.png` (941x1672); character sheets
  `board/frames/S0-boy.png`, `S0-bully.png`, `S0-kid2.png`, `S0-class.png`, `S0-tiffins.png`.
- A finished example of this exact job: `projects/chhota-sourabh/ep01-boss/STEP2-BRIEF.md`, its `step2/shots/`
  and `LEARNINGS.md` (what Sourabh caught: tiny alike mouths, extra fingers, a mid-line head swap).
- Skills (load): `hand-action`, `reel-expression`, `continuity-check`, `reel-art`.

## Rules that bind
Head locked on talking shots: change only eyes, brows, mouth. One mouth set per shot (closed, slight, wide "aa",
round "o", "ee" if needed), at the scale of the face, clearly different shapes that read AT PHONE SIZE. Mouth closed
in every silence; it never moves on someone else's line. Change a face inside a blink. No part warps (never rotate or
skew part of a still). No cloth or hair flutter. No video models on faces. Body actions with contact (lid lift, hand
to mouth, fingers pushing food) by the GIF method: one guide sheet of the move, then in-place edits of the sharp plate
per drawing. Every drawing = the approved plate edited IN PLACE: outside the moving region pixel-identical (feathered
paste), so the room never shimmers. Hands at full size: five fingers, right hand is his right. The boy's RIGHT eye is
GOLD and on the picture LEFT. Use `scripts/codex_image.py` (no --board; outputs into your shot folders).
Quality first; Codex budget floor 98%.

## Output contract (the build reads exactly this)
`s1anim/shots/<shot id>/` (ids 01 to 07): the PNGs (941x1672) plus `seq.json`:
`[{"img": "name.png", "from": 12.34}, ...]` sorted by time; at time t the build shows the last entry with
`from <= t`; hold each drawing at least 2 frames (30 fps). The first entry starts at the shot's start.
`NOTES.md` per shot: what moves, drawings used, what is weak. Check every drawing at full size before it goes into
seq.json (crop and look at hands, eyes, mouths).

## Your shots
- **Agent A (boy and hands):** 01 (lid lift), 03 (bite, chew, SON lip sync, blink), 06 (fingers push the burnt part).
- **Agent B (bully and class):** 02 (BULLY lip sync line 1, the boy's hand to mouth, blinks), 04 (BULLY lip sync
  line 2, blinks), 05 (laugh: head back then turn away, laughing mouth; the boy's hand to mouth), 07 (the group's
  small motion and laugh burst; the boy's blink and hand to mouth).
Do not edit the other agent's shots. Time box about 2 hours. When done reply with one line: shots finished and
shots weak.
