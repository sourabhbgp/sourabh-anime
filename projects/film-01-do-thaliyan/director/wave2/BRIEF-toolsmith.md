# Brief: TOOLSMITH, shared library for Scene 1 wave 2 (code only, no images)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit, do not switch branches). Do NOT call the advisor tool. Do NOT start other agents. No em-dashes. Never
`rm -rf` a variable path; temporary files go under a literal `/tmp/s1lib/` path.

## Why
Wave 1 had three builders write three toolkits for the same jobs (about 2,900 lines). Wave 2 builders will import ONE
library and run ONE gate. You write both, once, by taking the best existing code, not by writing fresh.

## Read (code, not images)
- `prod/cuts/G1/g1lib.py`, `prod/cuts/g2/lib.py`, `prod/cuts/g2/comp.py`, `prod/cuts/g2/rb.py`, `prod/cuts/g3tools.py`,
  `video/s1-prod/g3lib/`, `prod/cuts/framecheck.py`, `prod/cuts/render.sh`, one wave 1 cut's comp folder
  (`video/s1-prod/s1-0x/`) to see how a cut is composed and rendered (HyperFrames).
- `director/PIPELINE-REVIEW-independent.md` sections (a) and (b) rows 3, 4, 7.
- Do not open the old toolkits' outputs or images; do not edit any wave 1 folder or pilot folder.

## Make
1. `prod/lib/s1lib.py` (plus small modules if needed): register (align a drawing to the base by features or phase
   correlation), figure-only matte (rembg first if installed in a repo venv, else difference from the empty plate;
   say which in the docstring; a Codex mask image is never used), tone match to the plate, paste through the figure
   outline, comp from a JSON cut spec (layers, timings, camera push/pull, dissolves), render (HyperFrames, 1920x1080,
   24 fps, exact frame count, uses the shared lock `/tmp/s1-render.lock`), strips (a contact strip of chosen frames,
   and 1:1 crops of a box for judging). Base it on the toolkit that worked best for each job; keep it short.
2. `prod/lib/cutcheck.py <cut-mp4> [--spec <cut json>]`: a machine gate that prints PASS or FAIL rows with frame
   numbers: length and frame count against the plan, duplicate or dropped frames where motion is expected, centroid
   and scale drift of the figure between drawings (registration jumps), plate pixels changed outside the figure matte,
   straight-line edges and holes in mattes, tone step at drawing swaps, black or flash frames. Thresholds as constants
   at the top. Writes `<cut>-cutcheck.json`.
3. `prod/lib/METHOD.md` (one page): how a wave 2 builder makes a cut with the library, step by step, and the rules
   that came out of wave 1 (one base drawing per character per camera; every pose an edit of that base pasted through
   the figure outline, split a part off only where the rest does not move; mattes local; image budget; cutcheck green
   before done; judge on 1:1 crops of the changed region plus one strip, never thumbnails, whole frames only first
   and last).
4. If rembg is not installed in a repo venv, do NOT install it; write in METHOD.md that the difference matte is the
   default and tell me in your final line that rembg would need installing (pip, about 200 MB model).

## Acceptance (prove it, write the numbers in `prod/lib/TESTS.md`)
- Run cutcheck.py on all 22 approved wave 1 MP4s in `render/cuts/`: all must PASS (if one fails, either the threshold
  is wrong or it found a real issue; report which, with the frame).
- If any earlier failed versions of a cut survive on disk, run cutcheck on one: it should FAIL on the known issue.
- Rebuild ONE simple approved wave 1 cut (a CAM or LAYERS cut) through the library's comp + render into
  `/tmp/s1lib/` and compare to `render/cuts/<cut>.mp4` (frame difference stats). Close enough to be indistinguishable.
- Keep image reads to a minimum: you are writing code; numbers are your evidence.

## Done
Print `TOOLSMITH DONE` with: files made, line count, test results, and the rembg line.
