# Ep 02 v8: cue sheet (for the judges). v8 = v7 with hair treatment B on every face (CHANGES-v8.md); timing, song and sounds identical to v7

Files: `out/preview-sarjo-v8.mp4` (PRIVATE, with the song), `out/final-v8-nomusic-clean.mp4` (Edits base, sounds only),
`out/final-v8-sheet.jpg`. 463 frames at 30 fps = **15.43 s**. Pickup cut P = frame 201 = 6.70 s.
Times are reel seconds (frame / 30). Timing data: `timing-v7.json` (v8 asserts it is identical); sound = the v7 mix WAVs, unchanged (`v7/sound/mix_v7.py`, `cues-v7.json`).

## Shots
| Frames | Seconds | Shot |
|---|---|---|
| 0 to 104 | 0.00 to 3.50 | Opening, ONE plate (slow push in): clean face, snip, the clump falls (10 frames) and lands; light face (lids half, nose twitch) that tightens (nose scrunch, pout); snip, the nose tuft falls (11 frames); cross-eyed at it; pff; the tuft hops (12 frames in the air) and lands back; a small tighten; blink; eyes slide to the brush |
| 105 to 128 | 3.50 to 4.30 | Brush insert (v6) |
| 129 to 176 | 4.30 to 5.90 | Wide, he looks at the brush (v6) |
| 177 to 200 | 5.90 to 6.70 | Close stare (v6) |
| 201 to 248 | 6.70 to 8.30 | A: the barber picks up the brush, he smiles (v6) |
| 249 to 328 | 8.30 to 10.97 | B: three strokes along the barber's own forearm (v6) |
| 329 to 358 | 10.97 to 11.97 | C: brush set down (v6) |
| 359 to 378 | 11.97 to 12.63 | D: he looks up at the barber (v6) |
| 379 to 402 | 12.63 to 13.43 | E: he looks back at the brush (v6) |
| 403 to 462 | 13.43 to 15.43 | Last shot: the barber cuts on, push in on the boy, pff, the tuft hops and lands back (picture only); hard cut to frame 0 |

## Song: "Sar Jo Tera Chakraye" (Pyaasa), one contiguous stretch, no internal edit
Reel t = source t - 58.16 (`music/preview/sarjo.wav`; that upload opens with an 8 s channel promo, so align by the words).
Bar lines (source): 56.63, 59.26, 61.89, 64.53, 67.16, 69.76, 72.38, 75.05 (interlude hit).

| Reel s | Source s | Song | Picture at that moment |
|---|---|---|---|
| 0.00 to 0.60 | 58.16 | In on beat 3 of mukhda 1's fill bar, 0.6 s qsin fade-in, 3 dB under to 1.35 s | Clean face |
| 0.43 | 58.60 | Beat 4 of the fill bar (snip 1 on it) | Snip 1, the clump starts to fall |
| ~1.04 / 1.10 | 59.20 / 59.26 bar | **"Sar jo tera chakraaye"** (downbeat on snip 2) | Snip 2, the nose tuft falls; hair over his whole face |
| 3.73 | 61.89 bar | **"ya dil dooba jaaye"** | Eyes on the brush (3.0), cut to the brush insert at 3.50 |
| 6.37 | 64.53 bar | bar of "aaja" | Close stare |
| **6.70** | 64.86 | **"aaja pyaare"** ("come, dear") | **Pickup cut**, the barber takes the brush, he smiles |
| 9.30 | 67.46 | **"paas hamaare"** ("close to us"), song 3 dB under 9.07 to 10.53 | Stroke 1 on the barber's own forearm at 9.17 |
| 10.27 | 68.43 | **"kaahe ghabraaye"** ("why so worried") | Stroke 3 at 10.23 |
| 12.66 | 70.82 | **"kaahe ghabraaye"** again | Cut to E at 12.63: he looks back at the brush |
| 13.93 | 72.09 | Held last "-ye"; qsin fade 13.93 to 15.18 | Last shot: barber cuts on, push in on the boy |
| 15.18 to 15.43 | (73.34) | Silent; the interlude hit (75.05) is never reached | Last frames, then the loop |

Lyric times: "aaja", "paas hamaare", both "kaahe ghabraaye" and the held "-ye" are the onsets measured for v6
(`v6/sound/mix_v6.py`); "Sar" and "ya dil" are the bar lines (vocal band rises at 59.18 and about 61.9 to 62.2).
Every line from "aaja" on lands on the same picture event as v6 (the song sits at the same offset to P).

## Sound effects (only scissors and brush; no bed, no ticks, no breath, no pff, no silence beat)
| Reel s | Frame | Sound |
|---|---|---|
| 0.43 | 13 | Snip 1, close at his ear (blade slide into a dry click) |
| 1.10 | 33 | Snip 2, close at his ear |
| 4.77 | 143 | Soft snip (wide, barber cuts on), song 2 dB under 4.67 to 6.55 |
| 5.57 | 167 | Soft snip (wide) |
| 6.30 | 189 | Soft snip (close stare, scissors at the top of frame close) |
| 7.03 | 211 | Pickup grip on the brush |
| 9.17 | 275 | Stroke 1 (bristles along the forearm) |
| 9.70 | 291 | Stroke 2 (v4 level, softer) |
| 10.23 | 307 | Stroke 3 (v4 level, softer) |
| 11.27 | 338 | Set-down knock on the counter (song 3 dB under 11.17 to 11.57) |
| 11.43 | 343 | Its small bounce |
| 13.77 | 413 | Cold soft snip, barber cuts on |

Picture beats with no sound: light face 26 (0.87 s), cross-eyed 42 (1.40), pff 62 (2.07), hop 64, tuft lands back 76
(2.53), eyes slide 89 (2.97); last shot pff 429 (14.30), hop 431, tuft back 441 (14.70).

## Levels
Clean: -19.8 LUFS, true peak -2.0 dBFS. Preview: -15.1 LUFS, true peak -2.8 dBFS (v4 preview: -15.1 / -2.9).

## In Edits
Put the song on `final-v8-nomusic-clean.mp4` from 0.00: the clip starts on the beat before "Sar jo tera chakraaye"
(the second "Sar", right after mukhda 1's held "ghabraaye"), so "Sar" falls at about 1.05 s and "aaja" on the pickup
cut at 6.70. Shortest fade-in, run uncut, fade out from the held last "ghabraaye" (13.9 s) to 15.2 s.
