**Verdict:** all 7 points of the brief are drawn and in `board/work/him/frames.json`, ready for the build. Preview: `board/work/him/preview-r2.mp4`. My own check, from strips and full-size crops; I cannot hear it or watch it at speed.
**Images:** 20 calls (14, then 4, then 2 corrections). Weekly Codex limit at 21 %.
**Worst weakness:** in the key tap his upper arm is strongly foreshortened, and the arm goes from the palm to the keyboard with one drawing between (frames 309 to 311). It reads as reaching for the keys, but look at it once at full speed.
**ART2 done**

## Fixed
| Point | Frames | Now |
|---|---|---|
| 1 Turn back (issue 1) | 650 to 667 | head three-quarter away 650, near profile with the body following 653, side view 656, half way 658, then the first turn's drawings backwards, back of the head 667. The hand rises in steps: lap, 45 degrees, keyboard. Space bar pressed from 675 |
| 2 Key tap (issue 2) | 309 to 325 | arm goes back to the desk, fingers on the keyboard 312 to 323, index finger pressed 318 to 320, back on his thigh 326 |
| 3 First turn (issue 4) | 118 to 138 | (a) head turned part way, body still, 118 to 119; (b) chair and forearm half way, 124 to 125, and one step more at 126. Still ends at 139 |
| 4 Surprise (issue 6) | 118 to 199 | level mouth in the turn, lips parted and brows up 146 to 153, new mouths without a smile for "Arre, aap!", smile starts 183, full at 187 |
| 5 Mouth (issue 7) | 531 to 534, 567 to 571 | round on "ho"; small open shape on "bio mein" |
| 6 Lean back (issue 8) | 593 to 594 | one drawing with the shoulders half turned; the goodbye pose starts at 597, one frame later |
| 7 Stiff at 5 to 9 s | 146 to 269 | shoulders and head rise and sink by up to 5 px, dropping on his heard breath out (196 to 206); a small lean with a head tilt 238 to 268, entered and left inside a blink with a half step |

## For the builder
- Format unchanged. **Remove the line in `render.py` that holds frame 659 from 660 on**, or the turn back will not show.
- `preview-r2.mp4` shows him on the still room only, without your camera move. How much of the turn back is seen depends on when the push in starts.
- The breathing sits in layers named `-b1` to `-b5`. There are 131 PNG layers in `layers/`; old ones are kept, not all are used.
- On frames 146 to 153 the mouth is open in a pause on purpose (brief point 4).

## Checks
| Check | Result |
|---|---|
| Frames that differ from round 1 | only 118 to 203, 216 to 270, 309 to 325, 531 to 534, 567 to 571, 593 to 594, 596 to 599, 650 to 671 |
| Arms, hands, fingers, legs in the new drawings | pass: no extra or missing ones seen |
| Eyes | gold on the picture's left, brown on its right; in full profile only the brown eye |
| Changed mouths, every frame as a strip | pass, no doubled mouths |
| Moves, every frame as a strip | pass: both turns, tap, lean back, head tilt |
| Mouth open in other pauses | 0 frames |
| Longest hold of one open mouth | 8 frames: the parted lips before he speaks |
| Gap at the right edge | 0 frames |
| Hair over the big screen, my suggested push | 0 px in the tap; up to 25 px in the turn back |
| Green edges | none visible (at most 7 px of green in the frames measured) |
| Preview | 684 frames, 22.80 s, with sound, no black frames |

## Small things left
- In the 126 drawing (1 frame, and 656 to 657) there is a trace of a smile in profile.
- The Studio picture of S1-03 still shows the parted smile. In the film the smile now comes only after the line.

Rebuild: `board/work/fix2/build2.py`, then `him/timeline.py` and `him/preview.py`. Round 1 timeline and frames are kept in `board/work/fix2/`. Nothing committed; audio, approved references and `build/` untouched.
