# Art brief: Thoda Waqt, Scene 1 frames into Studio

Follow `studio/CONTRACT.md`. Board: `projects/thoda-waqt-hi/board`.
Load these skills first: `reel-art`, `reel-expression`, `continuity-check`. Generate with `scripts/codex_image.py`
(jobs file with `"board": "projects/thoda-waqt-hi/board"`, `out` = the slot path `projects/thoda-waqt-hi/board/frames/<id>.png`,
and a one-line `note` per job). Aspect 9:16 unless a panel note says otherwise. At most 6 jobs at once.

## Read
- `projects/thoda-waqt-hi/board/konte.json` (the cuts, panels and notes), `DETAILS.md` (floor plan, real-life details,
  the last frame's head position), `S1-PLAN.md`, and `projects/thoda-waqt-hi/script.md` Scene 1.

## Approved refs (Step 1, all approved by Sourabh)
S0-lead, S0-lead-wet (him), S0-girl-back (her), S0-gate (gate view), S0-street (master of the place). Read the
PLACE UPDATE block at the top of DETAILS.md first: it overrides older place notes (lamp, gate, colours).

## Rules for every prompt
- ONE style for characters and backgrounds (Sourabh 2026-11-16): clean anime ink, flat cel colour, one or two shade
  tones, simplified backgrounds like TV anime, never painterly or realistic. Style refs: the APPROVED Step 1 refs in
  this board (S0-lead, S0-lead-wet, S0-girl-back, S0-gate). Blue night, one warm pool from the gate lamp.
- The boy = the lead: locked face and build: `brand/characters/lead/` only (master-face.png, faces/, body.png; read its README); gold eye = his right
  eye = on the LEFT of the picture; brown eye on the right. Average build, no muscle definition. Navy ringer tee with
  mustard collar and cuffs, black shorts, white flip-flops, all soaked dark. NO birthmark on his hand.
- The girl: face never visible, not even a cheek or profile. Back or over-shoulder only.
- NO falling rain streaks drawn (a moving rain layer is added in video). Wetness only: wet hair and cloth, puddles,
  ground sheen, drips, lamp haze. Night in every frame.
- Character at most about half the frame in wides; faces in the upper third; nothing important in the bottom 20%.
- No text, no captions, no stickers, no symbols on him (no sweat drops, no shock lines).

## Order
1. Step 1 is DONE (all refs approved).
2. Scene 1 frames: one sequence sheet first (all of Scene 1's key moments as panels in one image,
   the approved refs attached) saved OUTSIDE the board (`projects/thoda-waqt-hi/board/work/`), to lock continuity;
   then each panel full size as its own job, with the approved refs + its sequence-sheet cell crop attached. Wide
   frames are edits on the approved `S0-gate` master. Feature-only changes (mouth open, gaze drop) are edits of the
   panel's base drawing that keep head, hair and body identical.
3. Look at every picture yourself at full size before it counts (hands, eyes on the right sides, outfit, no rain
   streaks, no face of the girl). A failed picture: fix once with a FRESH job from clean refs (never feed the faulty
   frame back); if it fails again, change the pose to one that draws cleanly and say so in the note.

## Fixing rejects
When told a round arrived: `node studio/cli.mjs rejects projects/thoda-waqt-hi/board`, fix exactly what each reason
says, keep everything else, fresh job from clean refs, redraw lands in the same slot.

Report progress with `node studio/cli.mjs agent projects/thoda-waqt-hi/board drawer-s1 "<doing>"`. No em-dashes in
any note. When a batch is done, reply with one line: what landed, what failed, quota used_percent from the log.
