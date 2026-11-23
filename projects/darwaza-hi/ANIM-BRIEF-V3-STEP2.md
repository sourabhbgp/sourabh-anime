# Brief: the whole reel, video step 2 (make it alive), split by scene

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or board frames (new drawings go in your
own `projects/darwaza-hi/anim/V3/step2/<scene>/` folder). Sourabh is away: avoid any command that needs a permission
prompt (no rm with globs or rm -rf, nothing outside the repo).

Approved inputs: the audio `audio/V3/darwaza-v3b-mix.wav` + `timing-v3b.json` (reel clock, scenes, cuts, pads,
slow spans, holds), the step 1 build `anim/V3/build_v3.py` + `shots-v3.json` + `darwaza-v3-step1.mp4` (approved by
QA), the frames in `board/frames/` (a few are being fixed right now by the drawers; rebuild picks them up).
Approved method references: Hook step 2 (`anim/H/STEP2-NOTES.md`, `build_step2.py`, `hlib.py`), Scene 1 step 2
(`anim/S1/STEP2-NOTES.md`, `build_step2.py`, `s1lib.py`), the GIF approach for body actions with weight or contact
(`projects/film-01-do-thaliyan/prod/lib/METHOD.md`). Skills: `reel-art`, `reel-expression`, `hand-action`,
`continuity-check`, `reel-qa`. Rules: lip sync with 4 mouths per face, head locked; eyes open when she smiles; blinks
only at changes; no camera shake; no crossfade ghosts where a real in-between is needed; the SLOW beats (timing-v3b
`slow`) are real in-between drawings played slowly, sound already muffled in the mix.

## Who does what (your prompt names your part)
- **builder:** the Hook (redo step 2 on the new frames: lip sync on H-00b "Sourabh?" and H-01b, the run, the trip,
  the knock, the sink) and Scene 3a + 3b + the floor (SLOW 2: her shoulders at the bell; the foot pushing the box; her
  comb and plate hands; the floor hold's small changes). You also own the FINAL JOIN (below).
- **builder2:** Scene 1 (re-time the approved S1 step 2 to v3b; S1-04/05/06 are gone; add SLOW 1: her wave slowing and
  hanging as the taxi leaves, real in-betweens) and Scene 2 (lip sync on her two lines, the plate drawn back, the
  bell jump, the hug, the thermometer turned face down, the phone staying at her ear, the slow rise, the box onto the
  stack).
- **builder3:** the end, E1 (the phone shivering, SLOW 3: her hand lifting off the tiles, her broken try at his name),
  E2 (the dissolves, small life only), E3 (lip sync on her three lines, SLOW 4: the naap pats on the sweater, the plate
  push, the palm-down reach, the zoom out kept exactly as step 1 moves it).

## Segments and the join
Each builder renders its scenes as silent segments on the reel clock with 2 s handles on both sides:
`anim/V3/step2/seg-<scene>.mov` (1080x1920, 30 fps, high quality, no audio) plus `seg-<scene>.json` (start, end,
handles). builder joins all segments with the joins exactly as step 1 has them (dissolve lengths from timing-v3b),
muxes the v3b audio unchanged: `anim/V3/darwaza-v3-step2.mp4`, updates `anim/V3/watch.html`, runs `reel-qa` on the
whole reel and fixes what fails (asking the owner of a segment through the orchestrator only if needed: write the
issue into `anim/V3/step2/ISSUES.md`). Each builder writes `step2/<scene>/NOTES.md`.
Report in under 8 lines when your part (builder: the join) is done. Then stop. No em-dashes.
