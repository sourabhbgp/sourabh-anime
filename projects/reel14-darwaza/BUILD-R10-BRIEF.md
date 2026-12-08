# Build r10: scenes 8, 9, 10 added to r9 (the whole reel, hook to the last picture), then STOP

Worker agent: never call the advisor. Time box 2.5 h. The Mac has 16 GB: render ONE scene at a time, never in parallel.
New names only: `video/r10/build_r10.py` (start from `video/r9/build_r9.py`, keep everything up to scene 7 exactly as
r9), `video/r10/darwaza-r10.mp4`, `sound/s8|s9|s10/mix_s8|s9|s10_r10.py`, `sound/r10/mix_r10.py`, score
`build_score_v7.py` if needed.
Read first: `video/r9/CHECK.md`, `BUILD-R9-BRIEF.md` (the rules and how r9 was built), `director/PLAN-scene8.md`,
`PLAN-scene9.md`, `PLAN-scene10.md` (+ `BEATS-scene8/9/10.md`), `director/REPLY-frames-s8.md`, `REPLY-frames-s9.md`,
`REPLY-frames-s10.md` (what was drawn, the problems and the build notes), `director/EMOTION-PACING.md` section 5 (music),
`sound/score/NOTES.md`. Voices: `voice/s8/` (s8.json is the clock: 15.5 s, the new Tinku "Pagal Dadi!"), `voice/s9/`,
`voice/s10/` (+ json). All frames are APPROVED by Sourabh (2026-12-08): take the latest `board/frames` versions of every
S8-, S9-, S10- id the plans use (and the S6/S7 plates scene 10 reuses), into `video/r10/src`, upscaled the way r9 did.
Scene 10's lip-flap mouths are in `art/s10/mouths/` (paste only the mouth, tight mask, gain matched).

## His calls (2026-12-08), already decided
- S9-02a faces picture right: keep. S9-02b: take ONLY its mouth over 02a (its eyes narrow: never swap the whole frame).
- S10-16b (her eyes go picture right): keep, "she looks away, hopeful", then S10-17 (eyes down the lane).
- S10-01's second bell plate on the gate pillar: keep for now. S10-14/17 figure size: keep for now (fine-tune at the end).
- Length: build at the plans' full slow pace; he cuts down later.

## Rules (all from Sourabh; same as r9)
- One constant push per shot at the r8 rate (6e-4/frame, cap 1.10); no speed change, pull or pan inside a shot.
- Dissolves only for time/place jumps (scene 7 > 8 later that evening, 8 > 9 home to abroad, 9 > 10 abroad to the gate,
  as the plans say). Hard cuts where a face changes size. Never a face-over-face dissolve or a dissolve between two
  poses (cut, or the in-betweens the plan lists). Walks (S9-01a-d, the boys) = whole-drawing swaps (GIF method).
- Mouth swaps: paste ONLY the mouth (tight mask, gain matched) so the frame never flickers.
- Phone voices: the far side of a call is band-limited phone sound in the other person's shot (as scenes 4 and 5).
- Slow emotional pace: holds as the plans say; one continuous reel-wide bansuri score, never a loop, never a hard music
  jump at a scene join. Scene 10: the bell keeps ringing under "Daantogi nahi?" and stops dead on the cut to her face
  ("Ji... aap kaun?" in silence), as the plan says; the score carries the bow and the last picture (the reel's peak:
  a soft emotional swell, never loud), HOLD 4.0 on the last picture, then fade to black. No CTA, no text.
- Sounds: free/CC0 only (ids in the scene json), varied room tone, never a looped hum, no footsteps. Lane at dusk:
  birds settling, a far scooter; office by day abroad: quiet HVAC, distant voices, no words.
- Safe zones: faces clear of the right buttons and the caption zone (S10-15: his hair edge is OK, eyes and her face
  must be inside).

## Check (yours, before replying), as r9's CHECK.md
Runs of 6+ near-identical frames (none except planned holds, listed); luma/warmth curve with no 1-4 frame spikes;
ECC < 2 px on every in-shot swap; camera log constant per shot; strips of every new shot at 360 px, looked at; Whisper on
every new line; loudness -14 LUFS, true peak <= -1 dBTP. Write `video/r10/CHECK.md`. Copy to `~/Desktop/darwaza-r10.mp4`.
Reply: path, length (s), the scene start times, one line per scene, and anything he should look at. STOP.
