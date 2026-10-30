# QA: out/s7-v1.mp4 (hook to S7, 94.8 s), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: S6 (from 66.30) and S7 in full, plus the S5 fixes asked in
qa-s5-v5. I extracted every frame from f1770 to f2843, ran per-frame diffs, phase-correlation shifts on the door,
the handle and his face, and per-frame audio envelopes against every picture event. I also checked mouth strips
frame by frame on both "Hello" lines, made 2x crops of every cut, and read `render_s67.py` and the `mix_s67_v7.py`
clock. The audio (s67-audio-v7) is approved, so only its sync is judged. The known AAC true-peak overshoot is noted
and not counted. Evidence is in
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa7/`
(frames `f/NNNN.jpg` by render frame; strips `door_slam1.png`, `hello.png`, `whisper.png`, `ins.png`, `cut68.png`,
`glow.png`, `clink.png`, `handle.png`, `rim.png`, `y7.png`, `n6c.jpg`).

## 1. Verdict: PASS (fix #1 and #2 before Sourabh sees it)

**0 critical, 2 major, 5 minor.** No MISMATCH and no continuity break. The room never jumps: on every S6 and S7 cut
the door and wall region diffs at grain level (2.5 to 2.6). Lip flap is correct on both "Hello" lines. The glow death
is good. All of qa-s5-v5's fixes landed. The weak point is that the fourteen slams barely move the picture.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 87.19 to 89.85 (f2616 to f2696) | **major** | big event, weak picture | The 14 slams are the loudest moment of the reel (-7 to -10 dB short-term), but the picture barely moves. Phase correlation on the handle gives 0 to 2 px per slam, the same as the 1 to 2 px whole-frame shake, so the door does not move **against** the room. Mean frame diff on slam frames is 2.4 to 2.5, which is the grain floor (it rises to 3.3 only on the three crack frames). The door is near-black, so a 2 to 4 px shift of dark-on-dark pixels shows nothing. On a phone this reads as pounding over a still frame. Frames: `door_slam1.png` (f2615 to f2618, f2643 to f2645). | Make the leaf read as hit, not just shifted: **(a)** 6 to 10 px at the latch edge on the hit frame, as a skew or rotation about the hinge side, so the leaf rattles in its frame while the jamb and wall stay still; **(b)** a 1 to 2 frame brightness dip on the leaf, or the threshold glow strip jumping on every slam (the gap under the door changes as the leaf moves). This is warm, visible, and already established; **(c)** whole-frame shake of 3 to 5 px on slams 10 to 14 as they peak. Then check that phase correlation on the handle against the wall shows at least 5 px. |
| 2 | 74.64 to 77.80 and 78.63 to 81.79 | **major** | dead still | Through the breathing on the line, N6b is one drawing. The push from 1.30 to 1.33 moves only about 5 px in 3 s (measured f2240 to f2330, f2360 to f2450), so each window is a still of about 3 s. The bangle clink (76.19) and the breath "coming closer" get no reaction. | Give him 2 or 3 reaction states inside the one camera: eyes slide toward the door on the clink (76.2), a swallow or a hard blink about 80.0, the hand tightening on the blanket. Or make the push read: 1.30 to 1.40 across the call, eased. |
| 3 | 66.30 to 68.03 (f1989 to f2040), then the cut at f2041 | minor | jump cut / look | The buzz runs for 1.3 s on S5's last state with a 1 px tremble that cannot be seen. Then a same-framing cut on the bell jumps from eyes closed with the phone face down to the lit phone in his hand and a wide-eyed face. His hair also changes from N5g-r's compact rim-lit hair to N6a's bigger curls (`cut68.png`). The room holds. | Make the buzz visible: the phone itself jitters 3 to 4 px with a faint edge light. Hide the turn-over in the insert: cut from S5's last state straight to the insert on the bell, then to N6a. That also removes the same-framing jump. |
| 4 | 71.55 to 71.85 (f2148 to f2156) | minor | cut rhythm | N6a returns for only 9 frames between the insert and N6b, then a same-framing jump puts the phone at his ear. It reads as a flash. | Cut from the insert straight to N6b at 71.55 to 71.85 (the push hides the change), or hold N6a 0.6 s or longer. |
| 5 | 88.13, 88.87, 89.50 (f2644, f2666, f2686) | minor | light continuity | The crack light at the latch gap is a full-height, cool blue-white, perfectly straight line. The corridor has no light source except the warm diya at the floor (the S5 gap light was warm amber, `handle.png` f1939). It reads as a white scan line, not light. dropout_scan flags f2644 and f2666. | Tint it to the diya's amber and weight it to the bottom (strong near the threshold, fading by mid-door). Let it flicker over 2 to 3 frames instead of 1 full and 1 at 0.35. |
| 6 | 89.85 to 94.80 | minor | hold length | The camera is locked for 4.95 s, broken only by the glow dying (0.35 s, f2759 to f2768). "His breath" from 92.5 has no visible breathing. This is designed (SCENES: hard stillness, HOLD 2.0), but the 2.5 s after the glow dies is a full still. | After the glow dies: a 1 to 2 px chest rise on his breaths, or a single blink. Keep the camera dead. |
| 7 | 82.14 to 94.80 | minor | prop logic / "Dark." | After he cuts the call, the phone screen stays fully lit face-up under his hand for 12.6 s, and after 92.2 it is the brightest thing in a frame meant to be "Dark." | Dim the screen to off (an eased fade over 0.5 s) before the glow dies, about 90.5 to 91.0, so the diya's death leaves the room truly dark. Or leave it if S8's torch needs the phone lit (then dim it to 30%). |

Not counted: the AAC true-peak overshoot (being fixed separately). In this MP4: -14.9 LUFS, TP -1.8 dBTP.

## 3. Fixes from qa-s5-v5, checked

| v5 # | Status in s7-v1 |
|---|---|
| 1 N5m to N5o vanish | **Fixed.** Clink audio f1919, cut to N5m f1920, cutaway to his face f1927 to f1938 (0.4 s), back on the door at f1939 with the leaf nearly shut and only a warm jamb strip; she is never seen to vanish (`clink.png`). |
| 2 handle fade | **Fixed.** It settles over about 6 frames (f1939 to f1945), and the jamb strip fades with it (`handle.png`). Thud audio f1940 to f1943; shut f1942. |
| 3 pink rim | **Fixed.** The rim is back to drawn orange (`rim.png` f1960). |
| 4 crown at the bottom edge | Not checked in detail (optional). |
| 5 Y7 lower-lip shadow | **Fixed.** Clean open states (`y7.png`, f1055 to f1071). |

## 4. Say-see

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 66.80 to 68.0 | phone buzz | S5 last state, phone face down on chest (tremble invisible, #3) | MATCH (weak) |
| 68.0 | the bell | cut to N6a, phone lit in his hand (f2041; bell onset f2036 to f2040) | MATCH (+1 frame) |
| 69.30 to 71.55 | ringing | insert: own UI, "Incoming call", "Nani", her photo, red and green; his right hand, thumb side correct for a palm-toward-holder grip, 4 fingers | MATCH |
| 72.1 to 74.2 | BETA "[gulps] Hello...? Kaun?" | N6b, phone at ear, eased push. Mouth: gulp f2177 to f2178 (open 1, small), "Hello" open f2183 to f2193 (voice f2184 to f2192), closed f2194 to f2213, "Kaun" open f2214 to f2222 (voice f2215 to f2222). 4 distinct states, true closed (`hello.png`) | MATCH |
| 74.64 to 77.8 | breathing on the line, clink 76.19 | N6b, mouth closed, no reaction (#2) | MATCH (still) |
| 77.81 to 78.6 | BETA whispered "Hello...?" | open f2337 to f2355, closed from f2356; the loud tail f2357 to f2361 is the line's breath (`whisper.png`) | MATCH |
| 81.79 / 82.14 | call cut / drop | cut to N6c at f2466: phone on his chest, head turned to the door (eyeline goes up-left to the door, correct, `n6c.jpg`); camera eases back to the door | MATCH |
| 83.04 | one soft bangle knock | door framing, 1 px jolt (invisible; acceptable for a soft knock) | MATCH |
| 83.79 to 86.9 | deep breaths behind the door | slow creep toward the door (about 19 to 43 px over 3.6 s, visible) | MATCH |
| 87.19 to 89.65 | 14 slams | picture events on the right frames, but too weak (#1) | MATCH timing, weak picture |
| 89.85 | dead stop | camera dead from f2696 | MATCH |
| 91.85 | diya goes out (sound f2757 to f2758) | glow flickers and dies f2759 to f2768 (red level 11.7 to 1.9, one flicker up at f2763) (`glow.png`) | MATCH (+1 to 2 frames) |
| 92.05 / 92.5 | rain stops / his breath | still frame (#6) | MATCH (off-screen rain; breath unseen) |

## 5. SFX

| Cue | Audio | Picture | Offset |
|---|---|---|---|
| bell | f2036 to f2040 | N6a f2041 | +1 |
| slam 1 | f2616 | f2616 to f2617 | 0 to +1 |
| slams 2 to 14 | peaks f2624, 2630, 2637, 2643, 2649, 2655, 2661, 2665, 2671, 2676, 2681, 2686, 2690 | jolt frames on the render clock (SLAM_T) | at most 1 frame (motion too small, #1) |
| crack light (slams 5, 9, 13) | f2643, 2665, 2686 | f2644, 2666, 2686 | +1 |
| dead stop | sound ends f2696 to f2699 | camera still from f2696 | 0 |
| flame out | f2757 to f2758 | f2759 | +1 to +2 |
| clink (S5) | f1919 | N5m f1920 | +1 |
| thud (S5) | f1940 to f1943 | shut f1942 | 0 |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 94.800 s, 2844 frames.
- blackdetect, freezedetect (n 0.003, 1.5 s), silencedetect (-45 dB, 1 s): none. Freezedetect does not trip on
  #2 or #6 only because of the grain (3.4 sigma); motion was measured separately.
- flicker_scan: 0 flash frames. dropout_scan: 12 suspects: f108 to 111, 150 to 153, 298 to 299 (hook, unchanged),
  f2644 and f2666 (the designed crack-light frames, #5).
- ebur128: -14.9 LUFS integrated, LRA 17.8, true peak -1.8 dBTP.
- check_framing.py: ok (all camera scales at most 1.1).
- I did not play it in QuickTime (no GUI in this session). Every frame was extracted and diffed instead; no frozen
  join was found.

## 7. Genuinely good (keep it)

- One camera: S5's door, the wall and the threshold glow carry through every S6 and S7 cut with no room jump.
- The incoming-call insert: our own clean UI, readable "Nani", her photo, a correct hand, and the ceiling behind it
  as a lying-down POV.
- Lip flap on both "Hello" lines: on syllables, true closed in the pauses, 4 distinct states, no mouth in the breaths.
- N6c's eyeline goes to the door, and the slow creep through the breath behind the door builds well.
- The glow death: a 0.35 s flicker-out with one sputter, on the extinguish sound, which leaves the door dark.
- The S5 cutaway at the clink fixes the vanish cleanly.
