FAIL, 8 / 10 (one MUST FIX: a wrong hand for 12 frames; everything else is ready)

Reviewed: `build/reel17-v2.mp4`, 684 frames. Frame numbers count from 0 (time = frame / 30). I compared frames, strips and numbers. Nobody listened to it, so voice and music still need Sourabh's ear.

## Issues, worst first

1. **10.40 to 10.80 s, frames 312 to 323. MUST FIX. A left hand is drawn on his right arm at the keyboard.**
   He faces us, so the arm on picture left is his right arm. We see the back of the hand with the fingers pointing away from us, so the thumb must be on picture LEFT. It is on picture RIGHT. It looks like the hand from the opening shot (frame 100), where he sits with his back to us and that hand really is his left. The thumb also changes sides against his own hand just before and after (308 to 311, 324). This is the moment the key tap and the website pull the eye there.
   Fix: in both drawings (the resting hand 312 to 317 and 322 to 323, the pressed finger 318 to 321) flip only the hand left to right at the wrist, so the thumb is on picture left and the index finger beside it does the press. Keep the forearm, sleeve, shoulder, head and timing. Check the wrist outline and that the finger still lands on the keyboard at 318 to 319.
   Proof: `proof/v2-key-hand-0308-0326.jpg`

2. **19.83 to 19.87 s, frames 595 to 596. NICE. Smudged brow in one in-between.**
   Both eyebrows have a brown, blurred edge, there are small orange scratches in the hair over his gold eye, and a soft dark smear on the fringe. It is a paste edge, on screen for 2 frames.
   Fix: repaint the brows and fringe in that drawing with the clean lines of frame 594.
   Proof: `proof/v2-brow-smear-0594-0596.jpg`

3. **19.77 to 19.80 s, frames 593 to 594. NICE. Green patch under the sleeve.**
   The inside of the mustard sleeve on picture left is green, with a few speckles on the arm beside it. 2 frames.
   Fix: recolour the green to the dark mustard used inside the sleeve in the other poses, and clean the speckles.
   Proof: `proof/v2-green-sleeve-0592-0594.jpg`

4. **2.6 to 3.7 s, about frames 78 to 111. NICE. The timeline does not match the film in the player.**
   The player shows Mummy on the floor, but the clip under the playhead is the sunny street with the car. In v1 the timeline matched. Very few viewers will notice.
   Fix: put a floor thumbnail back in the clip under the playhead (3.1 s on), or leave it if removing the fall pictures was on purpose.
   Proof: `proof/v2-timeline-0072-0102.jpg`

5. **6.57 to 12.53 s, frames 197 to 376. NICE. He blinks a little too often.**
   Blinks start at 197, 236, 264, 307, 344 and 370, about one a second. Each one is well drawn (half, closed, half).
   Fix: drop the blink at 264 to 270, and the one at 344 to 350. Keep the others, which sit on a turn of the head or eyes.

## Checked and good (do not break)

| Check | Result |
|---|---|
| File | 1080x1920, 30 fps, 684 frames, 22.80 s, H.264, AAC 48 kHz stereo |
| Black, frozen, flash, dropout scans | none, 0 flash frames, 0 suspect frames |
| Sound against `audio/reel17-audio-r2.wav` | same recording, 0 samples offset, difference 38.8 dB below the signal (AAC encoding); -14.0 LUFS, peak -1.8 dB; no silence |
| Pull back 0.00 to 3.95 | one smooth move, zoom speed rises and falls evenly, no swap, no doubled edge; the soft frame 29 is the film's own blur before its cut |
| Turn to us, 118 to 140 | reads as a person turning: head first, then arm, chair and body; every pose holds 1 to 4 frames; 124 to 125 is now one held drawing, not a jump |
| Turn back, 650 to 665 | he looks at the screen, turns and brings his hand to the desk while the camera goes past him. Reads clearly |
| Legs, arms, fingers | none missing, none extra, in the poses and in-betweens; thumb sides right everywhere except issue 1 |
| Eye colours | gold on picture left, brown on right in every front pose; brown is the near eye in profile, which is correct |
| Address on the monitor | large, readable on a phone; his hair touches only the empty end of the bar, never a letter |
| Address line, 18.30 to 21.70 | y 232 to 303, x 77 to 922, inside the safe zone, about 20 px clear of his hair at the closest, never on his face |
| Watermark | in at 84 to 90, out at 650 to 656, on empty wall in every frame I checked, clear of hair, lamp, monitor and address line |
| Loop, 683 into 0 | same picture, no jump |
| "Kitne aaye?" | nothing from it; every thumbnail in the editor is from Darwaza |

| Line | Lips | Picture |
|---|---|---|
| 1 Arre, aap! | on the words, closed in the gap and after | MATCH, surprised first, smile after |
| 2 Sab poochte hain | on the words, closed in pauses | MATCH, palm opens on the question |
| 3a website bana di | on the words | MATCH, home page and address showing |
| 3b Kahani, awaaz, tasveerein | on the words | MATCH, Kahani, Awaazein, Pictures, Sab jodna arrive with their words |
| 4a Aap bhi bana sakte ho | on the words, round mouth on "ho" | MATCH |
| 4b Link bio mein | on the words | MATCH, address line fades in |
| 5 Chalo, milte hain | on the words, closed before he turns | MATCH |

Head does not pop between mouths. Faces are surprised, amused, proud, warm and easy; the straight mouth at 128 to 145 is him noticing us, not stern.

## Old issues from QA-v1

| v1 issue | Now |
|---|---|
| 1 He never turns back | Fixed |
| 2 Website opens by itself | Better: the hand is on the keyboard and presses on the sound, but it is the wrong hand (issue 1 above) |
| 3 Watermark on Mummy's head | Fixed, none on the film |
| 4 Two jumps in the first turn | Fixed |
| 5 Ghosted edges in the push in | Fixed, now an even blur |
| 6 Weak surprise | Fixed, neutral then surprised, smile after the line |
| 7 Wrong mouth on "ho" | Fixed |
| 8 Body snaps before the goodbye | Fixed by two in-betweens, which carry the small paint faults in issues 2 and 3 |

## v2 against v1, places nobody listed

- The player on the monitor now fades to a dark play button after the film stops (105 to 114). That is better: Mummy's hurt face no longer sits beside his smile.
- The editor's thumbnails and timeline changed (issue 4).
- He now tilts his head on 238 to 268 and it moves cleanly.
- Frames 326 to 592 are the same as v1 except the mouths at 531 to 534 and 567 to 571. Nothing good was broken.

QA done
