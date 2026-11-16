# Art brief: Scene 1 re-cut, first batch (3 pictures)

You are a worker agent (art). Never call the advisor; if stuck, report and stop. Do not commit.
Follow `studio/CONTRACT.md`. Board: `projects/thoda-waqt-hi/s1-recut`. Load the skills `reel-art`,
`reel-expression` (S1-03a is a face edit) and `continuity-check` before writing any prompt.

The plan: `projects/thoda-waqt-hi/anim/S1/RECUT-PLAN.md` (approved by Sourabh). The three slots and what each shows:
`s1-recut/konte.json` (read every panel note). Approved refs and frames: `projects/thoda-waqt-hi/board/frames/`
(S0-lead-wet, S0-girl-back, S0-gate, S0-street; S1-03c, S1-03hb, S1-08a). Set, light and wardrobe:
`board/DETAILS.md`. Faces: `board/FACES-S1.md`. Lessons: `projects/thoda-waqt-hi/LEARNINGS.md`.

## Draw

1. `S1-03a`: an EDIT of `board/frames/S1-03c.png`: only the eye region (before the blow: eyes open, fixed on her,
   brows barely lifted, no glassy shine, lips closed). Everything else pixel-identical in intent. Use the
   "head locked, features only" method (memory: paste only eyes/brows; never redraw the head). Must match S1-03c so a
   12-frame dissolve between them shows ONLY the eyes changing.
2. `S1-03hc`: an EDIT of `board/frames/S1-03hb.png`: only her (a small shrug, umbrella shaft tipped a few degrees,
   a few drops across his fingers). His hand untouched. Face never shown.
3. `S1-09seq`: ONE sequence image (16:9, 6 panels a to f, same camera in every panel), from `S1-08a` + the lead and
   gate refs, as the panel note says. This is the plan for the one-take collapse; it goes to Sourabh before any
   full-size frame. Same camera and set in every panel; only he changes; keep his build (average, oversized black
   tee, black shorts, flip-flops, phase-2 face, long wet hair over the eyes when bowed).

Use `scripts/codex_image.py` with `"board": "projects/thoda-waqt-hi/s1-recut"` and `out` = the slot
(`projects/thoda-waqt-hi/s1-recut/frames/<id>.png`), with a one-line `note` per job, reference images attached (the
base frame first). Draw 1 and 2 first (small), then 3. Self-check each against its panel note and the continuity
check (right person, right side, the action, nothing else changed) before leaving it; a failed self-check gets one
redraw, then report it. Close any ChatGPT tab you open.

Then STOP and report in under 8 lines (what landed, anything unsure). Sourabh reviews in Studio; his rejects come
back to you as a round.
