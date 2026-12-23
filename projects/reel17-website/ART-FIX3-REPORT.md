**Verdict:** the impossible arm is gone. He now turns to the desk, reaches forward and taps, looks round to us for "Toh maine website bana di", then comes back for the thumb. In `board/work/him/frames.json`; preview `board/work/him/preview-r3.mp4`. My own check, from strips and full-size crops: I cannot hear it or watch it at speed.
**Images:** 11 calls. Weekly Codex limit at 21 %.
**Worst weakness:** the turn to the desk is quick, 13 frames from the lowered palm (304) to the hand over the keys (317), because the tap sound is locked at 10.62. Look at it once at full speed.
**ART3 done**

## New staging
| Frames | Seconds | What he does |
|---|---|---|
| 304 to 305 | 10.13 | palm starts to come down |
| 306 to 312 | 10.20 | head leads toward the screen, then shoulders and chair |
| 313 to 316 | 10.43 | side view, left hand rises in front of him |
| 317 to 318 | 10.57 | hand over the keys, eyes on the screen |
| 319 to 321 | 10.63 | **the press** |
| 322 to 325 | 10.73 | fingers lift, he watches the page open |
| 326 to 329 | 10.87 | body comes part of the way back, head first |
| 330 to 372 | 11.00 | half turned, looks round to us, quietly proud, says line 3a. Both hands on his thighs. Blink at 330 as the head arrives |
| 373 to 380 | 12.43 | chair comes back inside a blink, right arm rises |
| 381 on | 12.70 | thumb, before line 3b at 12.90 |

The three old tap drawings are deleted and were not used as references.

## Points added from QA-v2
| Issue | Result |
|---|---|
| 1 Wrong hand | It is now his LEFT hand, the arm nearest the keyboard once he has turned, as in the opening shot. We see it from the little finger's side, thumb hidden behind |
| 2 Smudged brows, 595 to 596 | redrawn clean. The same drawing is used at 135 to 138, so I fixed it there too |
| 3 Green sleeve, 593 to 594 | dark mustard now, specks on the arm cleaned |
| 5 Blinks | 264 to 270 and 344 to 350 dropped. The one at 307 to 313 went too, he is turning there. The next ones sit on the two turns (330, 373) |
| 4 Timeline picture | left alone, as asked |

## Every arm in the film, as a real body
Right arm = picture left when he faces us. "In front" = on the chest side.

| Pose | Frames | Chest faces | Hand and elbow | Possible? |
|---|---|---|---|---|
| back, back-press | 0 to 117, 667 to 683 | the desk | left hand on the keyboard in front, elbow bent on the armrest, thumb toward his middle | yes |
| turn-1h, 2n, 3n | 118 to 123, 660 to 666 | desk, then left | same left arm turning with the chair, hand in front | yes |
| turn-3d, 3c, 3bn | 124 to 127, 313 to 316, 326 to 327, 656 to 659 | picture left | left forearm in front of the belly, elbow at his side | yes |
| turn-4n, 5n, 6n, 7n | 128 to 138, 328 to 329 | left, then us | both hands on or just over the thighs | yes |
| front, tilt-1, tilt-2 | 139 to 276, 492 to 493 | us | both hands on the thighs | yes |
| arm-a1 | 277 to 278, 490 to 491 | us | right hand hangs over the armrest, thumb toward his body | yes |
| arm-a2, palm | 279 to 305 | us | elbow by the ribs, forearm out in front to the side, palm up, thumb on top | yes |
| look-1 | 306 to 308 | almost us | right hand coming down above the knee, thumb toward his body | yes |
| bye-h1, bye-h2 | 309 to 312, 650 to 655 | half left, left | hands on thighs | yes |
| **key-up, key-down** | 317 to 325 | the desk, picture left | left upper arm forward and down, elbow bent below the sleeve, forearm up to the keys in front of him, palm down | yes |
| **look** | 330 to 372 | half left | both elbows bent, hands on the thighs, head turned about 45 degrees to us | yes |
| **rise** | 373 to 375 | us | right hand lifting off the thigh | yes |
| arm-b1, b2, thumb | 376 to 489 | us | elbow by the ribs, forearm up, back of the hand to us, thumb points back at the screen | yes |
| lean-1, 2, 3, lean | 494 to 592 | us, leaning in | forearms on the thighs, hands meet between the knees | yes |
| lean-m, turn-7, bye | 593 to 649 | half left | hands on thigh and armrest | yes |

The only pose that failed this test was the old tap.

## For the builder
- Page opening: the press lands on **319 (10.63 s)**. His hair and shoulder cover 0 px of the screen from 317 to 325 and at most 3 px up to 380, measured with my suggested push. Check again with your camera.
- Format unchanged. Layers changed under the same names: `turn-7`, `turn-7n`, `lean-m`. Clear any cache of them.
- On frames 146 to 153 the mouth is open in a pause on purpose (round 2).

## Checks
| Check | Result |
|---|---|
| Timeline frames that differ from round 2 | only 264 to 270, 304 to 377, 379 to 380 |
| Same timeline, repaired drawings | 135 to 138, 593 to 596 |
| Lips on line 3a | same locked mouth chart as before |
| Missing files, gap at the right edge | none |
| Preview | 684 frames, 22.80 s, with sound |

## Small things left
- A tiny yellow tick (a few pixels) beside his hair on picture left, seen in the look-round pose, where I use the approved front head.
- The head tilt now returns at 266 to 269 with open eyes, since that blink was dropped. It moves in two small steps.

Rebuild: `fix2/build2.py`, `fix3/build3.py`, then `him/timeline.py` and `him/preview.py`. Nothing committed; audio, approved references and `build/` untouched.
