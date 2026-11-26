# QA brief: ep 01 "Ghar Ka Naya Boss", step 1 render (2026-11-27)

Do not call the advisor. You did not build this and you never edit the project. Be hard: Sourabh found things himself
("when he is showing the one finger, in the zoomed, why do we need that... many places small things, voice and frame")
and wants every problem found before he looks again.

## What it is
`projects/chhota-sourabh/ep01-boss/step1/out/step1-v2.mp4` (v2, after the first QA round): STEP 1 = the 19 approved storyboard frames on the
approved audio with camera pushes and transitions only. By design it has NO lip sync, blinks or drawn in-betweens yet
(that is step 2): do not fail it for those, but list where step 2 must add motion and which shots will read as a dead
still even with them.
Sources: his script and shot table `SCRIPT-SOURABH.md`, `script-roman.txt`, audio timing `audio/timing-A2.json` (audio `audio/A2-bholu.wav`, 1.41 s trimmed after the boss line) (beats
with word times, shots, SFX cues, music), the motion plan `MOTION-PLAN.html`, the builder `step1/build.py`, the frames
`board/frames/S1-*.png`, board notes `board/BOARD-NOTES.md`, the approved refs in `brand/characters/chhota-sourabh/`.

## Round 2
The first round's reports are `reviews/qa-*-step1-v1.md`; the fixes made are in `board/FIX-v2-NOTES.md`, `FIX-BRIEF-BOARD-v2.md`, `AUDIO-FIX-BRIEF.md`. Judge v2 fresh, then confirm each v1 issue is fixed or not. Write your report as `reviews/qa-<tech|visual>-step1-v2.md`.
