# QA: render/film-FINAL4.mp4 (2026-11-09)

Independent final QA (reel-qa skill). Frames and logs are in scratchpad `qa-final4/`.

## 1. Verdict: PASS (with one major to decide before posting)

There are no criticals and no continuity breaks. There is 1 major (the Scene 4 end wide is now a 1.1 s flash between two
dips) and 3 minors. The technical checks are all clean.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 88.9 to 90.2 (frames 2664 to 2706) | major | join / pacing | The S15 end wide (night room, she lies awake looking at the door) rises out of a dip at 89.2, reaches full level at frame 2688 (89.6), holds only 12 frames (0.4 s) and then dips into Scene 5 at frame 2700. It is visible for about 1.1 s in total, so there are two dips through dark inside about 1.3 s, and it reads as a stutter or micro-shot. In J1/J2 and FINAL3 this shot held 2.2 to 2.4 s. J3 (02:55) cut the last 1.6 s off J2: the picture and `joined-S1S2S4-J3.wav` were truncated at 90.03, and the dip positions are identical to J2. No QA has looked at this ending since J1. Frames: `qa-final4/end-s4.jpg`, `join90.jpg`. | **(a)** Restore it. Rebuild S1-S4 from O2's tail (J2 ends 91.63, audio `joined-S1S2S4.wav`), append FINAL3 from frame 2800 on, and the film becomes about 173.4 s. **(b)** If the trim was on purpose, drop the end wide completely: the stopped-face dip at 88.9 goes straight into the S5 hallway rise, so there is one dip, not two. Do not keep a 0.4 s hold. |
| 2 | whole film | minor | loudness | -15.3 LUFS integrated, about 1.3 LU under the -14 target. This is the same as FINAL3, which was approved. | None needed. Optionally add +1 dB of gain with the limiter at -1 dBTP. |
| 3 | 90.0 on | minor | sync | The tail audio sits 7.7 ms later relative to the picture than in FINAL3 (picture offset 3.3333 s, audio offset 3.3256 s). That is a quarter of a frame and cannot be heard or seen. | None. |
| 4 | 0 to 2.9 vs 158 to 171 | minor | continuity (bookend) | The opening house (D1) and the closing house share the pink wall, door, gate and planters. The window differs: 3 panes in the opening, a 2x3 wooden grid at the end. The light differs too: golden evening at the start, blue-sky morning at the end. The time change fits the story; the window is a design choice already QA'd in the opening. | None, unless Sourabh wants the bookend to match exactly (then redraw D1's window as the S9 grid). |

## 3. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, 5153 frames, 171.77 s. AAC 48 kHz stereo, 171.75 s.
- blackdetect (d 0.2, th 0.10): only 171.47 to 171.73, the designed fade at the end. freezedetect (n 0.003, d 1.5): none.
- flicker_scan: 0 flash frames out of 5153. dropout_scan: 0 suspect frames.
- ebur128 on the MP4: I -15.3 LUFS, LRA 10.6, true peak -1.2 dBTP (passes at -1).
- silencedetect (-45 dB, 1 s): none. Digital zeros appear only in the first 31 ms and as one sample at 103.27 (inside the existing S5 fade, the same as FINAL3).
- Click scan (second difference, 5 ms windows): every hit from 90 s on is identical to FINAL3's hit list, shifted. There are no hits at 42.1 or 90.0.
- check_framing.py: fails only on the old `s1s3.html` HyperFrames compositions, which this Python-rendered film does not use. Not applicable.
- The safe-zone sheet is clean. The only on-screen text is the camcorder label, which sits mid-frame.
- Not played in QuickTime in real time. The frame-by-frame PSNR against the sources covers the stream-join freeze risk.

## 4. Joins

- **Tail identity.** FINAL4 frame N equals FINAL3 frame N+100 from frame 2707 to the end, checked at 10 points, PSNR 47 to 54 dB at offset +1 and 25 to 37 dB at offsets 0 and -1. A visual diff of frame 2760 is null. Scenes 5 to 8 and the narrator are unchanged.
- **Head identity.** Frames 0 to 2699 equal J5 (PSNR 50.8 average). J5's last frame is replaced by the first dip frame, as intended.
- **90.0 picture.** S4's dip is re-rendered from J5's end frame (luma 44, 38, 30, 23, 17, 16, 18) and rises into the hallway. FINAL3 has the same dip curve (45, 39, 32, 24, 19, 16, 20). Clean, but see issue 1.
- **90.0 audio.** The level falls smoothly (-19.6 to -30 dB over 0.6 s). The spectrogram of 84 to 96 matches FINAL3's 87.33 to 99.33: the same music, faded under the same S5 start. No click, gap or jump.
- **42.1.** It is the same drawing and crop, then the designed day-to-night dip (blackdetect clean at d 0.2). The music is continuous through it (`spec-f4-36-48.png`), and the J1 QA verdict stands.

## 5. Continuity across the old and new halves

- **Her.** Grey-streak hair, bindi, blue floral nightie and pink bedding in every scene. The bindi was checked at full size in S1 (8.6 s), S4 and S6 to S8.
- **His clothes.** S1-S2: teal t-shirt, blue jeans, backpack. From S5 on: navy shirt, dark trousers and white sneakers in the hallway and in S6. Barefoot in S7 and S8. Consistent.
- **Call button and plug.** S1-S2: the button is on the bed and the plug is in the socket (about 38 s). S4: the plug lies on the floor next to an empty socket (about 56 s). S7: he plugs it back in (about 138 s). S7-S8: the button is beside her hand. Consistent.
- **Room.** The night over-bed table with plate, glass and bowl in S4 matches the S5 opening wide. The S14 peak plate is a different look (an accepted old note, J1 QA #7).

## 6. What is good (keep it)

- The tail is exact. Picture and audio carry FINAL3 unchanged, and there are no new clicks.
- The opening crane is flicker-free (0 flash frames) and frame 0 shows the house and both characters.
- The true peak and the dips are clean, and there are no frozen, black or flash frames anywhere.
