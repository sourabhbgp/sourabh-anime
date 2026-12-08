# Build r12: every fix from the r11 reviews (motion, merges, transitions, QA, sound), then STOP

Worker agent: never call the advisor. Time box 4 h. The Mac has 16 GB: render ONE scene at a time, never in parallel
(two art agents run Codex jobs at the same time: keep your memory use low). New names only: `video/r12/build_r12.py`
(from `video/r11/build_r11.py`), `video/r12/darwaza-r12.mp4`, `sound/r12/mix_r12.py`, `sound/score/build_score_v9.py`;
never overwrite r11.
Sourabh (2026-12-08), after r10/r11: many places look like a still IMAGE, not video; merges look bad; transitions not
proper; small things everywhere; "do all the fixes in r12". Emotion keeps its time (no new cuts of emotional beats).

## Read (all of it before coding)
`reviews/r11/motion-plan.md` (sections 1-4: do EVERY row, top 15 first), `reviews/r11/qa-visual.md` (every must and
should; nits if cheap; the "still stretches" table: every stretch gets life), `reviews/r11/qa-audio.md` (every critical,
major, minor), `reviews/blind-r11/judge1.md`, `judge2.md`, `video/r11/CHECK.md`, `BUILD-R11-BRIEF.md` (rules).

## New drawings (two art agents are drawing them now)
`ART-R12-BRIEF.md` (motion-plan drawings: hug squeeze, breaths, blinks, S3-05bc, thumb wipe, sobs, pallu wipe) and
`ART-R12B-BRIEF.md` (QA musts: hand lowered before the age dissolve, colleague walk-in, bump ledger S7/S9, S10-03 door
closed, S10-04 mark, door side + our porch in S10-06/07, door-opening in-betweens, finger drop, hand off the switch,
the bow). They land in `video/r12/art/<id>.png` (+ `board/reviews/r12-art.png`, `r12-art-b.png` when done). Do all
CODE fixes first; then use every drawing that has landed (check every 10 min after the code is done; the art agents'
time box is 2 h). If a drawing never lands, keep r11's version there and list it.

## Decisions already made (do not ask)
- Light/atmosphere layers per the motion plan: leaf light (sunny S2/S3), window light (home 48/55), snow on EVERY
  abroad shot (falling, behind the glass), porch lamp breathing + moths (dusk porch S6/S8/S10), dust motes. Layers are
  composited and pushed with the plate; nothing rotates or warps part of a drawing; parallax only with a real
  foreground object cut onto its own layer.
- Every face-over-face or muddy dissolve becomes what the motion plan says (hard cut on a sound lead, light wipe, match
  cut). The white-out after the hook: shorten to about 0.8 s (blind judges: too long).
- S9 corridor (blind judges' swipe point, 100-110 s): he really walks (the S9-01 cycle, scaled, then slows and stops),
  snow falls, his face reacts as he hears "seedha ghar aana": no shot of him frozen mid-stride.
- Sound: fix scene 9's dead room sound, move the cab honk off her "Beta", duck the score under "Haan haan, tum kaam
  karo", and the rest of qa-audio.md. Hook footsteps: drop the 0.80 s (and 68.63 s echo) slipper slap, keep the toe
  catch (it causes the fall). Music through the door scene: follow the score plan; judge 1 wants it carried through
  120-150 s: give it a very soft bed there, under the voices, never over "aap kaun".
- Pops: every one-frame swap of a story action gets its in-betweens (drawn) or a features dissolve on a locked head
  (8-10 frames), never a whole-head swap.

## Check (yours), as r11's CHECK.md, plus
Optical-flow motion per shot with the push removed (as qa-visual did): list every remaining stretch > 1.5 s with only
the push moving, and why it stays. Every dissolve and every new swap frame by frame at 2x. Whisper, -14 LUFS, -1 dBTP.
Write `video/r12/CHECK.md` with a table: every QA / motion / audio item > done / how / or not done and why.
Copy to `~/Desktop/darwaza-r12.mp4`. Reply: path, length, the counts done / not done, anything he should look at. STOP.
