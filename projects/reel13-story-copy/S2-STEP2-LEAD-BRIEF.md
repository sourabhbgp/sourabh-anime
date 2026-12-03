# Scene 2 step 2 (lead builder brief): set up, plan, then build camera + motion design + assembly

You are a worker agent (lead builder). Never call the advisor; if stuck, write it in your notes and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Sourabh approved Scene 2's 10 frames, the voices, the mix
and the day-two transition (preview `projects/reel13-story-copy/media/preview/S1S2-preview.mp4`). Now Scene 2 gets
step 2 exactly like Scene 1 got it (Scene 1 FINAL = `s1anim/out/s1-step2-v4.mp4`): lip sync, blinks, drawn
in-betweens for every action, and motion design (camera moves, dissolves, rain, light, parallax), copying how the
reference moves (`ref/dl/ref.mp4` 27.9 to 54.4, band crop `crop=1080:608:0:654`).

The orchestrator splits the work: YOU own setup, the plan, camera, overlays, assembly and renders. Two drawing
agents (A and B, started by the orchestrator after your phase 1) draw the in-shot motion into `s2anim/shots/0N/`.

## Read first (Scene 1 is the model; copy its method, do not reinvent)
`projects/reel13-story-copy/s1anim/`: `MOTION-PLAN.md`, `STEP2-BRIEF.md`, all `STEP2-FIX-BRIEF*.md` (Sourabh's notes
on v1 to v3 and how they were fixed: they are the rules now), `build.py`, `timing-s1.json`, `shots/0*/seq.json`.
`HANDOFF.md` (his lessons list), `scene2.html`, `media/s2/S2-cues.json`, `media/s2/REPORT.md` (line and sound
times), `media/s2/stems/S2-voice.wav`, `s1anim/day2_transition.py` and `s1anim/out/day2-transition.mp4`.

## Phase 1 (then STOP and report)
1. `projects/reel13-story-copy/s2anim/`: copy and adapt `build.py` (shot table, MOVE, RAIN boxes, paths, the
   Scene 2 mix as audio), `timing-s2.json` (shots, line words, sound hits from the cues), `MOTION-PLAN.md` (same
   table format as Scene 1: per shot the camera, the drawn motion with times, the overlays, each copied from the
   reference's same moment; drawings needed per shot with a count), and `STEP2-BRIEF.md` for the drawing agents
   (Scene 1's brief adapted, with every Scene 1 fix-brief lesson folded in).
2. Propose the split: agent A gets which shots, agent B which (balance the drawing count; lip-sync shots 02 and 03
   and the class reaction 04 are the heavy ones).
3. A camera-and-overlays-only render (no drawn motion yet, plates only): `s2anim/out/s2-step1.mp4` with the Scene 2
   mix, so the camera moves can be checked early.
Reply with one line: "phase 1 done", the split, and the step-1 render path. Then wait for the orchestrator.

## Phase 2 (when told)
Assemble the drawing agents' `seq.json` shots, render `s2anim/out/s2-step2-v1.mp4` (`.venv-parler/bin/python
projects/reel13-story-copy/s2anim/build.py <name>`, about 7 min), also the joined Scene 1 v4 + transition + Scene 2
version, and check them frame by frame yourself (every cut, every mouth on its line, hands, no shimmer, no paste box).

## Rules
Same as Scene 1 (see its briefs): head locked on talking shots, mouths only on their own lines and closed in
silences, no part warps, no cloth or hair flutter indoors, no video models on faces, every drawing an in-place edit
of the approved plate (outside the moving region pixel-identical), hands at full size, the boy's RIGHT eye GOLD on
the picture LEFT, poor and matte. Keep Scene 2's timing exactly (its mix is approved).
