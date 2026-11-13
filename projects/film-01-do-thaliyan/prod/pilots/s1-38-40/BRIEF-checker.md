# Brief: CHECKER (read-only) for film-01-do-thaliyan, pilot s1-38-40

Load the `continuity-check` skill and follow it. Repo `/Users/sourabh/Desktop/sourabh-anime`. You NEVER generate or
edit images, prompts or files other than your report. Do NOT call the advisor tool. No em-dashes.

Facts: stage sheet `projects/film-01-do-thaliyan/board/STAGE-SHEET.md`, ledger `projects/film-01-do-thaliyan/board/LEDGER-S1.md`
(rows S1-38 and S1-40), plan `projects/film-01-do-thaliyan/director/PRODUCTION-S1.md` (rules section 0, rows S1-38 and
S1-40 in sections 1 and 2, CU-M in 3A: the plan overrides the stage sheet where they differ, e.g. CU-M has no bulb),
masters `projects/film-01-do-thaliyan/prod/look/AMMA-colour-sheet.png`, `prod/look/LOOK-A-face.png`,
`prod/look/LOOK-B-morning.png`, board key frames `board/frames-ek/S1-38-P1.png`, `board/frames-ek/S1-40-P4.png` (open them first).

Items to check, all under `projects/film-01-do-thaliyan/prod/pilots/s1-38-40/`: `CU-M.png`, `FF-base.png`,
`sheet1.png`, `sheet2.png`, `sheet3.png`, `sheet-hair.png`, `sheet-throat.png`; and the render
`projects/film-01-do-thaliyan/render/pilot-s1-38-40.mp4` (266 frames, 24 fps; S1-38 = frames 0 to 107, S1-40 = 108 to 265).
Step every change frame by frame with ffmpeg for Q9 and Q10 (write frames only to your scratch folder): blink 63 to 70,
stiffen 69 to 80, mouth sinks 135 to 150, cheeks drop 181 to 196, eyes lower and lips press 202 to 215, swallow 228 to
240, hair strand 14 to 37 and 244 to 265, the cut 106 to 110, and the long holds. The timeline as built is in
`prod/pilots/s1-38-40/NOTES.md`.
Questions: 1 to 10.

Write `projects/film-01-do-thaliyan/prod/pilots/s1-38-40/CHECK-r1.md`: one line per FAILED item (id, Q, what you see,
fix: single-region edit / redraw cut / switch method), then counts per question and files opened at full size. Print `CHECK DONE`.
