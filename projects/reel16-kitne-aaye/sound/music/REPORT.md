# Reel 16, hook + scene 1: background music, three options (2026-12-16). Film time of r4
Page: `listen.html`. Files: `opt-1..3.wav/.mp4` (r4's video stream, untouched), `stems/music-1..3-with-tail.wav` (4 s past the end). 21 pieces measured, 3 kept. **Nobody has heard any of this by ear: all choices come from measurements, spectrum pictures and an audio tagger.**
- **1, pick: "Static", Scott Buckley, CC BY 4.0 (credit required).** Piano, solo cello, soft strings. One edit under the words, then one unbroken take from 12.03 to the end; its own bars fall at 12.03 (eyes on the 82), 20.35 (empty hands) and 28.6 (smile goes, deep cello joins). The tagger hears "sad" clearly, "scary" almost nothing. It also has a ready ending without piano for scene 8.
- **2: Schubert, Andantino D959, Paul Pitman, public domain.** Piano alone. The clearest tune and better on a phone than 1; its one strong chord lands at 28.94, as the smile goes. Three edits. Can sound "classical".
- **3: Romanza española, Alisa Gladyseva, CC0.** Guitar alone. The best known tune, strongest on a phone, but always moving and the least sad.

| Music under the voice level, dB (phone band in brackets) | 1 | 2 | 3 |
|---|---|---|---|
| 4.00 to 5.60 first note | 13.8 (21.1) | 13.5 (15.3) | 13.8 (15.7) |
| 5.60 to 11.33 joy | 16.8 (20.5) | 16.8 (19.8) | 16.6 (19.0) |
| 11.50 to 15.20 the fall (measured 12.2 to 14.6) | 8.6 (13.1) | 8.6 (12.3) | 8.4 (9.6) |
| 15.25 to 20.80 sister, bat | 17.7 (22.5) | 17.6 (20.2) | 17.5 (19.3) |
| 20.80 to 22.10 hands | 8.5 (14.2) | 8.7 (10.5) | 8.8 (11.1) |
| 22.10 to 28.00 almirah, last line | 17.1 (21.9) | 16.9 (21.2) | 17.0 (20.7) |
| 28.00 to 29.60 smile goes / tail | 6.7 (11.7) / 7.4 | 6.7 (8.9) / 7.4 | 6.8 (8.7) / 8.4 |
- **Checks:** hook bit-identical; all -1.9 dBTP (after AAC -1.8 or lower); every word heard back, full and phone, but Papa's soft "haan?" only in short clips, not in every whole-file run (music 12 to 22 dB under it). In the moments the music is 16 to 22 dB over the room on a phone.
- **Loudness is -15.0, -15.0, -14.9 LUFS, not -14:** voices are exactly round 3's; the meter now also counts the quiet gaps the music fills. Lifting the whole mix 1 dB would lift the voices over the hook.
- **Parts for later (file seconds).** 1: scene 4 = 24 to 45; scene 6 = 101 to 123, then 79 to 90 at the door; scene 8 = 222 to 245, strings only. 2: scene 4 = 50 to 62; scene 6 = 458 to 478; scene 8 = 2.5 to 20 again; never 195 to 320 (storm). 3: scene 4 = 0.5 to 14; scene 6 = 59 to 88 (major); scene 8 = 89 to 118.
- **Weak spots:** 1 is more mood than tune (a short falling line that returns every 11 s) and the thinnest on a phone. 2 drops one beat at 21.13. 3 has short breaths in the playing, filled with added room, and a note near "haan?".
- **When the picture gets longer:** set `shift_s` in `cues.json`, run `build_music.py`, then `check_music.py`. Tested with 1.0 s: the opening plays slower (by 14 to 28 %), all else moves. The slowed opening needs an ear.
