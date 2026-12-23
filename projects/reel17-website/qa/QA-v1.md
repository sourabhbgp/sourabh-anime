FAIL, 6.5 / 10

Reviewed: `build/reel17-v1.mp4`, 684 frames. Frame numbers count from 0 (time = frame / 30). I compared pictures, strips and numbers; nobody listened to it, so voice and music still need Sourabh's ear.

## Issues, worst first

1. **21.67 to 22.10 s, frames 650 to 662. MUST FIX. He never turns back.**
   He keeps facing us with the same smile and open eyes while the camera zooms past, and his face is cut by the right frame edge (655 to 660). The chair sound runs at 21.80 with no chair turning. The approved plan says he turns back to the screen. It reads as "the camera leaves him".
   Fix: draw the turn: about 4 drawings from frame 650, head first (three-quarter away, profile, back of head), body and chair after, moving with the chair sound from 654. The camera should start its fast move about 4 frames later, so at least the head turn is seen before he leaves the frame at about 660. The audio is locked: move the picture only.
   Proof: `proof/turn-back-0650-0662.jpg`

2. **10.40 to 10.83 s, frames 312 to 325. MUST FIX. The website opens by itself.**
   The key tap sounds at 10.62 (frame 318.6) and the page changes at 319, but his arm hangs straight down beside the chair with the hand below the frame. The keyboard is behind him on the desk, untouched. The gesture contradicts the sound.
   Fix: redraw this arm pose (and its in-between) so the picture-left arm goes back to the desk with the fingers on the near edge of the keyboard, held 314 to 322, with a small finger press at 318 or 319. Eyes to the screen are already right.
   Proof: `proof/key-tap-0316-0322.jpg`

3. **0.60 to 2.10 s, about frames 18 to 62. MUST FIX. The watermark sits on Mummy's head.**
   It touches the back of her hair in the fall, then lies on her white hair for the whole floor close-up, where "Sourabh Anime" also cannot be read. That breaks the watermark rule (clear of faces, hair, props). It is also on her sari at 0.00 to 0.57 and 22.3 to 22.8, and crosses the monitor's edge at about 70 to 80 and 662 to 668.
   Fix: keep the present place only while it is on the empty wall: fade in over frames 84 to 90, fade out over 650 to 656, none on the film part. If he wants it on the film too, choose a clear floor area there and test every frame.
   Proof: `proof/watermark-hair.jpg`

4. **3.90 to 4.17 s, frames 117 to 118 and 124 to 125. MUST FIX. Two jumps inside the first turn.**
   The turn as a whole reads as a person turning, and the order (head, then body) is right. But at 117 to 118 the head goes from the back of the head to a full profile in one frame, with the body still. At 124 to 125 the chair swings from a back view to nearly side on, the raised hand drops to lap height, and the head goes from profile to three-quarter, all in one frame. The other steps are much smaller.
   Fix: add one drawing in each gap: (a) head about 45 degrees away, cheek and ear showing, body as in 117, for 2 frames; (b) chair back about halfway, forearm halfway down, head just past profile, for 2 frames. Take the frames from the 4-frame hold at 118 to 121 and the 3-frame hold at 122 to 124. End the turn at the same time.
   Proof: `proof/turn-0117-0140.jpg`

5. **21.9 to 22.4 s, frames 657 to 672. NICE. Ghosted edges in the push in.**
   The motion blur looks like separate copies: "Awaaz / Sound / Kamra", the timeline marks and his eye show doubled edges. It is fast, so most viewers will not see it.
   Fix: more blur samples per frame (16 or more) or a shorter shutter for these frames.
   Proof: `proof/tap-end-0672-0678.jpg` (first two frames)

6. **4.65 to 5.80 s, frames 139 to 174. NICE. Surprise is weak.**
   He already smiles from frame 118, before he has seen us, so "Arre, aap!" is only pleased, not caught.
   Fix: neutral mouth on the turn drawings (118 to 138), brows up and lips slightly parted at 146 to 154, smile arriving after the line.

7. **17.70 to 17.83 s, frames 531 to 534. NICE. Wrong mouth on "ho".**
   The word "ho" gets the wide teeth mouth. Fix: use the small round mouth for these 4 frames.

8. **19.73 to 19.77 s, frames 592 to 593. NICE. Body snaps from front to angled.**
   Shoulders, both arms and the chair arm change in one frame. It lands in a pause, so it is seen.
   Fix: one in-between with the shoulders half turned, 2 frames.

## Checked and good (do not break)

| Check | Result |
|---|---|
| File | 1080x1920, 30 fps, 684 frames, 22.80 s, H.264, AAC 48 kHz stereo |
| Black, frozen, flash, dropout scans | none, 0 flash frames, 0 suspect frames |
| Sound against `reel17-audio-r2.wav` | same start (0 samples offset), difference 38.8 dB below the signal, which fits AAC encoding; -14.0 LUFS, peak -1.8 dB |
| Pull back 0.00 to 3.95 | one smooth move, no swap, no speed jump, no doubled edge; the space bar press at 3.40 is drawn and on its sound |
| Loop, frame 683 into 0 | same picture, no jump visible |
| Eye colours | right in every pose, including the profile (brown is the near eye there) |
| Legs, arms, hands | no missing leg, arm or finger, no extra finger found in the poses and in-betweens; thumb side right |
| Head and blinks | head stays locked between mouths; blinks have half-closed steps and are not too regular |

| Line | Lips | Picture |
|---|---|---|
| 1 Arre, aap! | on the words, closed after | MATCH |
| 2 Sab poochte hain | on the words, closed in the pauses | MATCH, palm opens on the question |
| 3a website bana di | on the words | MATCH, home page and address showing |
| 3b Kahani, awaaz, tasveerein | on the words | MATCH, Kahani, Awaazein, Pictures, Sab jodna arrive with their words |
| 4a Aap bhi bana sakte ho | on the words, except issue 7 | MATCH |
| 4b Link bio mein | on the words | MATCH, address line fades in |
| 5 Chalo, milte hain | on the words, closed by 21.67 | MATCH |

- Address bar on the monitor is large, readable on a phone and never covered by hair or hand. The address line sits at about y 235 to 305, x 60 to 922: inside the safe zone and about 16 px clear of his hair at the closest.
- Faces are warm and friendly throughout, never stern. The closest face is about 40 % of the width.
- Nothing from "Kitne aaye?" seen. No em-dash, no private data seen.

QA done
