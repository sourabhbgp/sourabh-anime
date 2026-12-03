# First half sound fixes (worker brief): Scene 3 pauses + one continuous music bed

You are a worker agent. Never call the advisor; if stuck, write what blocked you and stop. No em-dashes.
Work from `/Users/sourabh/Desktop/sourabh-anime-reel13`. Load `reel-sound`, `sound-mix`, `sound-ambience`.
Read `media/s1/REPORT.md`, `media/s2/REPORT.md`, `media/s3/REPORT.md` and the build scripts `sound/s1/build_s1.py`,
`sound/s2/build_s2.py`, `sound/s3/build_s3.py` (all under `projects/reel13-story-copy/`).

## Sourabh's notes (2026-12-02, watching `media/preview/S1S2S3-preview.mp4`)
1. **Scene 3 has too many pauses:** "Mom speaks, then the son waits about 2 seconds, then he speaks, then mom waits
   2 seconds." Tighten every gap between lines (and between Maa's phrases inside line 2) so it flows like a real
   conversation: about 0.4 to 0.8 s between speakers, short natural breaths inside a line; keep only ONE held beat,
   on the boy's tears before "Achha tha" if it helps, and even that under about 1 s. Scene 3 gets shorter: shot
   lengths shrink accordingly (keep each shot's picture action possible: S3-01 the stove and door, S3-07 the
   doorway hold may stay about 3 s). Write the new cut times and line times to `projects/reel13-story-copy/s3anim/
   timing-s3.json` (keep its format; save the old one as `timing-s3-ref.json`) and to `S3-PLAN.md` (a new column).
2. **The music drops** "after Scene 1 and Scene 2 there is a drop in the background music. Do not drop it: lower it,
   but never drop it, else it feels broken." Find every drop in the first half (Scene 1 end fade, the day-two
   transition, Scene 2's 26 dB dip at about 18.6 to 19.3, the white flash, anywhere the music goes near silence) and
   replace each with a gentle lowering (at most about 8 to 10 dB under its running level, slow 2 to 3 s ramps). One
   continuous music bed across Scene 1 + transition + Scene 2 + Scene 3, read from the track with no restart.
   Scenes 1 and 2 picture are FINAL: change only their audio, keep every voice and SFX time.

## Output
Rebuilt `media/s1/S1-mix.wav`? NO: do not overwrite approved files; write the new first-half mix as
`media/half1/HALF1-mix.wav` (Scene 1 + 1 s transition + Scene 2 + Scene 3, 48 kHz) + stems, `media/half1/cues.json`,
and new per-scene cuts `media/half1/S3-mix.wav` (retimed), plus `media/half1/REPORT.md` (every music level change with
times before and after, the new Scene 3 timing table). Measure: music never more than about 10 dB under its running
level anywhere; speech at the same level in all three scenes; no clicks at joins. You cannot listen: say so.
Reply with one line: done, the new Scene 3 length, the report path.
