# Brief: re-voice the narrator CTA (Sonnet)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Sourabh approved spending a few ElevenLabs
credits for this ONE line (voices only, never SFX/music). Read `brand/voice/README.md` first.

The end card now shows "Subscribe karo" (YouTube). The narrator still says the posted reel's line
(`projects/everyday-ai-mummy-birthday-hi/script-roman.txt` line 97):
"Aap Sourabh hote, toh kya karte? Comment mein batao. Ye video us bhai ya behen ko bhejo jo Mummy ka birthday bhool
jaata hai, aur part 2 ke liye follow karo."
New line: same words, last part "aur part 2 ke liye subscribe karo." Devanagari or romanized exactly as the posted take
was generated (find its source text and settings).

1. Find the EXACT voice id, model and settings the posted part-1 narrator take used (search
   `projects/everyday-ai-mummy-birthday-hi/media/voice/` metadata/logs, `video-v9b/voice/`, scripts that generated it,
   git log). It must be the same voice as in the film, not today's NARRATOR in cast.json if that changed since.
2. Generate the new full CTA line (max 3 takes; pick the one closest to the posted take in pace, pitch and tone;
   measure duration against the old line). Keep the takes in `projects/film-02-mummy-birthday/copy/audio/revoice/`.
3. Replace ONLY that narrator line in `copy/audio/copy-audio.wav`: find the old line's span (scene S8 end card; check
   `video-v9b/voice/assembly-b.json` beat "15-follow" + the 13.9 s hook offset and the struggle offset in
   `copy/audio/timing.json`), cut the old voice from the voice stem if stems exist (otherwise rebuild the mix from the
   b-s5..s8 mix scripts with the new voice), keep music and loudness the same (-14 LUFS integrated, peak below -1 dBTP),
   no clicks. If the new line is longer, it must still end before the film ends; tell Claude if timing must change.
   Save the old audio as `copy/audio/copy-audio-follow.wav` first.
4. Re-join: `zsh projects/film-02-mummy-birthday/copy/tools/join_final.sh` ONLY if no other agent is rendering (check
   `/tmp/film02-render.lock`); otherwise just leave the new wav and tell Claude.
5. Reply with a 4-line summary (voice id used, take picked, durations, LUFS). Do not use the advisor tool.
