# Second half fix round 1 (worker brief). Your part is in your prompt.

You are a worker agent. Never call the advisor; if stuck, write it and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Read `qa/HALF2-V1-VISUAL.md`, `qa/HALF2-V1-TECH.md` (all
issues with timecodes and fixes), `s456anim/out/V1-REPORT.md`, `HANDOFF.md` lessons, `S456-DECISIONS.md`.
Images: Codex is OFF. New images go into `imgqueue/` as job files named `p2-<id>.json` (codex_image.py format;
refs: plate first); a Chrome agent makes them and writes `.done`. Keep each batch small (it is one Chrome agent).

- **Part DRAW** (new drawings): VISUAL #1 the Scene 6 crying close must be framed like the reference (his head about
  40% of the frame width, the tears readable on a phone): redraw the S6-01 plates tighter (all wet stages, same
  face, no red) and redo shot 61's drawings on them, OR if a clean digital push-in from the existing drawings keeps
  them sharp at 1080 wide, do that instead and say so; VISUAL #2 / TECH #1 the last shot contradicts 61 (box closed,
  hands on the lid): S6-02 plates must show the dabba OPEN with food partly eaten, lid flat on the left, consistent
  with 61; VISUAL #5 the top-view lid lift (42) hands in long grey sleeves: his short-sleeved beige shirt, bare
  forearms, like S1-01/S2-01; any other drawing item in the reports. When done write `s456anim/out/DRAW-FIX-DONE`.
- **Part BUILD** (lead): VISUAL #3 the double heads in the 62 to 63 dissolve (register the two plates or cut
  instead); VISUAL #4 the bully's sit-back in three hard steps with the box sliding (in-betweens or a softer
  timing; keep the box fixed); TECH #4 the music rests under the key crying line and the other two (bridge like
  `build_half1.py`, re-measure: no dip over 6 dB under the running level); TECH #2 the full reel must use HALF1-v3
  (FULL-v2 already does: confirm); every other build/sound item; then, after `DRAW-FIX-DONE`, render
  `s456anim/out/s456-step2-v2.mp4` and `media/full/FULL-v3.mp4` (HALF1 as it stands then + part 2 v2, the rebuilt
  full mix), checked frame by frame.
Report `qa/HALF2-FIX1-<PART>.md`. Reply with one line.
