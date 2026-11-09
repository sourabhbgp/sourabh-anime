# film-NEW1 edit list

`render/film-NEW1.mp4`: 4490 frames, 149.667 s, 1080x1920, 30 fps, H.264 crf 16, AAC 320k 48 kHz.
Script: `build/new1/assemble_new1.py <scene4.mp4> --wav <scene4 mix>` (built with `render/s4-light/S4L-v2.mp4 --wav audio-s4-light/mix-S4-L2.wav`).
Numbers: `build/new1/report-audio.json`. Master wav: `build/new1/film-NEW1.wav`. S4-independent cache: `build/new1/cache/`.

## Pieces

| Piece | Source | Source in / out | Film in / out | Frames |
|---|---|---|---|---|
| Scene 1 | `render/s1-light/S1L-v3.3.mp4` + `audio-s1-light/mix-S1-L5.wav` | 0 to 28.400 (f 0 to 851) | 0 to 28.400 | 852 |
| Scene 4 | `render/s4-light/S4L-v2.mp4` + `audio-s4-light/mix-S4-L2.wav` | 0 to 38.400 (f 0 to 1151) | 28.400 to 66.800 | 1152 |
| Scenes 5 to 8 + ending, picture A | `render/fix-walk/film-FINAL5-walk4.mp4` | f 2589 to 4567 (86.300 to 152.267) | 66.800 to 132.767 | 1979 |
| Scenes 5 to 8 + ending, picture B | `render/fix-ending/film-FINAL5-ending4.mp4` | f 4568 to 5074 (152.267 to 169.167) | 132.767 to 149.667 | 507 |
| Scenes 5 to 8 + ending, sound | `fix-ending/film-FINAL5-ending3.wav` with 96.720 to 97.475 from `fix-walk2/audio/film-FINAL5-walk3.wav` | 86.300 to 169.167 | 66.800 to 149.667 | |

Scene 5 starts at FINAL5 frame 2589, the black floor of the C3 dip (Y 16.0), so FINAL5's own rise into the hallway is kept.
Film time = FINAL5 time minus 19.500 from 66.8 on.

## WALK4 + ENDING4 combined

- Picture: walk4 is FINAL5 bit-exact outside its GOPs 2588 to 2926; ending4 is a re-encode of FINAL5 (about 42 dB) before 4662, except the new blink at 4570 to 4573. So walk4 is used up to 4567 and ending4 from 4568 on (switch on a held face, before the blink). Output vs walk4 on that range: min 46.4 dB; vs ending4 from 4568: min 44.9 dB. In the walk window the output matches walk4 (min 47.0) and not ending4/FINAL5 (min 18.9), so the walk fix is in.
- Sound: ending3.wav equals FINAL5.wav before 156.567 s; walk3.wav differs from FINAL5 only at 96.720 to 97.475. Combined = ending3 with that window from walk3; checked sample-exact against each (equal to walk3 before 156.567, equal to ending3 outside the walk window).

## Joins

| Join | Film | Picture | Sound |
|---|---|---|---|
| S1 to S4 | 28.40 | S1's own fade to black (last frames), black 28.27 to 28.47 (0.2 s), S4 fades in from black over 12 frames on the afternoon tray | "In This Moment" is fitted in S1's mix (corr 0.95, residual 11 dB under) and S1's end fade (27.6 to 28.4) is taken off the music only: the track runs on (file 15.58 s at the cut), held level (ride, max -1.4 dB), raised-cosine fade to nothing at 31.6 (S4 t 3.2) under the time pass. S1's voices and room keep their own end fade. No silence, no double music (S4's Wounded enters at S4 t 22.1). Click ratio 0.91 |
| S4 to S5 | 66.80 | S4's last 18 frames fade to black, black 66.73 to 66.87, FINAL5's hallway rise | S4's "Wounded" (track 70.30 at the cut, fit corr 0.99) continues past the join at the same position and gain, held by a ride (max -1.6 dB), raised-cosine fade over 3.0 s (as FINAL5's top of Scene 5). FINAL5's own Wounded tail there (track +15.858 s, already fading, about -34 dB) is fitted block by block and subtracted (86.3 to 89.1 FINAL5, 0.5 s taper). S4 room and voice fade over the last 0.4 s; Scene 5's sound fades in over 0.3 s. Click ratio 0.18 |
| walk audio window | 77.22 to 77.98 | | the removed second camcorder step (from walk3), click ratio 0.53 |
| walk4 to ending4 | 132.77 | no visible change (same drawing, held face) | none (one continuous wav) |

## Levels

| | Gain | Integrated (wav) |
|---|---|---|
| Scene 1 | 0 dB | -15.6 LUFS |
| Scene 4 | +1.5 dB, 4x oversampled limiter at -1.5 dBFS (S4 only): max gain reduction 1.2 dB, 0.35 s over 1 dB, on the cry at S4 t 29.5 | -17.4 LUFS |
| Scenes 5 to 8 + ending | 0 dB (FINAL5 as approved) | -14.3 LUFS |
| Whole film, MP4 after AAC | | -14.8 LUFS, true peak -1.3 dBTP, LRA 18.9 |

Scene 4 stays quieter in integrated loudness on purpose: its speech is already at the S1 level (call -12.8 LUFS before the gain vs S1 lines -13.5 to -15.7); its low average comes from the designed silences (time pass about -43). Raising it to -15 would put the call about 4 LU over Scene 1's lines and press the cry into the limiter.

## Checks (film-NEW1.mp4)

- ffprobe: 1080x1920, 30/1, 4490 frames, 149.667 s video and audio.
- blackdetect (d 0.05, pix 0.10): 28.27 (S1 to S4 dip), 66.73 (S4 to S5 dip), then FINAL5's own blacks shifted by 19.5: 71.73 (impact), 77.80, 101.80, 108.43, 149.40 (end).
- freezedetect (n 0.003, d 1.5): none. flicker_scan: 0 flash frames.
- dropout_scan: 6 suspects 1606/1607, 1758/1759, 3986/3987: all are in the sources (S4L-v2 754/755 and 906/907; ending4 4571/4572 = the blink).
- PSNR vs sources: S1 min 45.3; S4 min 44.9 outside the fades; S5+ as above.
- Contact sheets (every frame, 2 s): `render/new1-qa/J1-S1-S4_27.4-29.4.png`, `J2-S4-S5_65.8-67.8.png`, `W-walk4-ending4_131.77-133.77.png`.
- Not heard in real time.
