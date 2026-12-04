# Reel 14 Darwaza: build hook + scene 2 + shoe time jump + scene 3, new emotional pace + score (r4), then STOP

Never call the advisor. Time box: 90 minutes. Lean: no QA/judge agents; check your own render (below). Every frame
used is APPROVED by Sourabh (2026-12-04 night); do not draw or edit any image. New file names only (never overwrite).

## Read first
`director/EMOTION-PACING.md` (APPROVED: section 4 is the clock, section 5 the music), `sound/score/NOTES.md` +
`score_v1.wav` (the bed; retime it with `build_score_v1.py` if the picture clock moves), the r3 builds and notes
(`video/hook/build_short_r3*.py`, `video/s2/build_s2_r3*.py` + NOTES, `video/s3/build_s3_r3.py` + NOTES), voice
`voice/s2/`, `voice/s3/` (+ s3.json), HANDOFF.md last sections. Skills: `sound-mix`, `cinematic` (frame space),
memories: soft transitions + slow push on every shot, smooth music, emotion = held frames.

## Changes from the r3 cut (approved)
1. Hook: as approved, +0.7 s still on the H9f floor face before the bloom.
2. Scene 2: retimed per section 4 (02d her laughing face held 2.0 s; +0.6 s silence after the bell dies). The shoes
   shot now uses `S2-04b` (smaller school shoes) instead of S2-04, held 3.0 s with a slow push centred on the shoes
   (never drifting right: the side-lying sneaker later sits near Instagram's right buttons).
3. Time jump (replaces S2S3-a*/s* and the old S3-00): soft fade S2-04b > `S2S3-b1` (same camera, registered; warm
   afternoon > cool morning), then `S2S3-b2` (foot in the sneaker) > `S2S3-b3` (steps toward the door with the
   trolley) under his "Mummy, flight chhoot jayegi!" (rushing). One continuous push across the jump. Score alone over
   the fade (rise 2), cab idle fading in, honk as he steps.
4. Scene 3 new order: S3-01a over her shoulder (he at the threshold with the trolley, honk): "Beta, ek baar gale
   toh..." > `S3-02f` her arms open, hope stalling > his hand to her feet (S3-02b/02c): "Pahunch ke phone karta hoon"
   > `S3-03a` arms open on the empty step 2.5 s > SLAM > `S3-03c` dissolving in to `S3-03c-cu` (2.2 s, lane + idle
   only, score rise 3) > `S3-03b`/`S3-03b-m-closed` tease with lip flap "Aaoge toh ghanti aaram se bajana!" > cab
   S3-04f/04g/04c "Bilkul nahi! Jab tak daantogi nahi," > "ungli nahi hataunga!" on `S3-05a` > `S3-05b` dissolving in
   to `S3-05b-cu` > `S3-05c-cu` (features dissolve) with ONE soft `S3-05c-catch-cu` open-close, hold 3.5 s, slow push
   only, score swell > 12-frame dissolve out to black/next scene (scene 4 not built yet: end on 1.0 s of black with the
   score tail). Split "03-beta-flight" at its pause if it holds both of his lines. If the order breaks lip sync,
   timing logic or continuity, fix the timing, do not redraw; report it.
5. Score: `score_v1` retimed to the final clock, ducked 15-18 dB under speech, ~8 dB under dialogue level in gaps,
   2.5-3 s qsin ramps, never a hard stop; the bell, slam, cab, honk on top. Loudness like reel 13 (-14 LUFS integrated
   target as in sound-mix), true peak <= -1 dBTP.

## Your own check before you stop (write `video/r4/CHECK.md`)
Contact sheet every 1 s; every cut and dissolve frame-stepped (no ghost, no pop, no jump in registered plates); lip flap
on the tease against the voice; the safe-zone sheet (`.claude/skills/reel/scripts/safe_zone_sheet.sh`); loudness and
the music dip table; total length. Fix what fails (one round), then stop.
Output `video/r4/hook-s2-s3-r4.mp4`. Reply in the pane: path, length, 5 lines of check results. STOP.
