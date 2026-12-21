# Scene 2 v5, video fix round 1 (orchestrator, 2026-12-19). From `qa/TECH-S2V5.md` (read it: faults A1-A3, B4-B10, with times). Wins over earlier briefs
Never overwrite: approved stills in `board/frames/`, `video/s2v5/*.mp4`, `sound/s2v5/s2-r1.wav`. New files get `-r2` / `v2` names. Workers never call the advisor, start no agents, commit nothing.

## Art (agent s2art): new drawings only, as in-place edits of the approved H / E1 stills (hand-action method: same plate, one shared shoulder, masked, registered; `board/work-s2v5/build.py` and `layers/` show how the stills were made; image jobs `video/s1/workA/img.py`, max 5 refs). Every hand: thumb + four fingers at full size. Folder `board/work-s2v5-r2/`, stills `board/frames/<id>-r2.png` (new ids, add them to Studio as "to review" under their cut).
- B5: 2 in-betweens of the thumb coming down between `S2-H-down2-r1` (chest) and `S2-H-down3-r1` (table): `S2-H-down2a`, `S2-H-down2b`, even steps of the hand path.
- B6: 1 in-between at 1.30: the empty right hand halfway from mouth to table, `S2-E1-handmid` (between `S2-E1-bite` and the master's resting hand).
- B10: the breath: `S2-H-breath` = the final push still (after the builder's clean, take it from `video/s2v5` frame of 14.90 or the cleaned push3 the builder writes to `board/work-s2v5-r2/push3-clean.png`) with shoulders and shawl up about 1 % of frame height, nothing else changed.
- A2 fallback only if the builder reports the push3 patch shows: redraw push3 on a bare table.
Write `board/work-s2v5-r2/ART-REPORT.md` LAST (max 10 lines, with a strip of every new drawing at full size), then stop.

## Builder (s2build): `video/s2v5/S2-v5-r2.mp4` and `video/s2v5/hook-s1-s2-v5-r2.mp4`
1. Now, no art needed: A1 (push2 clean without eating the fingers), A2 (push3 streak and rim stubs; write the cleaned frame to `board/work-s2v5-r2/push3-clean.png` early for the art agent), A3 (Papa's exit, the almirah line over the trousers, video-only patch), B4 (ghost fingertips at 0.90 to 1.30), B7 (thumb drop at 4.85 from the E2 arm ladder, reversed), B8 (fade scene 1's Papa out in the first 6 frames of the melt-in).
2. When `board/work-s2v5-r2/ART-REPORT.md` exists: B5 (down ladder on fours with the 2 new drawings), B6 (handmid held 3 frames), B10 (breath at 16.0, eased in and out).
3. When `sound/s2v5/s2-r2.wav` exists: join with it (else with s2-r1). Same checks as before, scene 1 bit-identical.
4. `video/s2v5/REPORT-R2.md` LAST (max 12 lines, each fault: done or not, with times; check each at 3x).

## Sound (agent s2snd): B9 only. `sound/s2v5/s2-r2.wav` = s2-r1 with the plate scrape +5 dB, peak by scene 14.40, out by 14.55 (on the plate's move: 14.17 to 14.47 in the new picture), nothing else changed (prove: difference outside 14.0 to 14.7 s is zero). Use `sound/s2v5/build_s2v5.py` / stems. `sound/s2v5/REPORT-R2.md` LAST (5 lines).

## Addendum after the blind read (2026-12-19 ~15:00; `qa/blind-s2v5/BLIND-opus.md` 7.0, `BLIND-codex.md` 8.0). Both read the story right
- **Art, new item E (top priority after B5):** Papa's exit 40.80 to 41.45 (scene 11.00 to 11.65) reads as "instantly turns, slides sideways in a fixed walking pose, the cupboard cuts his legs" (Codex: the biggest glitch). Draw a real exit: `S2-E3-turn34` (Papa three-quarter turned toward picture left, bag on the RIGHT shoulder) and 3 stride drawings `S2-E3-step1..3` with alternating legs, feet planted on the floor, legs IN FRONT of the almirah base line, each placed further left; the last half out of frame. Body calm, only legs and arms change by stride. Edits on the E3 plate, figure-only masks (fix round 1 B3 shows how). Use `S2-E3-exit1-r1`/`exit2-r1` only if they still fit between.
- **Builder, after art:** retime the exit to 11.00 to 11.80 (smile and nod hold first, then turn34 3 frames, then each step 4 to 5 frames, position changes ONLY on drawing changes: no sliding). Thumb up for the empty doorway keeps at least 0.75 s before the thumb comes down (move the down start a little later if needed; the hold after the push may lose those frames).
- **Builder also:** C at 37.40 (scene 7.60) the thumb hand grows 25 % on the last ladder step: match its size to the step before. 42.4 to 44.5: check that the rug edge never crosses his wrist (Codex saw it); patch if it does.
- **Not changing (my call, both viewers disagree on it):** the last 2 to 4 s silent hold stays (Codex: "untouched dinner makes the silence meaningful"; Opus: too long). Scene 1 notes (face style, bat pass, 13.2 fingers) stay: scene 1 is locked.
