**Verdict:** v2 is built and ready for a fresh QA: all 8 QA issues fixed, 684 frames, 22.80 s, 1080 x 1920, 30 fps, on the unchanged locked wav. My own check, from strips, full-size frames and measurements; I cannot hear it or watch it at speed.
**Files:** `build/reel17-v2.mp4` (15 Mbps), `build/reel17-v2-post.mp4` (6 Mbps, for posting), `build/reel17-v2-nowatermark.mp4`. v1 files untouched (checksums match).
**Worst weakness:** the turn back is short. He turns to a clear side view (650 to 662), but the camera passes him at about 664, before the back of his head shows. His tap on the space bar at 22.50 is still only heard.
**BUILD2 done**

## QA issues
| # | Issue | Now | Frames |
|---|---|---|---|
| 1 | He never turned back | **Fixed.** All new drawings play, the hold on 659 is gone, the fast camera move starts 4 frames later | head away 650, body follows 653, side view 656, hand rising 658 to 663, out of frame by 666 |
| 2 | Website opened by itself | **Fixed.** Hand on the keyboard 312 to 323, finger pressed 318 to 320, page starts to open at 319 | 312 to 323 |
| 3 | Watermark on Mummy | **Fixed.** None on the film. Same place on the wall. Off at 84, full by 90; starts to fade after 650, gone at 656 | seen 85 to 655 |
| 4 | Two jumps in the first turn | **Fixed.** Both missing drawings are in | 118 to 119, 124 to 126 |
| 5 | Doubled edges in the push in | **Fixed.** More samples were not the answer: v1 already had 21 to 33 per frame here. The shutter is now about half as long with soft ends, at least 18 samples | 657 to 672 |
| 6 | Weak surprise | **Fixed.** Level mouth in the turn, lips parted when he finds us, smile after "Arre, aap!" | 146 to 153, smile from 183 |
| 7 | Wrong mouth on "ho" | **Fixed.** Small round mouth; "mein" has a small open shape | 531 to 534, 567 to 571 |
| 8 | Body snapped in the lean back | **Fixed.** Half-turned drawing added. Still a quick move | 593 to 594 |

## Mummy behind his smile
- He pauses the film at 102; the player dims smoothly to dark with a white play sign by 115 (0.43 s), before he starts to turn at 118. It stays dark until the website opens.
- Three small pictures and three timeline clips that showed her falling or on the floor are now calm Darwaza shots: young Mummy walking, Mummy at the door, the car outside. Clips 1, 2 and 6 did not show her fallen and stay.
- **Side effect:** during the pull back those clips no longer match the film in the player. The timeline is also brighter and greener than before.
- At the end the film fades back up from 657 to 668, while he looks at it. Screen brightness moves in small steps both times: no flash.

## Checks of round 1, repeated
| Check | Result |
|---|---|
| Frames | 684 in all three files |
| Sound | same start as the wav, difference 38.8 dB below the sound (AAC, as in v1), -14.0 LUFS, peak -1.8 dB |
| Black or frozen frames | none in the main and post files |
| Flashing | the scan marks 664; it is not a flash. Brightness rises and falls over 657 to 668 as his arm and the lamp pass close to the camera |
| Picture jumps | only the film's own cuts and his changes of drawing |
| Watermark, every frame, 12 px margin | touches no skin, page, address line or monitor. Only 84 comes within the margin, and there it is still invisible |
| Loop | three times over as one file; first join looked at frame by frame: no step |
| Address line | none of his pixels touch the letters, smallest gap 15 px |
| Hair over the website | 3 px or less while his thumb is up; up to 33 px at the right edge in the lean (16.5 to 19.8 s) |
| Safe zones | address and watermark places unchanged from v1 |
| Strips looked at | pull back, both turns, tap, lean back, push in, loop: every frame. Surprise and head tilt: every 2nd or 3rd frame. Changed mouths: every frame |

## To know
- 0:03:29 on the editor's clock is seconds and frames, as before.
- `brand/watermark/README.md` has one new line for this case.
- Rebuild from the project folder: in `screen/work/` run `node render.mjs` (70 s; `screen/screen.mp4` is now the v2 screen), then `build/work/all.sh build/work/master-v2.mp4 0 684`, then `build/work/py.sh build/work/finish.py 430:228:7:9`. `build/work/master.mp4` (v1) and `master-v2.mp4` are intermediates.

Nothing committed. Audio, approved references and the art agent's files are untouched.
