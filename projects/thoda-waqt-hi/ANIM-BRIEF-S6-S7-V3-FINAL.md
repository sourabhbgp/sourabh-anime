# Brief: Scenes 6+7 v3 FINAL build + the full film (worker "build67b", Opus). Never call the advisor. Do not commit.
Everything for the last scene is approved. Build it and then the whole film. Read `anim/S6-S7/NOTES-SOURABH-v2.md`
(every APPROVED line is final; the notes list what he rejected), `anim/S6-S7/build_s6s7.py`, `layers_s67.py`,
`hook.py` usage in `anim/S6-S7/moves/walk/REPORT.md`, the earlier prep brief `ANIM-BRIEF-S6-S7-V3-BUILD.md` (the old
builder build67 already placed P4-P6 + S7-03x-v2 and re-measured layers: check `anim/S6-S7/work/v3-dry.mp4`, its code
changes in build_s6s7.py / layers_s67.py, and reuse them).
v3 =
1. AUDIO (approved): `audio/S6-S7/S6S7-v5-E1.wav` with `timing-v5-E1.json` (short laughs; one-bar music splice;
   the piece's TRUE final chord lands on the house wide at 16.82; end 19.40). Picture follows this clock.
2. S6-01 walk + gate: the approved video-model walk, raw (`moves/walk/`, hook only=["walk"]).
3. S6-02 .. S6-04: as v2 (unchanged).
4. S7 kitchen 9.0-12.6: the approved GIF v2 (`anim/S6-S7/kitchen/gif2/`, see its READY.md for the hook; wait for it).
   Builder flame/steam/bulb layers re-measured on P1.
5. The ending = `anim/S6-S7/DIRECTOR-SHORTER.md` option A, re-timed to the E1 audio: P4 two-shot laugh (12.6-13.3,
   eyes open, laugh mouths on the shorter laughs), lean P4 > P5 at 13.3, P5 still to 14.0, slow pull back on P5 from
   14.0, dissolve P5 > X (`anim/S6-S7/kitchen/frames/S7-03x-v2.png`, the house from across the lane, window warm,
   eyes open) over 15.0-16.0, X pulls and STOPS on the final chord at 16.82, then the last hold to 19.40 (rain/window
   alive, eave drip(s) as the mix), 6-frame fade on the last frame. P6 is NOT used. No old S7-0x plate anywhere.
Render `S6S7-v3.mp4` + `-30fps` + `S5S6-join-v3.mp4`; scripted QA (loudness, black/freeze/flash, every mouth line,
joins); a 2 fps contact sheet; `REPORT-v3.md`; put it on http://127.0.0.1:8771/S6-S7/watch.html. Report in 2 lines
(that is the moment Sourabh watches). Then the FULL FILM: `anim/JOIN/join_s1_s7.py` (`ANIM-BRIEF-JOIN-S1-S7.md` step
2) with S1 v11, S2 v13, S3 v5d, S4 v4, S5 v5, S6+7 v3 (the approved S1-S5 join is `anim/JOIN/thoda-waqt-S1-S5.mp4`;
read JOINS.md): 24 + 30 fps, full scripted QA, update `anim/JOIN/REPORT.md`, `JOINS.md`, watch.html. Report in 2 lines.
No Modal. One heavy render at a time (16 GB Mac).
