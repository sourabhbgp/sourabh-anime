# Scene 2 r3c: the breath is gone, nothing else changed (2026-12-21). Checked on frames and numbers; NOT played in real time with sound
- **Made:** `S2-r3c.mp4` (572 f), `hook-s1-s2-r3c.mp4` (1466 f, 48.87 s). `work/build.py` = the r3b script minus the breath code. Spare frames: still `../s2r3b/S2-r3b-spare.mp4`.
- **Picture 522 to 571** = `P-slide-end-r1.png` under the same push only. Nothing put in the breath's place, so he sits still for the last 1.6 s; only the camera moves.
- **Frames against the r3b render:** 0 to 521 are the same files reused; 522 to 571 rendered again: 522 to 536 and 566 to 571 pixel-identical, 537 to 565 differ. (The brief says 536 to 566; the old breath was at zero height on 536 and 566, so those two never held a warp.)
- **Film:** frames 0 to 893 decode md5-identical to r7b; 894 to 1465 md5-identical to `S2-r3c.mp4`. Sound decodes md5-identical to the r3b film (same `join.wav`).
- **One flat picture, tracked in the film from 522 to 571:** both shoulders, wall frame, almirah and book stay within 0.17 px of the push. r3b, same test: shoulders 7.1 and 2.6 px off.
- **Shawl fold:** 0.81 px by that tracker, 0.22 px by a second method (whole patches on the rendered frames; r3b 4.9 px): the tracker sliding along a smooth line, not a warp.
- **Zoom 522 to 571:** measured 1.0291, the push asks 1.0294. **No jump at 536** (frame change 1.47, all of 523 to 571 lie between 1.43 and 1.51).
- **At 522** the frame change is 4.9: the last step of the approved plate slide (arm and plate), pixel-identical to r3b.
- **Encode:** same settings and join as r3b, but held to 3 threads, so frames outside the breath differ from the r3b mp4 only by encoding noise (both 47.95 dB to their renders).
