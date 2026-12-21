# Scene 4, the new middle (2026-12-21). **Nobody has heard it by ear**: picked by pitch, length, level and speech read-back. No old file touched
**Hear: `listen.html`** (whole scene first, then the lines). Mix `s4-r6.wav`, **20.83 s, 4.00 s longer** (now 16.83); also `-nomusic`, `stems/`, `cues-s4-r6.json` (film clock).
## Weak spots first
1. **"main" is short (about 0.35 s).** It is cut out of a whole sentence ("main aapse kuch..."), so it stays open, and she starts in its last 0.14 s. By itself the cut can be heard; under her "Taiyaari" it should not. More overlap than this made her "Taiyaari" unclear.
2. **Scene 5's sound must be rebuilt with it.** The piano plays on 4 s further, never looped, so scene 5's first 1.97 s has other notes; after that it is the present music (checked). Piano ready: `stems/music-for-s5.wav`. Its room bed must also start 4 s later in the recording. Scene 5's words do not move. I have not built or checked that joined mix.
3. **"Haan... ho rahi hai" sinks at the end** (to about 80 Hz): listen that it is plain, not already sad.
4. **Mummy waits only 0.42 s before "Kuch bol rahe the?"**. A longer wait needs a scene over 4 s longer.
5. "mat lo" is run together ("matlo") in some read-backs, never a wrong word.
## Times (film clock, 0.00 = the cut in)
| Line | Take | Seconds | Then |
|---|---|---|---|
| cheek on her sleeve | | 5.13 | 1.42 s; his long breath out stays, the breath in is gone |
| Mummy... main | `m1-2` | 6.55 to 7.93 | she starts at 7.79 |
| Taiyaari ho gayi, beta? | `m2-1` | 7.79 to 9.23 | 1.19 s, his mouth closes; needles 9.46, 9.84, then she stops knitting |
| Haan... ho rahi hai. | `m3-2` | 10.42 to 11.87 | 0.42 s |
| Kuch bol rahe the? | `m4-1` | 12.29 to 13.44 | **1.79 s silence**; he straightens (cloth) from 14.96 |
| Kuch nahi. Aap tension mat lo. | `m5-1` | 15.23 to 17.05 | the old end, each sound 4.00 s later |
- **Piano in the silence does not swell:** level with the rest of the scene (median -39.1 against -39.6 dB). Sound is identical to the film's until 5.60. -15.5 LUFS, peak -1.9, no clipping. **Read-back** of the final mix, full and phone: every word right, 4 of 4.
- **Credits: 221** (10 takes, one round); about 2,080 left. Pauses inside takes were shortened, no voice was sped up. Rebuild: `plan.json`, `build_s4_r6.py`, `check_s4_r6.py`, `page.py`.
