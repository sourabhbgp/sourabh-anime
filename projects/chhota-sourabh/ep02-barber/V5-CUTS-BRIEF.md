# Builder brief B: ep 02 v5 dissolves, safe zones, then assembly (agent `v5-cuts`, Sonnet)

Do not call the advisor. You are a worker: never start other agents. You own `final/build.py` (add a `CUT=v5` path;
the v4 build must still work without it) and new files under `final/v5/`. Do NOT touch `final/open/` (agent
`v5-open`) or `final/mix*.py` (agent `v5-sound`). Load the `continuity-check` and `reel-qa` skills.

## Read first
- `V5-PLAN.md`
- `reviews/QA-V4-TECH.md` (the independent technical QA)
- `final/NOTES.md` (v3 and v4 sections)
- `final/build.py`, `final/timing.json`

## Part 1: fix now (in parallel with the other agents)
1. **Dissolve 03W to 03c (frames 248-253):** two boy heads and four eyes. Sourabh dislikes hard pops ("soft
   transitions"), so the preferred fix is a match: push the end of 03W in toward his face so that his head lands at the
   same place and size as in 03c, then a short dissolve (3 to 5 frames). If a matched push cannot line up, cut hard on
   the push's last frame. No frame may show two heads.
2. **Dissolve 02 to 03W (frames 200-208):** the ghost brush. Same idea: match the brush position and size across it,
   or shorten it to 3 frames, so no frame shows two brushes.
3. **Safe zone:** in 03W (208-248) and 03c (253-272) the brush head sits inside Instagram's bottom 420 px (y > 1500).
   Reframe both shots (crop center and scale, keeping the slow push) so that the brush head AND the boy's face sit
   above y 1500 and below y 250. Check the pickup wide (272-320) and the set-down (392-428) the same way and fix them
   too if the brush is in the zone.
4. **Do not change the pickup smile.** Sourabh asked for it (`BETRAYAL-TEST-BRIEF.md`, addendum).
5. Keep every action cue on its frame: the grip at 282, the strokes at 330/346/362, the set-down at 401. If any shot
   timing has to move, say so.

Proof: for every changed join, a strip of every frame at full width, written to `final/v5/look/joins.jpg`, and a
safe-zone overlay (a line at y 1500) on one frame per shot, written to `final/v5/look/safe.jpg`.

## Part 2: assemble v5 (wait until the orchestrator says A and C are done)
Build `final/render/` with the new opening (`final/open/frames5/`) and your `CUT=v5` fixes, with `timing.json`
rebuilt. Then run the v5 sound scripts that agent C names, and encode:
- `final/out/final-v5-nomusic.mp4`
- `final/out/final-v5-nomusic-clean.mp4`
- `final/out/preview-sarjo-v5.mp4`
- `final/out/final-v5-sheet.jpg`

Use the same ffmpeg command and settings as v4 (see `NOTES.md`). Run blackdetect, freezedetect and loudness on the
preview (-14 to -16 LUFS).

Write what you did in `final/v5/NOTES.md`. Reply with one line after Part 1 and one line after Part 2. Time box Part
1 about 45 minutes.
