# Brief: no music from 0:32 in the struggle (Sonnet)
Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/audio/NOTES.md`, `copy/audio/timing.json`,
`projects/film-02-mummy-birthday/audio/NOTES.md`, `audio/scripts/run.sh`, `audio/scripts/build.py`, `audio/timeline.json`.

Sourabh: "end background music at 0:32 only, before she goes out; I still hear background music at 0:33 and 0:34". The S1
music already fades out by 0:32. What he hears at 0:33+ is the STRUGGLE segment's own music (the theme cue in
`film-audio-v5.wav` over S2-06 to S2-10, film02 time ~40.75 to 54.75, placed at copy time 33.07 to 47.07).
Do:
1. Rebuild the film02 audio stems deterministically (`zsh audio/scripts/run.sh` or only the steps that write stems/;
   it is seeded) so you have separate voice / sfx / ambience / music stems for the struggle region. Verify the stems sum
   back to `film-audio-v5.wav` in that region (null test, residual below -40 dB) before using them.
2. Make the struggle audio WITHOUT any music (voice, foley, footsteps, street, temple bell stay at their levels) and put
   it back into `copy/audio/copy-audio.wav` at 33.07 to 47.07, with short equal-power crossfades at both seams (no clicks,
   no level jump). If a later cue in the struggle is the theme returning at her front door (S2-10), also remove it
   (Sourabh wants no music there).
3. Check: no music energy between 32.0 and 47.07 (compare against the music stem: correlation with the music stem near
   zero), loudness overall -14 LUFS +-0.5, peak below -1 dBTP. Keep the old file as `copy/audio/copy-audio-strugglemusic.wav`.
4. Then join: `zsh projects/film-02-mummy-birthday/copy/tools/join_final.sh` (no other agent is rendering) and decode-check
   the result. Reply with 4 lines. Do not use the advisor tool.
