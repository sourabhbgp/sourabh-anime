# Brief: narrator echo fix (Sonnet)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/audio/NOTES.md`,
`copy/BRIEF-revoice.md` and whatever the re-voice step wrote (`copy/audio/revoice/`).

Sourabh: "narrator voice is echoing, one same voice from background in the end". The end-card narrator line was
re-voiced ("...part 2 ke liye subscribe karo"), but the OLD take ("...follow karo") is still inside the mix, so both
play. Fix it properly:
1. Find the stems the posted mix was built from (`projects/everyday-ai-mummy-birthday-hi/video-v9b/voice/voice-full-b.wav`,
   `video-v9b/mix/` music/foley stems and `mix.sh`) and how `copy/audio/copy-audio.wav` was assembled (struggle swap,
   `copy/audio/timing.json`).
2. Rebuild the final section (at least S8 to the end; the whole film if simpler) from stems: the voice stem with the OLD
   narrator CTA line removed (silence) and the NEW take placed at the same start, then the same music/foley/ducking
   and the same level chain as the posted mix (-14 LUFS integrated, peak below -1 dBTP). Crossfade the rebuilt section
   into the untouched audio before it (equal-power, at a silence), no clicks.
3. Verify there is ONE narrator voice: spectrogram/compare against the new take, and listen-check by measuring that
   the old take's words are absent (correlate the old take against the new mix: no match). Save the result as
   `copy/audio/copy-audio.wav` (keep the echo version as `copy-audio-echo.wav`).
4. Do NOT join the film (Claude joins). Reply with a 4-line summary.
Do not use the advisor tool.
