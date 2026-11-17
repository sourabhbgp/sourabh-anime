# Brief: prepare Scenes 6+7 v3 build (worker "build67", Opus). Never call the advisor. Do not commit.
Everything for the last scene is approved; two video pieces are being finished by other workers. Prepare the v3 build
NOW so it renders the moment they land. Builder: `anim/S6-S7/build_s6s7.py` (+ `layers_s67.py`, `timing-v2.json`),
his notes `anim/S6-S7/NOTES-SOURABH-v2.md` (all items; APPROVED lines are final).
v3 = v2 with:
1. S6-01 walk: `moves/walk/` via `hook.install(B, only=["walk"])` (worker wface is replacing its faces; use whatever is
   in `moves/walk/frames/` when you render).
2. S7-01 kitchen 9.0-12.6: `moves/kitchen/` via `hook.install(B, only=["kitchen"])` (worker kvid finishing). Its
   REPORT says the builder's FLAME_BOX / STEAM / bulb layers for S7-01a sit at the OLD plate positions: re-measure them
   on `anim/S6-S7/kitchen/frames/P1.png` (the room under the motion) and fix.
3. New approved frames replace the old S7 plates: P4 (two-shot laugh, 12.6) replaces S7-02a/b, P5 (head on shoulder,
   13.5) and P6 (wide hold, 14.4) replace S7-03a, `kitchen/frames/S7-03x-v2.png` replaces S7-03x (window shot, eyes
   open). Keep v2's cut times and dissolves (timing-v2.json), the camera moves, the laughs' mouth charts (re-place the
   mouth boxes on the new faces; mouths/eyes only, head locked), the lean = a soft cut P4 > P5 on the action. Nothing
   of the old S7-0x plates may show.
4. Re-check every motion layer (`FACES` masks, steam, flame, drips) against the new frames' positions.
Do it now with the current files: a dry render of 9.0-21.0 at half size (`work/v3-dry.mp4`) to prove the placement;
then WAIT until `moves/kitchen/REPORT.md` says the fix is done AND `moves/walk/REPORT.md` has the face-source list
(check every 2 min), then render `S6S7-v3.mp4` + `-30fps` + `S5S6-join-v3.mp4`, scripted QA (loudness, black/freeze/
flash, mouths), `REPORT-v3.md`. Then run the full film per `ANIM-BRIEF-JOIN-S1-S7.md` step 2 with Scenes 6+7 = v3.
16 GB Mac: one heavy render at a time (a QA worker is reading the S1-S5 file). Report in 4 lines.
