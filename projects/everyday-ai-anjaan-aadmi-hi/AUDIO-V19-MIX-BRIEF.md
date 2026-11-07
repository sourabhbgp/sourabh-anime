# Reel nine: full audio mix v19 with Sourabh's picked lines (audio only)

Project: /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Python ../../.venv-voice/bin/python. No new ElevenLabs calls, no picture or video script changes, no commit, do not touch the main folder.

Sourabh picked (2026-11-06):
- Papa line 5: media/voice/v19/name/n6-125.wav "Aur... aapka shubh naam?" replaces 05-rukenge.
- Papa ending: media/voice/v19/end/e3-joined.wav "Ghar ke din bhar sone wale bhaisaab ko share kijiye. Aaye hain toh... follow karke hi jaiyega." replaces 08-follow.
Both are already at film pace: never speed them again. Everything else stays as approved in media/mix/mix_v15.py (out/audio-v15.wav): lines, music "The Other Side of the Door" then "Sneaky Adventure", sounds, bed, bus, loudness method.

Do:
1. Copy mix_v15.py to media/mix/mix_v19.py and write its outputs as out/audio-v19.wav, out/audio-v19.mp3, media/voice/v19/timing.json (do not overwrite v15 outputs; use v19 temp names). Read the whole script including the music section.
2. Keep the 1.16 s comic pause before line 5 and the same gap from its end to "Kya Papa...": if n6 is shorter or longer than the old beat, shift later items by the difference. Keep the paper-up, snap, lower cues in the same relation to the lines; the ending starts the same distance after paper-lower as before. Final paper-snap stays 0.68 s after the last word, then the same tail. Set END accordingly (about 30 s). Music must run through the longer ending with no loop jump, gap or early end; extend or fade as the existing style does, one continuous mix, ducked under speech.
3. Papa's new lines at the same loudness as his old ones in the mix.
4. Check: integrated loudness near v15 (-14.0 LUFS), true peak under -1 dBTP, no clipping, no dropouts, no overlap between lines. Compare before and after: every cue up to line 5 must be unchanged.
5. Write media/voice/v19/CUE-SHIFT.md: old time, new time for each line and cue, so the picture rebuild can follow. Make out/listen-v19-full.html with one player for out/audio-v19.mp3 (same look as listen-v19.html, Roman text, no em-dashes).

Report short: final length, loudness, peak, the timeline of lines, anything you changed in the music, cost.
