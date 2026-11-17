# Brief: JOIN Scenes 1 to 4 into one reel draft (worker "join", Opus). Never call the advisor. Do not commit.

Load `reel-qa`, `sound-mix`. Read `HANDOFF-2026-11-17.md`, `LEARNINGS.md` (joins: match cut S1>S2, music fades 3 s,
dissolves where time passes), each scene's final record and report:
- S1 FINAL: `anim/S1/S1-motion-v10.mp4` (+30fps), audio `audio/S1/S1-FINAL-space.wav` (voice-direction mix; see
  `audio/S1/FINAL.md` for which mix carries no licensed music: masters carry NO licensed music; Instagram music goes on
  in Edits at the very end). The S1 > S2 join is a hair-zoom MATCH CUT (S1's end pushes into his hair, S2 opens at the
  same framing and zooms out).
- S2 FINAL: `anim/S2/S2-slideshow-v11.mp4`, audio per `anim/S2/REPORT-v11.md` (`audio/S2/S2-FINAL-norain*`, no music).
- S3 FINAL: `anim/S3/S3-slideshow-v5c.mp4` (`anim/S3/FINAL.md`); S2 > S3 = the 0.7 s dissolve from S2-16c (see
  `anim/S3/S2S3-join.mp4` and the S3 clock: 0 = the dissolve centre; S3's own file starts at its clock 0).
- S4 FINAL: `anim/S4/S4-v4.mp4` (`anim/S4/FINAL.md`), S3 > S4 = `anim/S4/S3S4-join-final.mp4` (0.7 s dissolve, S4 has
  0.35 s handles in and out, S3-12's live tail).
## Build `anim/JOIN/`
1. A join script `anim/JOIN/join_s1_s4.py` that cuts each scene at its designed join points and makes each transition
   exactly as designed (rebuild the dissolve overlaps from the scenes' own handles/builders where the master files lack
   them; never a plain hard cut where a dissolve was designed, never a double frame or a jump). Picture 1080x1920 at
   24 fps and a 30 fps version.
2. One continuous audio: each scene's final mix placed on the same clock; the designed crossfades at the joins (music
   fades ~3 s across S1>S2; S3's Simple Duet continues into S4); no clicks, no level jumps; one loudness for the reel
   (match the scenes' common level, then report the integrated LUFS and peak; target the reel's usual delivery level per
   `sound-mix`).
3. Outputs: `anim/JOIN/thoda-waqt-S1-S4.mp4` (+ `-30fps`), a join table `anim/JOIN/JOINS.md` (each join: time in the
   reel, kind, length, what is seen/heard), and a watch page `anim/JOIN/watch.html` linked from `anim/index.html`
   with buttons to jump to each join (3 s before it).
4. QA (reel-qa technical + every join frame by frame + sound across each join): black/freeze/flicker/dropouts, A/V sync
   (voice lines on their mouths after the join), loudness. Report `anim/JOIN/REPORT.md`. Fix what is broken in the join
   itself; do NOT change any scene's content (list scene issues for the orchestrator).
Mac 16 GB: one render at a time. Report in 4 lines, stop.
