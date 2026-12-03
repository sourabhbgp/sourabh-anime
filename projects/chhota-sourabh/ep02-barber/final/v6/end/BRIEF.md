# v6-end: the ending, shorter and lighter + every later face in the v6 hair (time box 55 minutes)

Read `../PLAN.md` and `../../../V6-BRIEF.md` (points 2, 7, 8) first. Load skills `reel-art`, `reel-expression`,
`continuity-check`. Do not call the advisor, do not start agents.

## Part 1: faces after the opening carry the v6 hair ("lots of hair", drawn as hair)
v5 did this in `final/v5/faces5.py` (11 faces: 03W, 03c, FA, FA-happy, FA-sad, FB-*, FC-down, FD-up, 08r1, 08r2):
old hatch clumps thinned + 26 clippings. The clumps still read as scars or dirt (see `../../render/f0480.png`).
v6: each face CLEAN of the old clumps (use the cleanest source you can find per face: `betrayal-test/v2/reg`, `draw`,
`board/frames`; where the clump is drawn into the art, remove it with a Codex in-place edit "clean skin, change nothing
else" or a local skin fill if invisible), then the new hair from `../hair.py` + `../hairmap.json` (PLAN; ready about
20 minutes after the start: do Part 2 drawings first). Write `final/v6/end/faces6.py` (re-runnable; it writes the
haired faces where the builds read them, in NEW folders, e.g. `final/v6/frames/` and `betrayal-test/v2/reg6/`; do not
overwrite v5 files) and rebuild the shots that use them: 03W, 03c (through `final/build.py`'s v5 path or a copy), A,
C, D, E (through `final/v5/build_betrayal5.py` or a copy with a `HAIR=v6` branch). B is being redrawn by v6-arm: skip it.
Per face choose the `skip` list (hairs that would float off a turned head or cross an open mouth or an eye).

## Part 2: the ending (frames after B)
- Trim 1.5 to 2 s: v5 has C 36, D 27, E 36, 08r1 40, 08r2 46 = 185 frames. v6 target about 134: C 30, D 22, E 22, last
  shot 60; **08r1 (the front close-up with tears) is dropped.** The second "kaahe ghabraaye" lands at P+178 = 50 frames
  after B ends: put the cut to E on it (plus or minus 2 frames).
- **Eyes brimming, nothing spilling:** no tear on any cheek or hanging under a lid in D, E or the last shot. Wet shine
  inside the eye only (a bright waterline along the lower lid, bigger highlights). In-place edit of each face that
  shows a drop; state in NOTES which files you edited.
- **End on the cute hurt look** (08r2: the barber cuts on, cold, eyes on his work; the boy's eyes slide away, small
  pout). If time allows after everything else passes, add the button: in the last second he gives one small defeated
  "pff" at the hair on his nose (mouth round for 8 frames, feature paste on the locked head) and nothing moves; then
  the hard cut to the loop. Keep the cold soft snip in the last shot (give its frame in timing.json).
- Keep: brush head above y 1500, kada LEFT, one brush, hard cuts only (no two-head dissolves).

## Deliver
`final/v6/end/frames/f0000.png ..` = C, D, E and the last shot in order (1080x1920), plus re-haired
`final/v6/end/pre/` = the 02, 03W, 03c and A frames (96 + 48 frames, in order) for the join; `timing.json` (`shots`
with start frames, `setdown`, `bounce`, `snip_soft`, `blow` if any, all relative to your first frame, and the same for
`pre`); `NOTES.md`; `look/strip-360.jpg`. Full size and 360 px check of every changed face. Reply with one line.
