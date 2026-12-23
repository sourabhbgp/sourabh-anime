**Verdict:** v3 is built and ready for a fresh QA: new address bar, new website tap, QA-v2 issues 1, 2, 3 and 5 fixed (4 left on purpose). 684 frames, 22.80 s, 1080 x 1920, 30 fps, on the unchanged locked wav. My own check, from strips, full-size frames and measurements; I cannot hear it or watch it at speed.
**Files:** `build/reel17-v3.mp4` (16 Mbps), `build/reel17-v3-post.mp4` (6 Mbps, for posting), `build/reel17-v3-nowatermark.mp4`. v1 and v2 untouched (checksums match).
**Worst weakness:** the turn to the desk before the tap is quick, 306 to 317 (0.4 s), because the tap sound is locked. On the way back (326 to 329) his mouth is straight for 4 frames before the smile. Look at 10.1 to 11.2 s at full speed.
**BUILD3 done**

## 1. Web address
| Point | Result | Frames |
|---|---|---|
| Old loose line | gone | |
| In | rises 24 px and fades in, eases out, no bounce, no sound | 551 to 558 (18.37 s) |
| Hold | does not move | 558 to 639 |
| Out | fades, last trace on 646; he starts to turn at 650 | 640 to 647 |
| Centre | bar x 139 to 941, y 1236 to 1360: centre 540.0 of 540 | |
| Face, neck, hands | clear in every pose, also in the lean back (584 to 600). It lies on his shirt and sleeves, and partly on the desk edge and wall | 551 to 647 |
| Safe zone | inside. The right end is 1 px over our 140 px line for Instagram's buttons; the letters end at 890 | |

My skin scan marks pixels under the bar on every frame. At full size (575, 597) they are the orange lamp light on his sleeve, not skin.

## 2. Art round 3, played as drawn
| Frames | What is seen |
|---|---|
| 304 to 317 | palm comes down, head, then shoulders and chair turn to the desk, hand rises in front of him |
| 319 to 321 | finger on the key; the page starts to open on 319 and is fully open by about 323 |
| 326 to 330 | turns part of the way back, looks round to us inside a blink |
| 331 to 370 | line 3a, half turned, hands on his thighs. Every mouth looked at: one style, closed in the pauses |
| 373 to 381 | chair comes back inside a blink, thumb up before line 3b |

His hair and shoulder cover 0 px of the page from 325 to 377, and 1 to 2 px while the thumb is up.

## 3. QA-v2
| Issue | Now | Frames |
|---|---|---|
| 1 Wrong hand at the keyboard (MUST FIX) | **Fixed** by the new staging: his left hand, in front of him | 317 to 325 |
| 2 Smudged brows | **Fixed** | 595 to 596, also 135 to 138 |
| 3 Green under the sleeve | **Fixed** | 593 to 594 |
| 4 Timeline picture | **Left as it is**, as told | 78 to 111 |
| 5 Too many blinks | **Fixed**, the blinks at 264, 307 and 344 are gone. The head tilt now returns with open eyes, in two small steps | 266 to 269 |

**One more fault, found by me, also in v1 and v2: fixed.** In the goodbye pose his knee ended in a straight cut 22 to 26 px inside the left edge (600 to 655, and 7 px at 309 to 310). The renderer now continues the knee out of the picture.

## Every arm as a real body
I looked at each pose and in-between, shoulder, elbow, wrist: back, both turns, palm, tap, look round, rise, thumb, lean in, lean back, goodbye. All possible for a person sitting there. No hand lies behind a chest that faces us. The full list is in `ART-FIX3-REPORT.md`; I agree with it.

## Checks, repeated on the final files
| Check | Result |
|---|---|
| Frames | 684 in all three |
| Sound | no shift against the wav, difference 38.8 dB below the sound (AAC, as before), -14.0 LUFS, peak -1.8 dB |
| Black, frozen, dropout | none |
| Flashing | `flicker_scan.py`: 0. My own scan still marks 664, as in v2: his arm and the lamp pass close to the camera |
| Watermark | unchanged; touches nothing. Only 84 comes within the 12 px margin, where it is still invisible |
| Loop | three times over as one file, first join frame by frame: no step |
| Changed against v2 | the places above. Small encoding differences elsewhere |

## To know
- Rebuild from the project folder: `build/work/all.sh build/work/master-v3.mp4 0 684` (2 min), then `build/work/py.sh build/work/finish.py 430:228:7:9`.
- After the first full render I rendered only 288 to 317 and 576 to 655 again, for the knee, and joined them in. All other frames are identical to the first render.
- New tests: `build/work/linktest.py` (address bar), `build/work/edgetest.py` (cut edges; it measures the drawings before the knee fix, so it still lists those frames). `addr.py` tested the old line and is deleted.

Nothing committed. Audio, approved references and the art agent's files are untouched.
