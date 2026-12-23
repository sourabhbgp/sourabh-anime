**Verdict:** stage 1 is complete. All 7 slots are filled, plus two extra states (`S1-02b` key pressed, `S1-05b` eyes on the screen). They wait for Sourabh in Studio. This is my own check, not an independent one.
**Images used:** 14 calls (plate 1, monitor 1, base 1, from behind 1, five poses 5, key press 2, face redos and eyes 3). Weekly Codex limit at 20 %.
**Worst weakness:** in `S1-06` the joined hands are cut by the bottom edge, so not every finger can be counted, and hair tips cover up to 58 px of the screen's right edge once the room is pushed to 1.10.
**KEYS done**

## Decide or know first
- **The hand on the space bar is his LEFT hand, not the right as the brief says.** The keyboard lies to his left. From behind, his right arm would have to cross in front of his chest and we would not see it. Thumb on the right side of the hand: correct for a left hand, palm down.
- `S1-02b` and `S1-05b` have no slot in `konte.json` (I did not edit it), so Studio may show them under "Unplaced".

## Per frame
| Frame | Arms | Hands | Legs | Eyes | Reads as | Result |
|---|---|---|---|---|---|---|
| S1-01 monitor | none | none | none | none | our monitor, sharp, blank | pass |
| S1-02 from behind | 2 | left: 4 fingers and thumb over the keys. Right: hidden in front of him | hidden by the chair; the picture ends above the seat | not seen | working | pass |
| S1-02b pressed | 2 | same, thumb on the space bar | same | not seen | key pressed | pass |
| S1-03 | 2 | 2, on his thighs | 2 | gold left, brown right | surprised, glad | pass |
| S1-04 | 2 | right palm up, 4 fingers and thumb; left on his thigh | 2 | correct | amused | pass |
| S1-05 | 2 | right fist, thumb to the screen; left on his thigh | 2 | correct | quietly proud | pass |
| S1-05b | 2 | same | 2 | correct, both looking at the screen | fond, showing it | pass |
| S1-06 | 2 | 2, joined, cut by the bottom edge | 2 | correct | warm, sincere | pass, weak hands |
| S1-07 | 2 | right on his thigh, left on the armrest | 2 | correct | easy goodbye, wide closed grin | pass |

- "Left" and "right" for eyes mean the side of the picture. Legs: both thighs or knees are seen; the frame ends there, so no feet.
- **Head size:** face 350 to 353 px ear to ear in all frames facing us, 414 px (38 %) in S1-06. Lips closed in all.
- **Room:** outside him, S1-02 to S1-07 are pixel for pixel the plate.
- **Hair cut-out:** S1-02, S1-05, S1-06 and S1-07 also checked on light grey, no halo.
- **Web address:** clear in S1-06 (hair top y 338) and S1-07 (y 388), tested with the line at y 236 to 303.

## Files, all in `board/work/`
- `plate-room.png`: the room without the chair, 1080 x 1920. Its desk front, the papers at the right and everything under the desk are redrawn; the rest is the approved room.
- `<id>-him.png`: him and his chair, alpha, 1080 x 1920, placed for the plate at push 1.00. S1-06 is already drawn at its closest size: do not enlarge it with the room.
- `plate-notes.json`: lamp, rain glass (3 panes) and both screens in plate pixels. Some rain is drawn on the glass; add moving streams only inside the panes, behind him.
- `src/`: raw drawings and scripts (`plate.py`, `key.py`, `faces.py`, `build.py`), so any layer can be rebuilt.

## Lining up S1-01 with the plate
`S1-01 x = plate x * 2.16`, `S1-01 y = (plate y - 334) * 2.16`

| Big screen | Left | Top | Right | Bottom |
|---|---|---|---|---|
| Plate | 32.1 | 655.3 | 485.5 | 902.1 |
| S1-01 | 69.4 | 694.1 | 1048.6 | 1227.1 |

- S1-01 shows the plate area x 0 to 500, y 334 to 1223. Dissolve to the plate as the move passes that size. The monitor matches; the lamp is off by a few px, so dissolve while moving.
- The film is upright inside a wide screen, so the very first frame is closer than S1-01: about 3.6 times enlarged. The black frame edges will be a little soft for the first few frames of the pull back.

## Camera
- **S1-05:** at push 1.00 his hair covers nothing. When the room pushes, slide him right by `(push - 1) * 486` px (24 px at 1.05) and it stays that way. If he does not slide, hair covers up to 19 px at 1.05.

## Stage 2: moves that need in-betweens
Counts are my estimate. Method names as in the `reel-art` skill.

| Move | From, to | Drawings | Method |
|---|---|---|---|
| Space bar, 3.40 and 22.47 | S1-02, S1-02b | 1 | in-between of the thumb only, rest locked |
| **Turn to us, 3.95 to 4.65** | S1-02b, S1-03 | 7 to 8 | whole drawings in ONE sheet, head leading; the approved half-turned view is the middle key. If it fails once: GIF approach |
| Palm, about 7.0 | S1-03, S1-04 | 4 | in-betweens of the right arm; face pasted on the locked head |
| Palm down and tap, 9.5 to 10.62 | S1-04, thigh | 4 | palm drawings backwards. **No key exists for the tap at 10.62:** he faces us, so either his hand leaves the frame toward the keys or one new key is drawn |
| Thumb, 12.29 to 12.9 | S1-03 body, S1-05 | 4 to 5 | in-betweens of the right arm |
| Eyes to the page and back | S1-05, S1-05b | 1 | eyes only, change inside a blink |
| Lean in, 16.17 to 16.9 | S1-05, S1-06 | 5 to 6 | whole drawings in one sheet; the head grows evenly from 350 to 414 px |
| Lean back and start to turn, 19.24 to 21.0 | S1-06, S1-07 | 5 to 6 | whole drawings in one sheet |
| Turn back, 21.67 to 22.4 | S1-07, S1-02 | 5 to 6 | turn drawings backwards where they fit, plus 2 new |

- The turn is the riskiest: do it first, before the mouths.
- Faces inside a held pose: head locked, only eyes, brows and mouth change, plus blinks.

Nothing committed. The two approved references are untouched.
