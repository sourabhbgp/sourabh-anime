# Brief: music fade before she goes out (Sonnet)
Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/audio/NOTES.md`, `copy/audio/timing.json`.
Sourabh: at ~0:30-0:33 (end of S1, the two-shot: he on the sofa, she with her bag on her phone) "slowly end the background
music here smoothly before she goes out". The S1 light music must fade out slowly (about 3 to 4 s, equal-power/sine
curve) so it has fully ended by the struggle cut at 33.07 s; nothing else changes (voices, foley, the struggle's own
audio and later music untouched). Work from stems if the mix has them (rebuild that region), else apply the fade to the
music only if separable; if music is baked in the mix, do the fade on the mix ONLY where no voice speaks and check no
voice is cut. Keep -14 LUFS / peak below -1 dBTP overall. Save the old file as `copy/audio/copy-audio-prefade.wav`, write
the result to `copy/audio/copy-audio.wav`. Do NOT join. Reply with 3 lines. Do not use the advisor tool.
