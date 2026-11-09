# Independent QA: render/s1-test-C16.mp4 (Scenes 1, 2, 3, 69.25 s)

Date 2026-11-04. Own frames and measurements: `build/qa-s1test-C16-indep/` (all 2078 frames in `all/`, t = (N-1)/30).
Bar, by Sourabh's ruling: small placement accepted; only breaks obvious at phone size block.
Not covered: nothing heard by ear or watched in real time. Scene 1 and 2 shots not named below were checked by scans only (flash, dropout, black, freeze).

## 1. Verdict: FAIL

2 blocking, 10 minor, plus no lip flap in Scene 3 (known).

## 2. Blocking

| # | Time | What is wrong | Exact fix |
|---|---|---|---|
| 1 | 56.167 (f1685 to f1686) | In a fixed wide, in one frame: he jumps from the door to the bed, the fallen glass stands up with his hand on it, the puddle on the tray is gone, her smile turns to a frown. About 30% of the frame changes. Then dab sounds at 56.30 and 56.85 play with no towel and no movement, and "glass set down" at 57.20 plays with the glass already down for 1 s. Proof: `s3-jump.jpg`. | Hide it with a cutaway from existing art: hold S3-02h8 (the spill close) for about 0.5 s across 56.17, under "Phir gira diya?", then cut to 03b. Delete s3-dab1 and s3-dab2 (or draw a towel). Move s3-glass to the first frame of 03b. Check the words land on the insert. |
| 2 | 67.367 to 67.733 (f2022 to f2033), then to the end | S3-11b: he is a flat black paper cut-out for 12 frames: ragged edges, skin specks at the shoe, a block arm covering the switch, feet past the door sill, while the hall stays bright orange. At 67.767 he and the hall light vanish in one frame with no sound. In S3-11c, the last image of the film: a dark smudge beside the switch where the arm was removed, the door jamb broken there, soft blurred foot of the black doorway, and a hard-edged box behind the lamp shade with a yellow wall block beside it, though the lamp is off. Proof: `endfull.jpg`, `endzoom.jpg`. | Drop S3-11b: hard cut 11a to 11c on the switch at 67.35. Repaint 11c: door jamb whole, doorway a clean dark shape, remove the lamp box and the yellow block. Redraw 11b only if he wants the silhouette. |

## 3. Scene 3 checks

- **Clock 49.90 to 52.40:** PASS. Hands stay on the pivot, no jitter; hour 3 to 6, minute three turns, eases to 6:00 exactly, 4:00 and 5:00 agree (`clock.jpg`). Window goes day to dusk. Ticks present, fading.
- **Spill keyframes 53.20 to 55.00:** PASS. Tremble on 3,2 holds, room steady; lift, tilt, pour read in order; water starts at f1631 on the tip sound (`spill.jpg`). Dropout scan's f1599 to f1616 are this tremble: false hit. Water is frozen for 0.53 s at the end (minor #3).
- **h8 to S3-03a, 55.00:** cut clean, she and the tray hold, but see minor #1.
- **Hands and bodies at full size:** no broken hand. Glass grip, phone hand (right hand, thumb on picture-right, correct), plug hand, pat hands, switch hand all fine (`hands1.jpg`, `k10.jpg`). Phone moves from his left hand at 56.17 to right at 57.40: small.
- **Cuts:** S3-05b to 05c 58.67 registers. S3-10a to 10b 64.40 registers on the hard pat, room fixed, reads as a push forward: OK. 61.20 and 61.90: minor #2.
- **Continuity:** stain stays on the bed through 62.6, glass stays upright, plug on the floor and charger stay, phone on the nightstand then in his hand, cable hangs after, button stays. Clean.

## 4. Fixes in Scenes 1 and 2

- **Head turn 1.27 to 1.67:** PASS. Six drawings, smooth, mouth closed, no pop into the travel (`turn03.jpg`). Minor #6.
- **Moment sharpness:** CLOSED, measured only. Edge energy falls evenly with the zoom (1795 to about 900), no cliff at the crossfade; C14 dropped from 1303 to 500 in one frame.
- **Blink 48.40 to 48.77:** CLOSED. Steps, no ghost iris (`blink16.jpg`).
- **Line 3 mouth:** PASS. One open per syllable: 20.60, 20.87, 21.13, 21.33, 21.47, round 21.60, lips meet between, closed at the end of the voice (`mouth3b.jpg`). Each open is only 2 frames, so it reads a little snappy. Taste.
- **39.50 grade drop, 47.30 and 49.90 dips:** clean.

## 5. Minor

| # | Time | What | Fix |
|---|---|---|---|
| 1 | 55.00 | Glass flips: mouth lower right, half off the tray in h8; mouth left, fully on the tray in 03a. Stain is near side in h8, far side in 03a. Small in the wide, same class as the fallen box. | His call; flip the glass in 03a if redrawn |
| 2 | 61.20, 61.90 | He pops into the door (time cut, acceptable), then pops to side-on with the phone, which leaves the nightstand in the same frame. | Free fix: move the S3-09 insert (62.60 to 63.20) to between 08a and 08b: the phone is gone from the cable, then he has it. Cable sound lands too |
| 3 | 54.47 to 55.00 | Pour frozen on h7, h8 | Leave, or swap h7 and h8 on 4 frame holds |
| 4 | 55.00 to 56.13 | Her soft smile under "Ohho, Mummy!" after a spill. Saved rule: no random smiles | His call; a neutral or worried face fixes it |
| 5 | 58.35 | Plug drop sound 0.3 s before the picture: plug in his hand to 58.67 | Move to 58.60, or cut 05c earlier |
| 6 | 1.55 to 1.67 | "Dawai" starts while the mouth is held closed for the turn, 3 to 4 frames | Leave |
| 7 | 62.65, 63.00 | Cable sound after the phone is already in his hand; tap on a still cable | Closes with #2 |
| 8 | 49.90 | Clock appears on a table never seen with a clock in the wide | Leave |
| 9 | whole | -15.2 LUFS, LRA 19.5, true peak -1.8 dBTP | Fine for a draft |
| 10 | whole | `check_framing.py` 12 lines: same A, D, J, S2d; nothing from Scene 3 | Mark the lines |

## 6. Known, report only: no lip flap in Scene 3

- 55.10 "Ohho, Mummy! Phir gira diya?": his mouth still (he is small in the wide).
- 63.35 "Be.. ba.. bai.. bai..": her mouth a fixed open shape, about 3 s, the most visible one, and it stays open after the voice.
- 66.33 "Haan haan, bye!": his back, needs no flap.

## 7. Sounds on picture, Scene 3

| Cue | Time | Event | Verdict |
|---|---|---|---|
| lift | 52.60 | glass in hand, wide | OK |
| tip | 54.33 | f1631 | 0 |
| splash, spill | 54.50 | f1635 | 0 |
| rim | 54.63 | h8 | OK |
| door | 55.00 | cut | OK |
| dab 1, 2 | 56.30, 56.85 | nothing | blocker 1 |
| glass | 57.20 | nothing | blocker 1 |
| chirp | 57.50, 57.85 | low battery screen | OK |
| plug | 58.12 | hand with plug | OK |
| plug drop | 58.35 | still in hand | minor #5 |
| charger | 58.67 | cut to 05c | 0 |
| pat, pat 2 | 63.20, 64.40 | cuts | 0 |
| switch | 67.35 | cut to dark | 0 |
| front door, bike | 68.05, 68.60 | off screen, soft | OK |

Music fades out 50.5 to 51.5 over the clock; Scene 3 runs on the room bed at about -36 dB. No steps measured.

## 8. Scripted

1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 69.27 s, 2078 frames (one frame over the plan). Flash 0. Black only at the dips 47.30 and 49.90. Freeze 7.63 to 9.40 false (flap and pat under the threshold). No silence over 1 s at -45 dB.

## 9. Safe zones, Scene 3 (`safezone-s3.png`)

- **Clear:** clock face, phone battery, socket and charger, faces in every shot, his walk out, the switch.
- **Bottom:** tray, glass and food; pour on the bed; plug on the floor at the edge; her hand and button in the last shots.
- **Right:** water pour; the pat hand in 10b.

## 10. Good, do not break

- The clock, the spill, the charger story beat, the stain as a time marker.
- The blink and the moment.
