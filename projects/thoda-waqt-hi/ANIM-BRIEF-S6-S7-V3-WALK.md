# Brief: Scenes 6+7 v3: finish the WALK, QA, then the full film (worker "walk67", Opus). Never call the advisor. Do not commit.

Read first: `anim/S6-S7/REPORT-v2.md`, `anim/S6-S7/build_s6s7.py` (walk lines ~227-247, `IB_PARENT`),
`anim/S6-S7/inbetweens/` (`jobs2.json`, `jobs3.json`, `composite2.py`, `boxes.json`, `fits.json`, `raw/`),
`projects/thoda-waqt-hi/LEARNINGS.md` (last section), memories: wave2-learnings, walk-physics, fluid-inbetweens,
no-video-models, continuity-check skill.

## The problem
v2's walk (S6-01, him walking left to the closed gate, ~0.55 to 1.95 s of the scene) reads as three HELD poses ~0.5 s
each: it freezes mid-stride, then jumps. The previous worker started drawing three PASSING poses (`jobs3.json`:
walk-p1 = 1/6, walk-p2 = 1/2, walk-p3 = 5/6 of the path). `raw/walk-p1.png` and `raw/walk-p3.png` exist (19:36);
**walk-p2 was never drawn.**

## Your job
1. Draw walk-p2 with `scripts/codex_image.py` from `jobs3.json` (only that job). Look at p1, p2, p3 at full size: same
   person, clothes, size, lane pixels untouched, gate closed, reflection under him, five toes/no extra limbs. One
   redraw allowed per bad drawing.
2. Build the walk as a cycle: a > p1 > walk-1 > p2 > walk-2 > p3 > b (contact and passing poses alternating).
   Time it on his steps (the step sounds in `audio/S6-S7/timing.json`; contacts land on the step sounds), each drawing
   held 3 to 4 frames at 24 fps, never one drawing longer than ~0.2 s. His position must advance steadily along one
   straight track (measure the feet x/y per drawing; no backward slip, no size pop; fit each drawing with
   `fits.json`-style alignment). Keep the camera push (1.00 > 1.08) and the motion layers as v2.
3. Render `S6S7-v3.mp4` + `-30fps` (`build_s6s7.py --no-moves --tag v3`, everything else exactly as v2) and
   `S5S6-join-v3.mp4`.
4. QA (reel-qa skill, scripted checks + frames): the walk frame by frame (contact sheet of every frame 0.4 to 2.1 s:
   must read as walking, no freeze, no jump, no double figure, feet on the ground); the reach, bite, "Chal hat" mouth
   (11.01-11.59) unchanged from v2; loudness; no black/freeze/flash. Write `anim/S6-S7/REPORT-v3.md` (walk timing
   chart + contact sheet path + QA result).
5. If the walk passes: run the full film per `ANIM-BRIEF-JOIN-S1-S7.md` step 2 with Scenes 6+7 = v3
   (`anim/JOIN/join_s1_s7.py`): 24 + 30 fps, full QA, update `anim/JOIN/REPORT.md` and `watch.html`.

## Rules
- Time box: 45 min for the walk. If it still reads jumpy after one fix round, STOP and report what you see plus 2
  options (do not start the video model; it is the last option and needs Sourabh's yes).
- Faces and the background are never redrawn: only his figure from the drawings, everything else from the plates.
- Mac has 16 GB: one heavy render at a time.
- Report in 4 lines when done (paths + PASS/FAIL), and the walk contact sheet path.
