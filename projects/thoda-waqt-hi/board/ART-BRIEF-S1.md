# Art brief: Thoda Waqt, Scene 1 frames into Studio

Follow `studio/CONTRACT.md`. Board: `projects/thoda-waqt-hi/board`.
Load these skills first: `reel-art`, `reel-expression`, `continuity-check`. Generate with `scripts/codex_image.py`
(jobs file with `"board": "projects/thoda-waqt-hi/board"`, `out` = the slot path `projects/thoda-waqt-hi/board/frames/<id>.png`,
and a one-line `note` per job). Aspect 9:16 unless a panel note says otherwise. At most 6 jobs at once.

## Read
- `projects/thoda-waqt-hi/board/konte.json` (the cuts, panels and notes), `DETAILS.md` (floor plan, real-life details,
  the last frame's head position), `S1-PLAN.md`, and `projects/thoda-waqt-hi/script.md` Scene 1.

## Rules for every prompt
- Characters flat anime cel like `projects/thoda-waqt-hi/refs/lead-sheet-C.png` (clean ink, flat colour, one shadow
  tone); backgrounds painted like `projects/film-01-do-thaliyan/prod/look/LOOK-B-night.png` (blue night, soft haze, one
  warm light pool from the gate lamp). Attach both style refs.
- The boy = the lead: locked face from lead-sheet-C and `brand/characters/lead/master-face.png`; gold eye = his right
  eye = on the LEFT of the picture; brown eye on the right. Average build, no muscle definition. Navy ringer tee with
  mustard collar and cuffs, black shorts, white flip-flops, all soaked dark. NO birthmark on his hand.
- The girl: face never visible, not even a cheek or profile. Back or over-shoulder only.
- NO falling rain streaks drawn (a moving rain layer is added in video). Wetness only: wet hair and cloth, puddles,
  ground sheen, drips, lamp haze. Night in every frame.
- Character at most about half the frame in wides; faces in the upper third; nothing important in the bottom 20%.
- No text, no captions, no stickers, no symbols on him (no sweat drops, no shock lines).

## Order
1. Batch 1 = the three refs of cut `S0-REF` only (`S0-lead-wet`, `S0-girl-back`, `S0-gate`). Then STOP and report;
   Sourabh approves them in Studio before any frame is drawn. The orchestrator tells you when.
2. Batch 2 (only after that go-ahead): one sequence sheet first (all of Scene 1's key moments as panels in one image,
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
