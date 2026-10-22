# Face and hands QA: p2-v6-draft-1.mp4

Video: out/v5/p2-v6-draft-1.mp4, 1341 frames at 30 fps (44.7 s). Every 3rd frame was checked (447 frames), with her head cropped at full resolution per shot. Every frame (1 of 1) was checked around each panel swap and dissolve. Crops of the bad frames (enlarged 2x) are in `reviews/faceqa-p2-v6/`.

## Verdict: FAIL (2 in-shot face ghosts, plus face-on-face dissolves at shot joins)

The drawn panels themselves are clean. In every held frame: one set of eye and brow lines, the mouth is present and drawn into the face, no rectangle or brightness seam around the mouth, no glow or haze on the skin, and the bindi is present. The lip flap in shot J (25.0 to 30.8 s) matches the face's line weight and the darker grade. The failures are all in transitions: two different faces are dissolved over each other, so for a few frames she has two pairs of eyes, two bindis or two mouths. That is the same "pasted face" look the creator flagged before.

## Per shot

| Shot | Time | Content | Result |
|---|---|---|---|
| A | 0.0-1.4 | 2022, hand stirring kheer (no face) | PASS |
| A>B join | 1.40-1.60 (f42-48) | Stirring close-up dissolves into her face | MINOR: a faint face over the pot, normal cross-dissolve; acceptable |
| B | 1.6-10.5 | 2022 close-up, talking happily, keypad phone at picture-left ear (her right hand) | PASS on faces. Smile: big and open-mouthed (see Smiles) |
| B panel swap | 10.53>10.60 (f317>318) | Hard cut from smile to wince | PASS (clean cut, no ghost) |
| B wince | 10.6-13.0 | Wincing, eyes shut | PASS |
| **B wince>worried** | **13.03-13.13 (f391-394)** | **Dissolve between two close-up panels of the same face** | **FAIL: doubled eyes (shut and open together), doubled brows, two noses and mouths offset. Worst at f392-393 (13.07-13.10)** |
| B worried | 13.17-13.9 | Worried look up, phone at ear | PASS |
| B>C join | ~13.9 (f417) | Dissolve | PASS (only hair and background lines overlap) |
| D | 15.3-17.0 | Mid shot, phone at ear (15.3-15.57), then looking down at the keypad phone (15.6-17.0) | Faces PASS. Swap at f467>468 is a hard cut, clean. **Hands: from 15.6 s the phone is in her LEFT hand (the hand on picture-right of a camera-facing figure), while she holds it at her RIGHT ear in every other phone shot.** The screen faces her (we see the back of the phone): PASS |
| C>D join | 15.30 (f459) | Dissolve from the wide shot | MINOR: the wide shot's background ghosts over her shoulder; the face is single |
| **D>E join** | **17.0-17.1 (f510-513)** | **Dissolve from the mid shot into the eating close-up** | **FAIL: two Nani faces overlap at different scales. f513 shows a second ear, jaw and bangle line across her cheek** |
| E | 17.2-18.7 | Sad look, then eating kheer with a spoon (right hand) | PASS. The mouth meets the spoon correctly |
| E>F join | 18.80 (f564) | Dissolve to the wide shot | MINOR: wide-shot ghost over the face; single face |
| F | 18.8-21.0 | Kheer pot insert (no face) | PASS |
| G | 21.2-22.2 | Sad, eyes down (2022 closing beat) | PASS. f633-636 is a dissolve from the pot (brass over the face at 21.1-21.2), acceptable |
| **G>H join** | **22.2-22.5 (f666-675)** | **Dissolve from the 2022 sad face into the 2024 combing face** | **FAIL: two faces overlap. f669-672 show both sets of eyes and brows and both saree borders across the face** |
| H | 22.5-24.1 | 2024, combing her hair, soft smile looking up | PASS on faces. Hands PASS (comb hand: five fingers) |
| H>I join | 24.10 (f723) | The phone UI ("Sourabh / mobile", green button) fades in over her face | MINOR: the green button sits on her cheek for about 2 frames |
| I | 24.2-24.9 | Over-the-shoulder view: smartphone in her left hand, screen toward her, right index finger presses the green button | PASS (the press hand is correct, bangles are consistent) |
| **I>J join** | **24.9-25.0 (f747-750)** | **The over-the-shoulder view (with the calling UI) dissolves into the close-up** | **FAIL: the green call button glows over her left eye and the "Sourabh calling" text runs across her forehead in f750 (a glow on the face)** |
| J talking | 25.0-30.7 | Phone at picture-left ear (her right hand), lip flap | PASS. The mouths match the line weight and the grade, with no seam. The eyes and bindi stay fixed |
| **J talk>listen** | **30.77-30.83 (f923-925)** | **Dissolve between the talking panel and the listening panel (the head shifts left and up)** | **FAIL: two bindis, two pairs of eyes (one pair half-shut, one open), a double nose and a double mouth. Worst at f924-925 (30.80-30.83)** |
| J listening | 30.9-37.0 | Listening; smile panel from 32.83 to 36.33, neutral at 36.37 | PASS (hard cuts at f984>985 and f1090>1091, no ghost) |
| J sad | 37.03-37.7 | Head down, eyes closed, phone gone | PASS (hard cut at f1110>1111). The phone vanishes between panels, which reads as a cut and is acceptable |
| **J>K join** | **37.7-37.9 (f1131-1137)** | **Dissolve from the sad close-up into the profile** | **FAIL: the J face (eyes, brows) ghosts over the K profile's face and hair; at f1134 a second set of eyes floats beside the profile** |
| K | 37.9-38.8, 42.7-44.6 | Profile at night; the 11:59 phone insert sits between (39.0-41.0) | PASS (one profile, no mouth needed in profile, the ear and earring are consistent). Fades to the phone insert at f1164-1167: MINOR, the profile fades over the phone |

## All bad timecodes (frame numbers at 30 fps)

1. 13.03-13.13 s (f391-394): ghost face inside shot B (wince dissolves into worried). Crops: `f0392_13.07s.png`, `f0393_13.10s.png`
2. 17.03-17.13 s (f511-514): two faces at shot join D>E. Crop: `f0513_17.10s.png`
3. 22.2-22.45 s (f666-674): two faces at join G>H. Crops: `f0669_22.30s.png`, `f0672_22.40s.png`
4. 24.97-25.03 s (f749-751): call UI glow over her eye at join I>J. Crop: `f0750_25.00s.png`
5. 30.77-30.83 s (f923-925): ghost face inside shot J (talking dissolves into listening). Crops: `f0924_30.80s.png`, `f0925_30.83s.png`
6. 37.7-37.87 s (f1131-1136): close-up eyes over the profile at join J>K. Crops: `f1131_37.70s.png`, `f1134_37.80s.png`
7. Hands, 15.6-17.0 s (f468-510): keypad phone in her LEFT hand. In 2022 she holds it at her right ear. Crop: `f0468_15.60s.png`

Minor (no fix needed unless he wants it): 1.5 s (f45), 15.3 s (f459), 21.2 s (f636). These are normal cross-dissolves where the background or props ghost over a single face.

## Fixes

- Items 1 and 5 (same face, two panels): make the swap a hard cut, or a dissolve of 2 frames at most. Never a dissolve between two panels of the same face at different positions.
- Items 2, 3 and 6 (face to face across shots): use a hard cut, or dip through a 3 to 4 frame darkening, or dissolve only once the outgoing face has left the frame. A cross-dissolve of two faces will always show double eyes.
- Item 4: fade the call UI out before the dissolve starts, or hard cut I>J.
- Item 7: mirror or redraw the D look-down panel so her right hand holds the phone, or accept it (it is a different moment and hand). Flagged because the brief says right hand.

## Smiles

- **B 1.6-10.5 s (2022 call), bright open-mouth smile with teeth and laughing eyes.** This is the happy 2022 call, before the turn. It reads as genuinely happy, not random. Fine if the story wants 2022 warm. It is the brightest face in the reel.
- **H 22.5-24.1 s (2024, combing, before the call), closed-mouth hopeful smile.** Fine: this is the hopeful smile before the call.
- **J 32.83-36.33 s (2024, listening on the phone), closed-mouth warm smile with soft eyes.** This one reads bright for a tension beat. It sits between worried listening (30.9-32.8 and 36.4-37.0) and the sad drop (37.03). If the line she hears here is the brush-off, this smile looks random; a strained or "brave" smile with raised inner brows would hold the tension better. If she is hearing something warm before the drop, it is fine. Check against the line timing.
- J talking 25.0-30.7 s: the mouth panels have a slight upturn under sad eyes, which reads as a polite strained smile. Fine.
