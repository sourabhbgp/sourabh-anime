# Reel 14 r14 voice: Beta 45's new scene 9 line, then STOP (Sourabh approves audio)

Worker agent: never call the advisor. Time box 40 min. ElevenLabs is for VOICES ONLY (Starter plan): at most 6 takes.
Never print Devanagari to the terminal (write files). No em-dashes.

APPROVED new line (Sourabh, 2026-12-08 23:37; options and reasons in `director/S9-LINE-OPTIONS.md`, read it):

  [BETA, casual, fast] Mummy, office mein hoon. Jaldi batao, kaisi ho?

It replaces "Mummy, two minute hain bas." (r13 take `r13-s09b2-b`, 94.49-96.58 s on the r13 clock, 2.09 s; how it
was made: `sound/r13/NEW-TAKES.md` and the r13 sound agent's scripts). Same voice id and settings as that take (Beta
45: lower, ~170-180 Hz, a little weary; round 1's `[tired] [low voice]` growled: avoid). Read: light and warm, not
rude: "jaldi batao" thrown away, a small smile in "kaisi ho?". Target length about 2.3 s, max 2.6 s (it must end before
her "Beta! School ki chhutti..." starts, with at least the same gap as now; her line does NOT move).
1. Takes; pick the best 2 by ear-proxies (Whisper gets every word, pitch in range, length, no clipped ends).
2. Write the picks to `sound/r14/s9-line/` with a JSON of start/end on the r13 clock if dropped in at the old line's
   start (or earlier by up to 0.3 s if needed for length: say so).
3. A listen page `sound/r14/s9-line/listen.html`: the old line vs the 2 picks, each inside the real r13 scene 9 mix
   around it (from 2 s before to 4 s after, her reply included, office room perspective as `sound/r13/PERSPECTIVE.md`).
Reply: page path, your pick and why, lengths. STOP.
