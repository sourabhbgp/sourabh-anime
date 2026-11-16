# QA brief: Scene 2 v9, picture AND sound, thorough (independent)

Worker (QA). Never call the advisor. Do not commit. Do not edit the project: review only. Load `reel-qa`, `sound-mix`,
`sound-sfx-comedy` (sync of foley to picture), `continuity-check`.

## Inputs
`anim/S2/S2-slideshow-v9.mp4` (+ 30 fps), `anim/S2/REPORT-v9.md`, `REPORT-v7.md`, `REPORT-v8*.md`, `S2-TIMING.md`,
`anim/S2/step2/README.md` (the in-betweens), `anim/S2/sobs/REPORT.md`; audio `audio/S2/timing.json`, `audio/S2/SOUND.md`,
the mix scripts in `audio/S2/`; frames `board/frames/S2-*.png`.

## Sourabh's notes (check these hardest)
1. "The in-betweens do not look good." For EACH drawn move (head lift 11b>11c, door 13a>a1>a2>13b, hand rise 14a>14b,
   hand settle + fingers 14b>14c, lean 16a>16b>16c) look at every frame at full size and at phone size: what exactly is
   wrong (pop, wrong arc, uneven spacing, drawing changes between frames: face, hair, saree, hands, sizes, light, a
   frame held too long or too short, motion too fast for the scene's calm). Say per move: KEEP, FIX (how), or DROP and
   go back to a soft cut / blink.
2. "Some background sounds do not align, like the door." Every sound event against the picture, frame-accurate: her
   steps outside (should stop when she reaches the door), the latch, the hinge while the door moves half open, the
   door full open (sound on the a>a1>a2>b swing), the bangle clicks, her steps in, the bed creak as she sits, her
   hand/cloth, his breath, swallow, catches on the shoulder hitches, her breath. Give the offset in frames for each and
   the exact fix (move sound to t, or move picture).
3. Everything else from the reel-qa checklist (joins, freezes, sizes, hands, the window view constant, the match cut,
   loudness, clicks, dropouts, mono).

## Output
`anim/S2/QA-v9.md`: a table of every issue (time, severity, what, evidence frame/strip path, exact fix), ordered by what
a viewer notices first, with the in-between verdicts and the sync table. Report in 4 lines, stop.
