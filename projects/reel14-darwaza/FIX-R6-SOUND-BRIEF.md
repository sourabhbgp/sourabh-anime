# r6 sound: QA audio fixes (hook to scene 3) + scene 4 sound + score through scene 4, then STOP

Never call the advisor. Time box: 75 minutes. Load `reel-sound`, `sound-ambience`, `sound-sfx-comedy`, `sound-mix`.
Sourabh approved "fix whatever the QA reports" (2026-12-05). New files only (`*_r6.py`, `score_v3`), never edit old ones.
1. Apply every fix in `reviews/qa-r5b-audio.md` (issues 1-12, the exact fixes are written there; #7: accept, note it;
   #9 breath catch: REMOVE it, the catch frames are gone; #8: his cab-window close-up is near, not far). Also the hook
   bell before "aa rahi hoon": blind viewers could not hear a bell before her line (0.0-0.2 s); make the ring clearly
   heard first without masking her words (QA says it sits only 3.2 dB under her line: shape it, do not just raise it).
2. Scene 4 sound per `director/PLAN-scene4.md` (shots 1, 1b, 2, 3; voice `voice/s4/`): dusk lane + the jet over the
   house and into the cruise of 1b, the snow gust hard cut, airport front (snow hush, wind, far doors, a car, NO
   readable announcement words), trolley roll-stop, his direct line, the phone voice in her room (fan, sparrows),
   her silent exhale. Free CC0/CC BY sources only, licences in CUES; ElevenLabs never for SFX.
3. Score `score_v3`: the same bansuri track continued through scene 4 (its first phrase on the plane, the swell under
   her relief hold, a soft end), one continuous bed with scene 3, same mix rules (duck 15-18 dB under speech, ~8 dB in
   gaps, 2.5-3 s ramps, never a hard stop).
4. CLOCK: the builder (next) owns the final reel clock. Changes it will make: hook -0.7 s (the extra floor-face hold
   removed), b3 cut ~0.6 s shorter (cut to 01a on the honk at 22.98 r4 clock), scene 4 appended after scene 3's black
   (replace the black with the S3 > S4 dissolve). Build every mix piece per scene with its own local clock and write a
   `sound/r6/CLOCK.md` + a reel mix script `mix_r6.py` that takes scene offsets as arguments, so the builder runs it with
   the final offsets. Measure: intelligibility (Whisper on the mix, mono and phone sim) of EVERY line, loudness -14 LUFS,
   TP <= -1, dip table. Reply: files, what changed, the Whisper results. STOP.
