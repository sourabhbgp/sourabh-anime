# Independent QA: render/s1-test-C11.mp4 (Scene 1 spot check, Scene 2 from 38.50, 54.10 s)

Date 2026-11-04. Own frames and measurements: `build/qa-s1test-C11-indep/` (all 1623 frames in `all/`, t = (N-1)/30).
Bar, by Sourabh's ruling: only breaks obvious at a glance at phone size. Small placement and physics not raised.
Not covered: nothing heard by ear or watched in real time. Sound is measured from the stems and the mix.

## 1. Verdict: FAIL

3 blocking (double exposure twice, one jump), 7 minor.

## 2. Blocking

| # | Time | What is wrong | Exact fix |
|---|---|---|---|
| 1 | 43.50 to 43.73 (f1306 to f1313, worst f1310) | S2-03a to S2-03b crossfade in the macro shot: eight fingers, four sharp and four ghost, about 80 px apart. The hand fills a third of the frame, so it shows on a phone. Same fault as the crossfade removed at 49.70. Proof: `xf-c2.jpg`. | Draw 2 in-betweens and swap on 4 frame holds, 43.47 to 43.73, as the W and h sets do. Quick fallback: hard swap 03a to 03b on the tick at 43.60; the framing is identical, so only the fingers drop. |
| 2 | 45.95 to 46.25 (f1380 to f1388, worst f1384) | S2-04aF to S2-02aF crossfade: spread hand and curled hand on top of each other, about ten fingers. Her eyes, brows and mouth double too. This is the change from fight to fading, at the start of the peak. Proof: `xf-hand.jpg`, `xf-heads.jpg`. | 3 in-betweens of hand and head on 4 frame holds, with the region limited to hand, arm and head. The room already matches. |
| 3 | 51.90 (f1557 to f1558) | Answer to the question: yes, it reads as a jump. Closed eyes do not hide it. In a fixed room her head drops about 160 px in one frame, the pillow appears, her hands drop about 80 px and her mouth changes. 25% of the frame changes. The rest of this scene moves softly, so this is the one pop. Proof: `cut51.jpg`. | 3 in-betweens of the lie-back, eyes closed, on 4 frame holds from 51.77, landing on 05bH at about 52.17 (+0.27 s). Then shift `open10` by the same amount and start the lie sound on the first drawing. |

## 3. Checked, fine

- **Join at 38.50:** clean hard cut from overhead to the floor, same box. No sound step (mix -27 then -24 dB, room and music run through). Brightness 108 to 118, unnoticeable.
- **Scene 1 against C9:** same picture (mean difference 0.0 to 0.5 at 10 times, encoder noise). No black, flash or dropout in it.
- **Arm frames 39.50 to 40.50:** PASS. Holds 4,4,4,4,5,5. Reads as an arm lowering, five fingers, room steady (`armdraw.jpg`). Minor #1.
- **Dips:** all three are clean. Depth 113 to 8 or 12 of 255, no two-picture moment visible, cut under the dark (`dip1.jpg`, `dip23.jpg`).
- **Beat 7 stages 46.74 to 49.70:** PASS. F, H, I, J, K all crossfade with no doubling on the face or hand at each midpoint, because the drawings register (`xf-heads.jpg`). Blink and head sink read.
- **50.14 to 50.47, 51.43 to 51.77, 51.94 to 52.60:** clean; eye closing and opening read well.
- **Black detect:** only the three dips. Flash 0, dropout 0. No freeze in Scene 2.

## 4. Two dips 1.2 s apart

Not broken, but the weakest idea here. Measured: 49.43 to 49.97 dark, 50.63 to 51.17 dark. The picture is at full brightness for only 0.66 s, so beat 8 is barely seen before it goes dark again. Two identical dark pulses, three in 6.6 s with 44.30, read as a pulse or stutter more than two story turns. It could pass as her fading, but that is a guess without watching it. Recommendation: give beat 8 at least 2 s, so the eyes-shut face holds. Length is his call. Minor #2.

## 5. Sounds on picture

| Cue | Time | Audible onset | Event | Verdict |
|---|---|---|---|---|
| hand | 40.20 | 40.25 | h7, arm lowering | OK |
| lean | 40.55 | 40.60 | just after the cut 40.50 | OK |
| breath 1 | 40.70 | 40.70 | reach | OK |
| rail | 41.70 | 41.65 | no drawn event, tilt only | minor |
| breath 1b | 42.95 | 42.95 | cut 42.90 | OK |
| tick | 43.60 | 43.55 | fingers still above the tile, tablet still | minor |
| breath 2 | 44.40 | 44.40 | through the dip | OK |
| slack, breath 3 | 49.70 | 49.70 | dip bottom, drawn state changes under it | OK |
| chest | 50.90 | 51.00 | dip, hand already on her chest | minor |
| lie | 51.90 | 52.00, peak 52.40 | 3 frames late, peak 0.5 s late; closes with fix #3 | minor |

Music runs through, no steps, fades to the end with the room (-34 dB in the last 0.5 s). Designed knots 53.10 to 54.10.

## 6. Minor

| # | Time | What | Fix |
|---|---|---|---|
| 1 | 39.63 | h3: forearm melts into the sheet at its lower end, 4 frames (`arm1190.jpg`) | Leave |
| 2 | 49.70, 50.90 | Dips as a pulse, section 4 | His call |
| 3 | 41.70 | Rail creak, nothing visible | Leave |
| 4 | 43.60 | Tick, no contact | Leave, or lower it |
| 5 | 50.90 | Chest sound, no motion | Leave |
| 6 | whole | -17.0 LUFS, LRA 15.5, true peak -2.6 dBTP. Target about -14, now 3 LU low | Raise at the final join, once all scenes are in |
| 7 | 40.5 to 50.9 | Safe zone below | Leave |

## 7. Framing and safe zones, Scene 2

`check_framing.py`: same 9 unmarked moving-shot lines (A, D, J); nothing from Scene 2 (S2b 1.10, S2d 1.045).
Half-frame rule holds in every shot except the macro hand, an insert.

Sheet: `safezone-s2.png`.
- **Clear:** her face in every shot, the reaching hand in S2b and S2d, the tablet in S2c (x about 900, y about 1440, close to the edge).
- **Bottom, y over 1500:** scattered tablets in S2b, S2d, S2e; the tray and plate in S2f.
- **Right, x over 940, y 900 to 1500:** right end of the pill box in S2b, S2d; call button in S2f.
- **Top, y under 230:** curtain and plant; ceiling fan in S2f.
- Pill box: mostly clear. The gap between hand and tablets, the point of the beat, stays in the clear area in S2c only. In S2b and S2d the tablets sit under the caption.

## 8. Good, do not break

- The arm set and the h drawings' timing.
- Beat 7's stages: the registered drawings.
- The hand-to-wide dip at 44.30.
- The join.
