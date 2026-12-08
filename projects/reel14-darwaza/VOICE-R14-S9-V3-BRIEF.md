# Reel 14 r14 voice v3: Beta 45's scene 9 line in ONE steady tone, then STOP

Worker agent: never call the advisor. Time box 30 min. ElevenLabs VOICES ONLY: at most 5 takes. Never print
Devanagari to the terminal. No em-dashes. Read `VOICE-R14-S9-V2-BRIEF.md` and `sound/r14/s9-line/` (v2: scripts
`cands_v2.py`, `make_s9_v2.py`, `s9-line-v2.json`, `voice/scenes/r14v2-s09a.txt`, `r14v2-s09b.txt`).

Line (unchanged): Mummy, office mein hoon. Kaisi ho?
His note on v2 (2026-12-08 23:58): "First he says 'Mummy, office mein hoon' like he is very tired, then 'Kaisi ho'
like he became happy." My v2 brief asked for a smile and lift in "Kaisi ho?": that made a mood switch inside one line.
House rule: one steady tone per character in a scene.
- ONE tone, start to end: calm and warm, a little tired from work (Beta 45 between meetings), the same voice colour
  on "Mummy", "office mein hoon" and "Kaisi ho?". "Kaisi ho?" rises only like a normal question, no smile, no
  brightening. One emotion tag for the whole line (no tag change mid-line), ONE generation per take: never two
  halves joined, never a part from one take and a part from another.
- Gate per take: median f0 and loudness of part 1 ("Mummy, office mein hoon") vs part 2 ("Kaisi ho?") within about
  10 % f0 (excluding the question's final rise) and 2 dB; report the numbers. Drop takes that fail.
- Tempo 1.00 (max 1.03); slot 94.27-96.58 on the r13 sound clock; her line at 96.82 does not move.
Listen page `sound/r14/s9-line/listen-v3.html` (old line, v3 pick 1, v3 pick 2, each in the real scene 9 mix with
her reply), JSON `s9-line-v3.json`. Reply: page path, pick, the part 1/part 2 numbers, lengths. STOP.
