# Brief: full QA of Scenes 1-5 (worker "qa15", Opus). Never call the advisor. Do not commit. REPORT ONLY, change nothing.

Sourabh (20:4x): Scenes 1-5 are final and joined. Run the whole QA on them so nothing is missed before posting.
File: `anim/JOIN/thoda-waqt-S1-S5.mp4` (24 fps; built 17:38 from S1 v10, S2 v12, S3 v5c, S4 v4, S5 v2: confirm with
`anim/JOIN/JOINS.md` / plan-s5-24.json) and its `-30fps` twin (the one Edits imports: check it matches).
IGNORE: the missing background music in Scenes 1 and 2 (it is added later in Edits; the gaps where it will sit are
expected). Everything else is in scope.

Load the `reel-qa` skill and follow it fully (technical + frame by frame), plus: `continuity-check`, `sound-mix`,
memories mouths-frame-by-frame, cut-inside-blink, eyes-open-laughing, hands-full-size-check, tension-faces-smooth-
transitions, soft-transitions-slow-zoom, no-footsteps, audience-readable-type, no-sticker-info, narrator-ending.
Read `projects/thoda-waqt-hi/script.md`, each scene's FINAL.md (`anim/S3/FINAL.md`, `S4/FINAL.md`, `S5/FINAL.md`),
`anim/JOIN/REPORT.md` (what was already checked; re-verify, do not trust).

Check at least:
- Technical: resolution, fps, codec, duration, black/frozen/flashing frames, dropped or doubled frames, A/V sync.
- AUDIO QA: integrated loudness and true peak (target about -14 to -16 LUFS, peak under -1 dBTP), dialogue level
  scene to scene (within ~1 LU), clipping, clicks/pops at every join and cut, dropouts, silences that are not designed,
  room tone never missing under a cut, no looped hum, no footsteps, voices: right character, right take, nothing cut
  off, breaths/cries placed; SFX on picture; music (Scenes 3-5: Simple Duet) smooth, no jumps, ducks under lines;
  mono and phone-speaker check (summed mono level, harsh highs).
- Picture: every cut and dissolve (no flash, no jump), say-see sync and lip sync line by line (frame strips), blinks
  only at changes, eyes, hands at full size, continuity (who holds what, clothes, props, set, light), faces in
  emotional beats, framing and Instagram safe zones (top ~14%, bottom ~20%, right rail), the Scene 4 Devanagari title
  (spelling, readable on a phone, in the safe zone, no em-dash), any text on screen.
- Anything else the skill lists or you think a viewer would notice.

Deliver `anim/JOIN/QA-S1-S5.md`: PASS/FAIL table, then every issue with timecode, scene, severity
(blocker / should fix / nice to have), a frame or strip path as proof, and the exact fix. Contact sheets in
`anim/JOIN/work/qa15/`. Mac has 16 GB: no parallel heavy jobs (another worker may render). Report in 4 lines.
