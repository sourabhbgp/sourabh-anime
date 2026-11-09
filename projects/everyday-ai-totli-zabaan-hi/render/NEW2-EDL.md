# film-NEW2 edit list

`render/film-NEW2.mp4`: 4490 frames, 149.667 s, 1080x1920, 30 fps, H.264 crf 16, AAC 320k. Same cut points as NEW1 (`render/NEW1-EDL.md`).
Script: `build/new2/assemble_new2.py render/s4-light/S4L-v3.mp4 --wav audio-s4-light/mix-S4-L3.wav --s1 render/s1-light/S1L-v3.4.mp4 --s1-wav audio-s1-light/mix-S1-L6.wav`
Numbers: `build/new2/report-audio.json`. Master wav `build/new2/film-NEW2.wav`. Checks and plots: `render/new2-qa/`.

| Piece | Picture | Sound | Film |
|---|---|---|---|
| Scene 1 | S1L-v3.4.mp4 (852 f) | mix-S1-L6.wav (build_cues_L6.py), +0.6 dB | 0 to 28.400 |
| Scene 4 | S4L-v3.mp4 (1152 f) | mix-S4-L3.wav (build_cues_S4L3.py + mix_s4l3.py), +1.5 dB, limiter -1.5 dBFS | 28.400 to 66.800 |
| Scenes 5 to 8 + ending | walk4 f 2589 to 4567, ending4 f 4568 to 5074 | combined FINAL5 sound from 86.20 (0.1 s before the picture), -1 dB, narrator music -2 dB | 66.800 to 149.667 |

Muxed scene files (picture stream copied): `render/s1-light/S1L-v3.4-L6.mp4`, `render/s4-light/S4L-v3-L3.mp4` (on the 17:28 S4L-v3).

## Sound changes from NEW1

| SOUND-QA # | Change | Measured |
|---|---|---|
| 1 | S1 In This Moment +8 dB 12.82 to 21.26, b4 duck kept, rise from the latch to full at the first lone pat 23.3 | music stem: hold -42.3 vs room -46.0 (+3.7), under b4 about 5 dB under the flanks, after b4 -37.8 (room -44.8) |
| 7 | S1 door creak -5 dB, first 0.2 s only | creak 21.43 to 21.64, peak 8 dB under L5 (its loud part is cut) |
| 4 | In This Moment tail fade starts at 27.6 | continuous, no restart; click ratio 0.85 at the cut |
| 5 | S4 tick 5.90 -> 6.05 | onset film 34.45, frame 1033.5 (glass tips at 1033/1034) |
| 6 | S4 tablet tick dropped, sleeve kept | 21.9 to 22.6 foley -44 dBFS (was -16.6) |
| 8 | S4 Wounded -3 dB under "Be...ta" (26.8 to 34.9), swell knots unchanged | music stem: cry -3.0, word -2.7 dB vs L2; giving up unchanged |
| creator | Wounded from the bed struggle (S4 t 15.7) | lead-in stretch (track 39.05 to 47.3, mix_s4l3.py "music_early"): over room by +3.6 (16.2 to 16.7), +3.1, +2.1 (struggle), +4.8 under the call (ducked), +5.3 in the silence after it, +5.6 / +2.2 under the swallow, hands over at 23.85 to the main line (L2 alignment) on its phrase entry; from 23.8 on identical to L2 except #8 |
| creator, replaces #2 | No Wounded after the S4 to S5 cut: it fades out on the end wide (S4 t 36.1 to 37.9, film 64.5 to 66.3, on the phrase's own decay before the next phrase at track 70.3), room tone only in the black (about -45 to -47 dBFS, 0.5 s), Scene 5 starts on its own sound | plot `render/new2-qa/S4-S5-levels_63.8-69.8.png`, spectrogram `S4-S5-spectrogram_63.8-69.8.png`: Wounded harmonics end at 66.2; only the night room (crickets) until the Scene 5 sound at 66.8; FINAL5's own Wounded tail at the top of Scene 5 is still subtracted. One music at a time |
| 3 | Scene 5 sound from FINAL5 86.20 (0.1 s pre-roll, 30 ms fade-in), picture unchanged | far key click (FINAL5 86.242) lands at film 66.742; the old Scene 4 side of FINAL5's C3 crossfade is subtracted (Wounded at the pre-dip position, corr 0.998) |
| 9 | Music -2 dB under the narrator (stems-n-v4-N-v4-2/music.wav mapped by ending3_audio.py's lag 423.25 and gain +3.874 dB) | changed only ending time 157.28 to 167.38; removed component consistent with music at -30 dBFS |
| 10 | -1 dB from Scene 5 on; S1 +0.6 | lines: S1 -12.9 / -14.0, S4 call -11.6, Be..ta -14.2, tapes -12.8 / -13.1, Beta -12.9, narrator -13.7 |

Loudness (MP4): -15.5 LUFS integrated, true peak -1.4 dBTP, LRA 18.9. Scene 4 limiter: max 1.2 dB on the cry.

## Checks

ffprobe 1080x1920, 30 fps, 4490 frames, 149.667 s. blackdetect: 28.27 (S1 to S4 dip), 52.87 (in S4L-v3 itself, S4 t 24.47), 66.73 (S4 to S5 dip), then FINAL5's own blacks (71.73, 77.80, 101.80, 108.43, 149.40). freezedetect none, flash frames 0. dropout suspects 1586/1587, 1606/1607, 1758/1759 (all in S4L-v3: 734/735, 754/755, 906/907) and 3986/3987 (the ending4 blink). Clicks at seams: all at or under the local 99.9th percentile except 31.6 (1.53, S4's own breath) and 27.6 (1.07). Contact sheets at both joins in `render/new2-qa/`. Not heard in real time.
