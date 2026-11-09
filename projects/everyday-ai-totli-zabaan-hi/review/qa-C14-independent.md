# Independent QA: render/s1-test-C14.mp4 (Scenes 1 and 2, 51.00 s)

Date 2026-11-04. Own frames and measurements: `build/qa-s1test-C14-indep/` (all 1530 frames in `all/`, t = (N-1)/30).
Bar, by Sourabh's ruling: only breaks obvious at a glance at phone size. Accepted placement issues not raised. Her face size in the moment is at his ask, not a framing fail.
Not covered: nothing heard by ear or watched in real time. Scene 1 outside 0 to 2 s and 29.9 to 39.5 was not stepped again.

## 1. Verdict: PASS

0 critical, 0 major, 6 minor. All three C11 blockers are gone: the shots that carried them were replaced.

## 2. Focus points

- **Line 1 swap, 1.30 (f39 to f40):** PASS. Hard swap as he asked. It lands on the breath between the two sentences (voice -16 dB at 1.29, -31 at 1.32, -51 at 1.35), mouth open to closed on the same frame, and the travel carries through it. Mouth closed f1 to f6, flaps from f7 in one style on each plate (`a-mouth.jpg`, `a13.jpg`).
- **K to K2, 31.90 (f957 to f958):** PASS. Room, door, her head and hand all register, so only he disappears. It reads as "he has gone", not a glitch (`k2.jpg`). Creak 31.45 to 31.85 is before the cut, 10 dB over the bed above 800 Hz, so it should be audible though soft.
- **Join 39.50:** clean hard cut. Grade lifts smoothly over S2a: brightness 117 to 153, saturation 115 to 143, no step, and S2b picks up at the same level (148).
- **Cuts 41.00, 42.60, 43.60:** clean, no leftover strip, no double exposure (`joins.jpg`).
- **Moment 43.60 to 48.40, zoom:** PASS. One smooth sine move 1.30 to 1.80, no stepping. Her face is clear and sad at every point (`moment.jpg`).
- **Moment, crossfades 45.60 to 46.27 and 46.77 to 47.43:** PASS. Midpoints f1379 and f1414 show one face; lids close and open, no doubled eyes or mouth (`xf-m.jpg`). The drawings register.
- **Moment, sharpness:** PASS at phone size. Line art stays clean at 1.80 (`sharp.jpg`). One measured thing, minor #1.
- **Dip 48.40:** clean, cut under the dark, 146 to 7 and back in 12 frames. Dropout scan's f1451 to f1453 are this dip.
- **Last shot 48.40 to 51.00:** PASS. Blink reads; the fade ends on her open eyes (-74 dB at the end).

## 3. Minor

| # | Time | What | Fix |
|---|---|---|---|
| 1 | 45.63 (f1370) | Fine detail softens in one frame as the first crossfade starts, and stays softer to the end of the shot (edge energy 1297 to 716, then about 500). The second L at 47.70 is clearly softer than the first L, in the middle of the shot. Line art still clean; a viewer is unlikely to catch it. Not an encoder keyframe (cause not found; the crossfade layer is the likely source). | Leave, or bake the crossfade into a pre-rendered frame set |
| 2 | 43.6 to 45.6, 47.4 to 48.4 | S2-02aL's lip line has small dashes with white dots, more visible at 1.80 on his hero close-up (`sharp2.jpg`, `sharp3.jpg`) | Clean the lip line on the plate if it is redrawn |
| 3 | 49.17, 50.20 (f1476, f1507) | Blink crossfade: ghost iris under the half lid, 3 to 4 frames, small at this size (`eye.jpg`) | Leave |
| 4 | 48.33 to 48.57 | Dip takes 0.4 s after a 4.8 s slow push, so it reads as quick against the mood | Taste: 8 frames each way if he wants it softer |
| 5 | 41.90, 43.10 | Rail and tick sounds have no drawn event | Leave |
| 6 | whole | -16.6 LUFS, LRA 16.4, true peak -2.6 dBTP, about 2.5 LU under target | Raise at the final join |

## 4. Sounds on picture

| Cue | Time | Onset | Event | Verdict |
|---|---|---|---|---|
| door | 31.45 | 31.45 | before the K2 cut, his hand on the door | OK |
| hand | 40.70 | 40.75 | h7 | OK |
| lean | 41.05 | 41.10 | cut 41.00 | OK |
| breath 1 | 41.15 | 41.15 | her fighting face | OK |
| rail | 41.90 | 41.85 | tilt only | minor |
| breath 1b | 42.65 | 42.65 | cut 42.60 | OK |
| tick | 43.10 | 43.05 | hand held above the tile | minor |
| breath 2 | 43.65 | 43.65 | cut 43.60 | OK |
| breath 3 | 45.90 | 45.90 | lids closing | OK, lands well |
| lie, chest | 48.42, 48.52 | 48.52, 48.62 | through the dip, peak about 48.9 | OK |

Music runs through Scene 2, no steps.

## 5. Scripted

1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 51.00 s, 1530 frames. Flash 0. Black only at the 48.40 dip. Freeze 6.97 to 9.40 in C: false, pat drawings and flap are under the threshold, the frame diff shows them on 5 frame holds. No silence over 1 s at -45 dB.
`check_framing.py`: 12 lines: A, D, J moving shots, plus S2d 1.30 to 1.80, which is his ask.

## 6. Safe zones (`safezone.png`)

- **Clear:** speaking faces, her face through the whole moment, K2's doorway, the tablet in S2c, her face in the last shot.
- **Bottom, y over 1500:** tray and food in S1 and the last shot; her reaching hand in the moment from about 45 s, fingertips leave the frame at 1.80; scattered tablets in S2a and S2b; K's and K2's button hand.
- **Right:** box end in S2b, button in the last shot.
- **Top:** ceiling fan, her hair in overhead M.

## 7. Good, do not break

- The moment: one move, two registered crossfades, breath on the closing lids.
- The K2 cut.
- The grade lift across S2a.
