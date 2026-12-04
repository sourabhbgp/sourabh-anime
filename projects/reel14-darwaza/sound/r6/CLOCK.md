# Reel 14 Darwaza r6: sound clock (for the builder)

Every scene is mixed on its OWN local clock (t = 0 below). The reel mix places them at the offsets you pass and rebuilds
the score from the same offsets, so the music always lands on the picture beats:

```
.venv-voice/bin/python projects/reel14-darwaza/sound/r6/mix_r6.py --s2 <s> --s3 <s> --s4 <s> --end <s>
.venv-voice/bin/python projects/reel14-darwaza/sound/r6/measure_r6.py      # Whisper on every line (about 2 min)
```

Writes `sound/r6/reel-r6.wav` (-14 LUFS, TP -1.9 before AAC), `stems/{music,voice,scene}.wav` (voice feeds the lip
flap), `reel-r6.json` (offsets, every line's reel time, levels, music-over-bed checks, dip table, score clock),
`whisper-r6.json`. Defaults (no arguments) = the nominal clock below.

## Nominal offsets (what this sound was built and measured on)

| Scene | Offset (reel s) | Length | Its t = 0 | Script |
|---|---|---|---|---|
| hook | 0.000 | 202 f = 6.733 s (r4's +0.7 s floor-face hold removed) | H1b, the first ding | `sound/hook/mix_hook_r6.py` |
| s2 | **6.733** | 348 f = 11.600 s, + a 1.0 s fade under the 04b > b1 dissolve | the empty raised hall, first ding | `sound/s2/mix_s2_r6.py` |
| s3 (time jump + scene 3) | **18.333** (= s2 + 11.600) | out at 28.25 + 0.70 s fade under the S3 > S4 dissolve | first frame of the S2-04b > b1 fade | `sound/s3/mix_s3_r6.py` |
| s4 | **46.583** (= s3 + 28.25) | picture 472 f = 15.733 s + 1.0 s dissolve to black | first frame of the S3 > S4 dissolve | `sound/s4/mix_s4_r6.py` |
| end | **63.316** (= s4 + 16.733) | | | |

If you change a scene's internal timing, the per-scene script must be rerun first (its json carries the times the reel
mix and the score read). Changing only where scenes sit = only the arguments.

## Scene 3 local clock (r6; `sound/s3/scene3-r6.json`)

b3 is cut 0.65 s shorter: **S3-01a starts ON the honk at 3.95** (was 4.60). Everything from 01a on is 0.65 s earlier
than r4. The cuts the sound expects:

| Event | t (s) | frame | Sound |
|---|---|---|---|
| b1 (fade in) | 0.00 / 1.00 | 0 / 30 | the hall fades in, the score alone |
| b2: foot into the sneaker | 2.00 | 60 | sneaker slip + heel tap (ends 2.09) |
| "Mummy, flight chhoot jayegi!" | 2.10-3.85 | 63 | |
| b3: the step | 2.83 | 85 | trolley rolling on the tile |
| **S3-01a, the cut ON the honk** | **3.95** | **118** | one honk (outside), wheels over the threshold 4.05 / 4.21 |
| "Beta, ek baar gale toh..." | 4.80-7.15 | 144 | |
| 02f her arms open | 6.65 | 200 | lane and idle down, the score comes up |
| 02b the feet / "Pahunch ke phone karta hoon." | 8.65 / 8.80-9.76 | 260 / 264 | |
| 03a the empty step | 10.65 | 320 | wheels away 9.91 |
| **SLAM** (hard cut 03a > 03c-cu ON it) | **13.15** | **394** | |
| 03c-cu > 03b, "Aaoge toh ghanti aaram se bajana!" | 15.65 | 470 | hard cut at the first syllable |
| his laugh (hard cut 03b > 04f) / 04f close | 18.38 / 18.68 | 551 / 560 | close, full band |
| the wide 04c on "Jab tak" | 20.01 | 600 | distance starts, the cab leaves left 20.21 |
| "ungli" on S3-05a | 21.75 | 652 | |
| 05a > 05b (after "hataunga!") | 22.75 | 682 | lane top darkens from here |
| 05c-cu | 24.75 | 742 | no breath catch any more |
| **out: S3 > S4 dissolve starts** | **28.25** | 848 | scene 3 fades 0.70 s, scene 4 starts |

## Scene 4 local clock (`sound/s4/scene4-r6.json`, PLAN-scene4.md)

| Event | t (s) | frame |
|---|---|---|
| S3 > S4 dissolve (0.7 s), shot 1 plane | 0.00-0.70 | 0 |
| 1 > 1b dissolve | 3.67-4.33 | 110-130 |
| hard cut 1b > 2 ON the gust (the jet stops dead) | 5.20 | 156 |
| trolley stops | 5.27 | 158 |
| "Mummy! Pahunch gaya!" (lip flap) | 6.20-7.76 | 186-233 |
| hard cut 2 > 3 (her room) | 8.66 | 260 |
| her silent exhale | 9.30 | 279 |
| phone voice "Khaana bhi kha liya," / "daanto mat!" | 9.86 / 10.97-11.75 | 296 / 329-352 |
| hold ends, 1.0 s dissolve to black | 15.73 | 472 |

## Score (`sound/score/build_score_v3.py`, run by mix_r6.py)

Reads the scene jsons + the offsets. Seg 1 shifts follow the bloom (s2 - 0.867) and the jump (s2 + 6.0); seg 2 puts
upper Sa 1.52 s into 05c; the seg 1b > seg 2 splice is computed inside both rests (it fails loudly if they stop
overlapping); the scene 4 splice sits in seg 2's rest at track 64.80 and prints a WARNING if that is no longer under
the phone line. With the nominal offsets: P9 enters on the plane at s4 + 2.5, upper Sa in the flight shot, the closing
Sa swell starts as "daanto mat" ends, resolved on Sa at the end.
