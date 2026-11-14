# Brief: CHECKER (read-only) for film 02 hook v4 render

Load the `continuity-check` skill and follow it. Repo `/Users/sourabh/Desktop/sourabh-anime`. You NEVER generate or
edit images, prompts or files other than your report. Do NOT call the advisor tool. No em-dashes.

Facts: stage sheet `projects/film-02-mummy-birthday/STAGE-SHEET.md` (section "Kitchen: floor plan", LOCKED), ledger
`projects/film-02-mummy-birthday/director/HOOK-LEDGER-v4.md`, the plan `projects/film-02-mummy-birthday/director/HOOK-PLAN-v3.md`
(shot list; the calling shots are now from the ARCH camera per the stage sheet), build script
`projects/film-02-mummy-birthday/video/cuts/hook-v3/build_hook.py` (what is pasted where).
Render: `projects/film-02-mummy-birthday/video/cuts/hook-v3/out/hook-v4.mp4` (13.9 s, 334 frames). Shots: K1 0-65, K2 66-119,
K3 120-165, K4 166-201, K5 202-261, K6 rewind 262-309 (rewind 262-297, clock 298-309), K7 calendar 310-333.
Questions 1 to 10. Step EVERY frame of every change with ffmpeg (stir loop, mouth flap, face states, release, fall, bounce,
splash, rewind, clock hands); for Q9 and Q10 measure frame-to-frame differences outside the moving part in each shot
(they should come only from the camera move), and look for ghosts, seams, mask edges, shimmer, vibration.
Write `projects/film-02-mummy-birthday/director/CHECK-hook-v4-render.md`: one line per FAILED item (frame range, Q, what
you see, fix), then counts per question and what you opened. Print `CHECK DONE`.
