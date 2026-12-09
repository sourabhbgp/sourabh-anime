# Reel 14 Darwaza: independent VISUAL/technical QA of the whole reel (r14l), report only

Never call the advisor. You did not build this. Load `reel-qa` (follow it fully) and `continuity-check`; for faces
`reel-expression`; hands `hand-action`. Video: `video/r14/darwaza-r14l.mp4` (about 2:21, the whole reel, hook to the last
picture). Context AFTER your first watch-through: `script-roman.txt`, `director/BEATS-scene*.md`,
`director/EMOTION-PACING.md`, `video/r12/CHECK.md`, `video/r13/CHECK.md`, `video/r13/CHECK.md` (builder's own check: read
last), `board/frames/`. Earlier QA: `reviews/r13/qa-visual.md` (read AFTER your pass; say what is still open).
Sourabh, watching r10: "I have seen lots and lots of issues": many places look like a still IMAGE, not video; where
things are merged (dissolves, joins, pasted parts) it does not look good; transitions are not proper; small things
everywhere. So check EVERY frame, with extra weight on:
- **Still-image feel:** every stretch longer than about 1.5 s where nothing but the slow push moves (list them all with
  time and length). Under speech, a face with only a mouth moving and nothing else alive counts.
- **Merges:** every dissolve and dip frame by frame at 2x (ghosts, two noses, a hand in two places, a body half there),
  every pasted part (mouth, hand, head) for seams, colour or sharpness steps, wobble.
- **Transitions:** every cut and scene join: does it flow (match on action, eye line, sound lead) or jump? Pops with no
  easing, camera speed jumps between shots, size jumps.
- Black/frozen/flash, camera (one slow even push per shot), lip flap at phone size on every talking shot, say-see sync,
  hands and contact, continuity across every cut and across scenes (ages 30/48/55/68, Beta child/25/30/45, the shoes,
  the trolley, the switch, the door side, light/era), true scale, faces at 360 px with the approved emotion, safe zones,
  anything cheap or wrong; any shot that feels rushed or too long.
Do NOT fix anything. Write `reviews/r14l/qa-visual.md`: PASS/FAIL, every issue with timecode, severity (must/should/nit)
and the exact fix; a separate table "still stretches" (time, length, what could move). Reply with the verdict + counts +
path. STOP.
At the end of your report give the picture a score 1-10 as a first viewer would feel its craft (gate 7.5) and the 5 changes that raise it most.

## Sourabh (2026-12-08): "everything tested frame by frame: smooth, aligned, proper"
Scripted checks run on EVERY frame (all ~4243, never samples): consecutive-frame difference with the push removed
(any jump, pop, shake or misregistered swap: list frame numbers), flicker/flash, freeze, black, and registration
(ECC) on every swap. Then LOOK, frame by frame at full size, at every frame the scripts flag, every cut (-6..+12),
every dissolve/wipe/dip, every pasted region (mouths, hands, heads: seams, halos, edges) and every drawn in-between
sequence (door, bow, hand off the switch, head lift, waves, boys). Say in the report how many frames were scanned by
script and how many you looked at by eye.

## Since r13 (read after your first pass): `video/r14/R14H-REPORT.md` .. `R14L-REPORT.md` (r14i-l: the opening cut 16 s,
scenes 5-10 trimmed, the scene 6 fall restored, mouths re-laid in scenes 5, 8, 9).
## Sourabh on r14l (2026-12-09): at 2:03 (scene 10, old Mummy with the pallu, talking) "the lip syncing still looks off,
and the overlap and everything does not align". Check that shot and every other talking shot by eye at full size,
frame by frame, even where the builder's scan said clean. Rank every issue so the fix list can be made from your report.
