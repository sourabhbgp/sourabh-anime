# K1 mouth timing (her call, 0.000 to 2.512 s)

Line: "Beta! Aaj kheer banaun ya gajar ka..." (cut off by his shout at 2.512 = frame 60).
24 fps, K1 = frames 0 to 65. Video frame N covers N/24 s.

Source: `audio/parts/hook-voice.wav` (dry hook voice, lines up with `film-audio-v5.wav` at lag 0). Per-frame RMS
and spectral centroid (one value per video frame) plus local Whisper (large-v3) word times:
Beta 0.00-0.46, pause 0.50-0.62, Aaj 0.67-1.04, kheer 1.08-1.44, banaun 1.46-1.80, ya 1.83-1.96,
gajar 2.00-2.30, ka 2.33-2.50.

Shapes (paste ONLY the mouth region through one fixed mask onto `v4/K1b.png`):

- `M` = `v6/K1-mM.png` (lips nearly closed: m, b, stop)
- `E` = `v6/K1-mE.png` (mid open: e, ee, y, j)
- `A` = `v6/K1-mA.png` (wide open: aa)
- `O` = `v4/K1b.png` itself (the open calling smile: also the rest shape)

| Frames | Time (s) | Sound | Shape |
|---|---|---|---|
| 0-1 | 0.000-0.083 | B (be-) | M |
| 2-5 | 0.083-0.250 | e, t | E |
| 6-8 | 0.250-0.375 | taa! (loudest) | A |
| 9-15 | 0.375-0.667 | fade, breath, pause | O |
| 16-18 | 0.667-0.792 | Aa(j) | A |
| 19-21 | 0.792-0.917 | aa held, falling | O |
| 22-24 | 0.917-1.042 | j | E |
| 25-27 | 1.042-1.167 | k closure, kh | O |
| 28-30 | 1.167-1.292 | kh into ee | E |
| 31-33 | 1.292-1.417 | eer (loud) | O |
| 34-35 | 1.417-1.500 | r, b (ba-) | M |
| 36-37 | 1.500-1.583 | ba | A |
| 38-39 | 1.583-1.667 | n | E |
| 40-42 | 1.667-1.792 | aun | A |
| 43-44 | 1.792-1.875 | un fading | O |
| 45-47 | 1.875-2.000 | ya | E |
| 48-50 | 2.000-2.125 | ga | A |
| 51-52 | 2.125-2.208 | a into j | O |
| 53-55 | 2.208-2.333 | jar | E |
| 56-57 | 2.333-2.417 | k stop (voiced murmur dip) | M |
| 58-59 | 2.417-2.500 | ka | A |
| 60-65 | 2.500-2.750 | cut off by his shout; she stops | O (hold to the hard cut at 66) |

Holds are 2 to 3 frames while she speaks. Only the silences are longer: the pause after "Beta!" (frames 9 to 15)
and the stop after his shout (frames 60 to 65).
The loud peaks (frames 6 to 8, 16 to 18, 40 to 42, 48 to 50, 58 to 59) are on A, so the widest mouth sits on the
loudest syllables.
