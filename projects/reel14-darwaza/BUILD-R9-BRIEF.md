# Build r9: scenes 5, 6, 7 added to r8 (hook to scene 7), then STOP

Worker agent: never call the advisor. Time box 2 h. The Mac has 16 GB: render ONE scene at a time, never in parallel.
New names only: `video/r9/build_r9.py` (start from `video/r8/build_r8.py`, keep everything up to scene 4 exactly as r8),
`video/r9/hook-s7-r9.mp4`, `sound/s5|s6|s7/mix_s5|s6|s7_r9.py`, `sound/r9/mix_r9.py`, score `build_score_v6.py` if needed.
Read first: `video/r8/CHECK.md`, `BUILD-R8-BRIEF.md` (the rules and how r8 was built), `director/PLAN-scene5.md`,
`PLAN-scene6.md`, `PLAN-scene7.md` (READ THE LATEST r3 versions and BEATS-scene6/7.md: scene 6 = the hook replayed fast
(about 2.9 s, its own frames and sound) ending on S1-H9fa, then the OLD hook v7c's approved outside shots H6/H7/H8 with
their v7c timing, voice and sound (video/hook/, PLAN-hook-v2.md); scene 7 = back on S1-H9fa's camera, faint red mark,
hard cut to the close-up S7-HC for her line, short hold), `director/EMOTION-PACING.md` section 5 (music plan),
`sound/score/NOTES.md`. Voices: `voice/s5/scene5-voice.wav` + `s5.json`, `voice/s6/` (+ json), `voice/s7/scene7-voice-r2.wav`
(+ json). All frames are APPROVED by Sourabh (2026-12-05): take the latest `board/frames` versions of every S5-, S6-, S7-
id the plans use, into `video/r9/src`, upscaled the way r8 did.

## Rules (all from Sourabh; same as r8)
- One constant push per shot at the r8 rate (6e-4/frame, cap 1.10); no speed change, pull or pan inside a shot.
- Dissolves only for time/place jumps (scene 4 > 5 years later on the same chair framing, the "next evening" in scene 5,
  scene 5 > 6, scene 6 > 7). Hard cuts where a face changes size. Never a face-over-face dissolve or a dissolve between
  two poses (cut, or the in-betweens the plan lists).
- Mouth swaps: paste ONLY the mouth (tight mask, gain matched) so the frame never flickers (r7's blink).
- Phone voices: the far side of a call is band-limited phone sound in the other person's shot (as scene 4).
- Slow emotional pace: holds as the plans say; the score carries the feeling (bansuri, one continuous reel-wide score,
  never a loop, never a hard music jump at a scene join). Scene 6's outside keeps v7c's sound (no music, as the hook); the cut back to the floor in scene 7 is into SILENCE (as
  the hook's H9), the score comes back softly under her smile.
- Sounds: free/CC0 only (Freesound HQ previews as before; ids in the scene json), varied room tone, never a looped hum,
  no footsteps. Office at night abroad: quiet HVAC, distant keyboard; lane at dusk: birds settling, a far scooter.
- Safe zones: faces clear of the right buttons and the caption zone.

## Check (yours, before replying), as r8's CHECK.md
Runs of 6+ near-identical frames (none except planned holds, listed); luma/warmth curve with no 1-4 frame spikes;
ECC < 2 px on every in-shot swap; camera log constant per shot; strips of every new shot at 360 px, looked at; Whisper on
every new line; loudness -14 LUFS, true peak <= -1 dBTP. Write `video/r9/CHECK.md`. Copy to `~/Desktop/darwaza-r9.mp4`.
Reply: path, length (s), the scene start times, one line per scene. STOP.
