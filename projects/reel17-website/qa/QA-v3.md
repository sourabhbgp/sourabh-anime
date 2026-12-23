PASS, 8.5 / 10 (no MUST FIX; two small paint faults worth one quick repair pass)

Reviewed: `build/reel17-v3.mp4` against `build/reel17-v2.mp4`, all 684 frames compared by number, changed places looked at as pictures. Frames count from 0 (time = frame / 30). Nobody listened to it or watched it at full speed: the quick turn at 10.2 s and the sound need Sourabh's eye and ear.

## Issues, worst first

1. **11.00 to 12.40 s, frames 330 to 372. NICE, fix first. Smudged neck edge under the jaw.**
   In the look-round pose the black neck outline is missing for about 25 px just under the jaw on both sides, and skin colour blurs into the wall. It is where the front head is pasted on the turned body. Small, but it stays 1.4 s beside his talking mouth. v2 was clean here. On 373 to 375 a short piece of the chin line is also soft.
   Fix: in the `look` drawing, draw the neck outline up to the jaw on both sides and cut the blur off; redraw the chin line in `rise`. One repair covers all frames.
   Proof: `proof/v3-jaw-smudge-0329-0374.jpg`

2. **19.90 to 19.97 s, frames 597 to 599. NICE. Knee repair starts late.**
   On 599 a thin dark vertical line crosses the knee at x 22. On 597 and 598 the knee still ends in the old straight cut. From 600 it is clean. Bottom left corner, mostly under Instagram's caption area.
   Fix: start the knee extension at 597 and overlap it by 2 px so no line shows. The build report says this fault began at 600; it begins at 597.
   Proof: `proof/v3-knee-line-0597-0600.jpg`

3. **19.77 to 19.80 s, frames 593 to 594. NICE. Rough patch above the elbow.**
   The green is gone, but the repair left a shadow with a torn, stepped edge and cut the elbow crease in two. 2 frames.
   Fix: smooth that shadow edge and join the crease, as in frame 595.
   Proof: `proof/v3-sleeve-patch-0593-0595.jpg`

4. **10.50 to 10.53 s, frames 315 to 316. NICE. Claw-like hand on the way up.**
   The hand is palm down (313), rolls to thumb up with curled fingers (315), then is palm down again on the keys (317). It is the correct left hand and a real arm can do it, but the extra roll is needless. The same drawing is in the first turn (124 to 125).
   Fix: only if the art is opened again, a relaxed palm-down hand halfway between 313 and 317.
   Proof: `proof/v3-raised-hand-0313-0319.jpg`

5. **10.87 to 10.97 s, frames 326 to 329. NICE. Blank face for 4 frames.**
   Straight mouth and wide eyes between the page opening and his smile at 330.
   Fix: use the small smile of 309 to 311 on these two drawings.
   Proof: `proof/v3-look-thumb-0324-0381.jpg`

## 1. Turn, tap, look round, thumb (300 to 390)

| Frames | Shoulder, elbow, wrist, hand | Verdict |
|---|---|---|
| 300 to 305 | right arm, elbow by the ribs, palm up, lowering | possible |
| 306 to 308 | right hand coming down beside the thigh, thumb toward the body | possible |
| 309 to 312 | body turning, hands on or just over thigh and armrest | possible |
| 313 to 316 | left forearm in front of him, elbow above the armrest | possible, see issue 4 |
| 317 to 325 | chest to the desk, left arm forward, elbow low, wrist bent down onto the keys; thumb hidden on the far side | possible; the old impossible arm is gone |
| 326 to 329 | arm back, hands over the thighs | possible |
| 330 to 372 | half turned, both hands on the thighs, head round to us | possible |
| 373 to 375 | right hand lifting off the thigh | possible |
| 376 to 390 | right forearm up, back of the hand to us, thumb on picture left, pointing back | possible |

- Right and left hands sit on the right arms; no missing or extra fingers; two legs wherever both should show.
- Gold eye on picture left, brown on right; brown is the near eye in profile, correct. Chair turns with him.
- Turn to the desk: new drawing every 2 to 3 frames, 306 to 317. Quick, but one direction and no skipped angle. Big changes at 330 and 373 are hidden by closed eyes.
- Finger is down on 319 (10.63 s), tap sound at 10.62. The page opens from 319.
- "Toh maine website bana di": mouth opens at 331, voice at 11.02 s; closed on m, b and in the end pause from 367. One mouth style.
- Hair and shoulder never cover the page content or a letter of the address.

## 2. Address bar (551 to 646)

| Check | Result |
|---|---|
| Centre | measured 539.5 on a 0 to 1079 scale: exactly centred |
| In | 551 to 558, rises and fades, slows down at the end, no bounce |
| Hold | same position in every held frame measured, 558 to 641; y 1236 to 1359 |
| Out | fades 640 to 646, gone on 647, before he turns at 650 |
| Face, neck, hands | never touched, also in the lean back (584 to 600) |
| Watermark, page on the monitor | no clash |

## 3. Smudges and blinks
- Brows and fringe on 595 to 596 and 135 to 138: clean. Green sleeve on 593 to 594: gone, see issue 3.
- The dropped blinks (264, 307, 344) look right. The head tilt returns at 266 and 269 in two small clean steps. The new blinks at 330 and 373 sit on the turns.

## 4. Everything else that differs from v2

| Frames | What | Should it? |
|---|---|---|
| 135 to 138 | repaired brows | yes |
| 264 to 270 | blink removed | yes |
| 304 to 377, 379 to 380 | new tap staging | yes |
| 551 to 648 | new bar in, old line out | yes |
| 593 to 596 | repairs | yes, see issue 3 |
| 599 to 652 | knee continued to the edge | yes, but starts late, issue 2 |
| all others | no visible change | |

| Check | Result |
|---|---|
| Sound | identical to v2, bit for bit; -14.0 LUFS, peak -1.8 dB |
| File | 684 frames, 22.80 s, 1080x1920, 30 fps, H.264, AAC 48 kHz stereo |
| Black, frozen, flash, dropout scans | none, 0, 0, 0 |
| Loop | 683 into 0 changes less than 682 into 683: no jump |
| Watermark | unchanged, clear of his hair in the new poses |

QA done
