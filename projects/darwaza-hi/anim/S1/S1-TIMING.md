# Darwaza Scene 1, video step 1 v1: shot timing (reel clock, 30 fps)

Audio: `audio/S1/S1-mix.wav` (music A), reel 5.50 to 40.91; Scene 1 alone = 35.4 s (1062 frames). Joined with the Hook
step 2 = 40.9 s (1227 frames). Build: `build_slideshow.py --audio A|B|file.wav` (B writes `*-B.mp4`).

Shot start = join centre (each join a 0.4 s cosine dissolve centred on it), except H-04 to S1-01: the 0.8 s time
dissolve 6.0 to 6.8 from timing.json and konte. Scene-alone times: subtract 5.5.

| # | Frames | Start | Length | Pose swap | Camera |
|---|---|---|---|---|---|
| 0 | H-04 | 5.50 | 0.50 | - | locked (the Hook's floor frame) |
| 1 | S1-01 | 6.00 | 2.48 | - | push 1.00 to 1.04 (konte box) |
| 2 | S1-02a, S1-02b | 8.48 | 9.24 | S1-02a to S1-02b 11.30 (14 fr) | push 1.00 to 1.06 |
| 3 | S1-03a, S1-03b | 17.72 | 4.68 | S1-03a to S1-03b 20.73 (12 fr) | push 1.00 to 1.04 toward her |
| 4 | S1-04 | 22.40 | 4.85 | - | push 1.00 to 1.02 |
| 5 | S1-05 | 27.25 | 1.80 | - | push 1.00 to 1.04 toward the feet |
| 6 | S1-06a, S1-06b | 29.05 | 3.44 | S1-06a to S1-06b 29.65 (12 fr) | push 1.00 to 1.04 |
| 7 | S1-07a, S1-07b, S1-07c | 32.49 | 6.52 | S1-07a to S1-07b 34.25 (12 fr); S1-07b to S1-07c 36.60 (12 fr) | crop 1.56 with a slow drift, then THE PULL BACK 37.31 to 39.11 to the full plate (log-eased) |
| 8 | S1-08a, S1-08b | 39.01 | 1.90 | S1-08a to S1-08b 39.28 (10 fr) | push 1.00 to 1.02, easing to a stop at 40.91 |

Shortest shot: S1-05, 1.80 s. Every line and beat it follows:

- **H-04**: The Hook's floor frame, locked; the young voice 'Haan...' starts over it at 5.50.
- **S1-01**: 0.8 s time dissolve from H-04 (6.0 to 6.8), the door in the same place; push 1.00 to 1.04.
- **S1-02**: a under 'Wahan ki thand alag hoti hai, beta' (pats 9.23, 10.51); fold 11.07; a to b 11.30 to 11.77 (14 fr), b in on the lift 11.74, holds under his line. Push 1.00 to 1.06.
- **S1-03**: 'Yahin rehne do. Aake pehnunga.' 18.04 to 19.73; her hurt holds 19.73 to 20.73; a to b (the small smile) 20.73 to 21.13 (12 fr), the horn 20.78. Push 1.00 to 1.04 toward her (konte box).
- **S1-04**: Close-up at the door: 'Jao, beta. Khoob bada banna. Meri chinta mat karna.' 22.95 to 26.87. Push 1.00 to 1.02 (konte box).
- **S1-05**: He touches her feet (bend 27.13), her hand on his head. 1.80 s. Push 1.00 to 1.04.
- **S1-06**: 'Bas two-three saal, Mummy. Phir wapas aa jaunga.' 29.35 to 32.15; her hand leaves his head 29.65 to 30.05 (12 fr). Push 1.00 to 1.04 (konte box).
- **S1-07**: From the lane, on the crop [18,26,64,64] with a slow drift. 'Mudna nahi!' 33.63; a to b (grin, hand back over his shoulder) 34.25 to 34.65; b to c (he has got in) 36.60 to 37.00, before the car door 37.01. THE ONE MOVE: pull back 37.31 to 39.11, scale 1.56 to 1.00 (log-eased), she small in the door.
- **S1-08**: Inside, the master: the door shuts, b fully in on the door sound 39.61 (10 fr); holds 1.3 s to 40.91. Push 1.00 to 1.02, easing to a stop at the end.

Not done here (step 1 rule): lip sync, in-betweens (the pats, the fold and lift, the hand on his head, the door), motion design.
