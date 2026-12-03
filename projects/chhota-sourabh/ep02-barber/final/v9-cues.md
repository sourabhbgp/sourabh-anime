# Ep 02 v9: cue sheet (for the judges)

Files: `out/preview-sarjo-v9.mp4` (PRIVATE, with the song), `out/final-v9-nomusic-clean.mp4` (Edits base, sounds only),
`out/final-v9-sheet.jpg`. 403 frames at 30 fps = **13.43 s**. Pickup cut P = frame 173 = 5.77 s.
Times are reel seconds (frame / 30). Timing data: `timing-v9.json`; sound script `v9/sound/mix_v9.py` (`v9/sound/cues-v9.json`).

## Shots
| Frames | Seconds | Shot |
|---|---|---|
| 0 to 91 | 0.00 to 3.07 | Opening, ONE plate (slow push in): clean face; snip; 4 clumps of cut hair fall (cheek, brow, lashes, one sticking out past the right cheek) and land (0.80); he goes cross-eyed at them and his nose scrunches and wiggles; snip; 3 more clumps fall (one lands across his nose bridge, one on his upper lip, one past the left jaw) (1.47); near-sneeze: eyes squeezed, nostrils flared, "aah" mouth, head tips back (1.47 to 1.80); he tries to shake his head: head tilted, shoulders hunched, the barber's palm presses it still (1.80 to 2.20, held 12 frames); head back, pout; blink; eyes slide to the brush |
| 92 to 115 | 3.07 to 3.83 | Brush insert: a few cut hairs on the bristles and the counter |
| 116 to 145 | 3.83 to 4.83 | Wide: he looks at the brush, up at the barber ("please?"), back at the brush |
| 146 to 172 | 4.83 to 5.77 | Close stare |
| 173 to 220 | 5.77 to 7.37 | A: the barber picks up the brush, he breaks into a big smile (cheeks up, eyes open) at 6.50 |
| 221 to 300 | 7.37 to 10.03 | B: three strokes along the barber's own forearm. Stroke 1 (8.23): smile still on, one brow up, confused, eyes on the brush. Stroke 2 (8.77): the smile freezes into a stiff grin, sweat drop. Stroke 3 (9.30): jaw drops, quick push-in on his face (4 frames) |
| 301 to 321 | 10.03 to 10.73 | C: brush set down |
| 322 to 333 | 10.73 to 11.13 | D: he looks up at the barber |
| 334 to 347 | 11.13 to 11.60 | E: he looks back at the brush |
| 348 to 402 | 11.60 to 13.43 | Last shot: the barber cuts on (snip 11.87), a fresh clump falls from the blades (9 frames) and lands on his nose tip (12.20), his brimming eyes cross at it (12.27), deadpan hold; hard cut to frame 0 |

The same 7 clumps sit in the same places on his face in every shot after the opening (one map, scaled per face, thicker on the small wide faces).

## Song: "Sar Jo Tera Chakraye" (Pyaasa), one contiguous stretch, no internal edit
Reel t = source t - 59.09 (`music/preview/sarjo.wav`; that upload opens with an 8 s promo, so align by the words).

| Reel s | Source s | Song | Picture |
|---|---|---|---|
| 0.00 | 59.09 | In 0.09 s before the vocal, 0.08 s fade-in | Clean face |
| ~0.09 | 59.18 | **"Sar jo tera chakraaye"** | Snip 1 (0.43), clumps land, nose wiggle |
| 2.80 | 61.89 bar | **"ya dil dooba jaaye"** | Head-shake stopped, eyes slide to the brush, cut to the brush insert at 3.07 |
| **5.77** | 64.86 | **"aaja pyaare"** ("come, dear") | **Pickup cut** |
| 8.37 | 67.46 | **"paas hamaare"**, song 3 dB under 8.13 to 9.60 | Stroke 1 at 8.23 |
| 9.34 | 68.43 | **"kaahe ghabraaye"** | Stroke 3 at 9.30, the jaw drop and push-in |
| 11.73 | 70.82 | **"kaahe ghabraaye"** again | Last shot starts (11.60), barber cuts on |
| 12.33 to 13.33 | 71.43 to 72.43 | qsin fade over "ghabraaye" (held note from 13.0) | Clump on his nose, cross-eyed deadpan |
| 13.33 to 13.43 | | Silent | Last frames, then the loop (restarts on "Sar jo tera") |

## Sound effects (scissors, brush, small foley; no bed)
| Reel s | Frame | Sound |
|---|---|---|
| 0.43 | 13 | Snip 1, close at his ear (song 3 dB under 0.33 to 1.35) |
| 1.10 | 33 | Snip 2, close at his ear |
| 4.27 | 128 | Soft snip (wide) |
| 5.27 | 158 | Soft snip (close stare) |
| 6.10 | 183 | Pickup grip on the brush |
| 8.23 | 247 | Stroke 1 |
| 8.77 | 263 | Stroke 2 (softer, as v7) |
| 9.30 | 279 | Stroke 3 + **hit** (tiny whoosh into a soft low tap) on the push-in |
| 10.33 | 310 | Set-down knock (song 3 dB under) |
| 10.50 | 315 | Its small bounce |
| 11.87 | 356 | Soft snip, the barber cuts on (the fresh clump drops) |
| 12.20 | 366 | **Dry tick**: the clump lands on his nose (song 3 dB under 12.1 to 12.5) |

Picture beats with no sound: cross-eyed 25, nose wiggle 25 to 43, near-sneeze 44, head tilt 54 to 65, blink 74, eyes slide 76, smile 195, eyes cross 368.

## Levels
Clean: -19.5 LUFS, true peak -2.0 dBFS. Preview: -15.1 LUFS, true peak -2.7 dBFS.

## In Edits
Put the song on `final-v9-nomusic-clean.mp4` so that the SECOND "Sar jo tera chakraaye" (the one right after mukhda 1's
held "ghabraaye") starts at 0.09 s: start the clip about 0.1 s before that "Sar". Shortest fade-in, run uncut, "aaja"
then falls on the pickup cut at 5.77. Fade out from 12.3 s to 13.33 s.
