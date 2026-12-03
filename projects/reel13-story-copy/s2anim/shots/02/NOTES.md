# Shot 02 (2.20-4.93), plate S2-02a (Agent B, 2026-12-02)

13 drawings, 27 seq entries. Every dNN.png = plate S2-02a with feathered patches; outside the mattes each drawing
equals the plate (checked by `tools-b/build02.py seq`, max diff 1). Tools: `s2anim/tools-b/` (`build02.py`, `lib.py`,
`crops.py`, Scene 1's `comp.py` for register + colour match + threshold matte). Codex jobs: `jobs1.json`, `jobs2.json`.

## What moves
- **BULLY mouth (head locked):** the base is the plate with his mouth CLOSED (`p/closed.png`, a smug smirk, cut over
  the whole lower-face zone 556-654 x 762-828), so the plate's big open mouth never shows. Every mouth shape
  (`m-slight`, `m-aa`, `m-ee`, `m-o`) is a Codex in-place edit of the face crop OF THAT CLOSED BASE, cut against it
  with a threshold matte (the old closed line and the new shape together; no rectangle). Checked at 300%: one mouth
  line only, no ghost, no tongue. "aa" = half open, dark inside, thin upper teeth, lower lip dropped, picture-right
  corner up (smug); "ee" = narrow teeth strip; "o" = small dark oval (used twice: "mu", "koy").
- **One smug blink** in the gap: half 2.70, closed 2.767, half 2.867, open 2.933 (eyes-only patch; the eye zone stops
  above the mouth corner so the plate's open mouth cannot leak in).
- **The boy:** face, hair and eyes are the plate in every drawing (eyes down). Only his right hand (picture-left) and
  the burnt piece change: `tear1` 3.233 (thumb bends a corner, a crack opens), `tear2` 3.433 (a small bit torn off,
  pinched beside the smaller piece), held to the cut. Five fingers, child hand, bare forearm (checked full size).
- Lid flat left of his tin, food black: the plate's (untouched).

## Lip chart (voice stem `media/s2/stems/S2-voice.wav`, shapes 1-2 frames ahead, every shape 2+ frames)
| from | shape | sound |
|---|---|---|
| 2.200 | aa | "A-" (voice 2.27) |
| 2.367 | closed | "b" |
| 2.433 | ee | "-bey" |
| 2.567 | slight | tail |
| 2.633 | closed | pause (blink 2.70-2.933) |
| 3.033 | ee | "te" |
| 3.133 | slight | "ri" |
| 3.233 | closed | "m" |
| 3.333 | o | "u" |
| 3.433 | closed | "mm" |
| 3.533 | aa | "my" |
| 3.633 | ee | "ne" |
| 3.767 | closed | pause |
| 3.900 | slight | "ph" |
| 3.967 | ee | "-ir" |
| 4.100 | slight | "k" |
| 4.167 | o | "koy" |
| 4.300 | aa | "-la" |
| 4.467 | closed | "bh" |
| 4.533 | ee | "-ej" |
| 4.667 | slight | "d" |
| 4.733 | ee | "-i" |
| 4.800 | aa | "-ya" to the cut (the line ends 5.15, in shot 03) |

## Dropped: the lean on "koyla"
Ten Codex tries could not draw a SMALL lean: `raw/leana`, `leanb` (asked "about an eye width"), `H`, `H2`, `Q1`, `Q2`
(asked for a half, a third and a sixth of leana), `g1`, `g2`, `gK`, `gKb` (redrawn from my own 12/24/34 px
cut-and-shift guides) all moved his head about 75 px and redrew his forearms bigger and in another fold. Played in
0.3 s that is a jump plus a body-size pop (rule 6/7), so per rule 6 the lean is dropped: his head stays locked and
the mouth carries "koyla". If the lead wants a lean, the camera push toward the two boys already moves in.

## Weak
- No lean (above).
- "slight" is a thin line at phone size; it reads as "mouth moving" only next to "aa"/"ee".
- tear1 draws the piece a little lower and to the right of where the plate and tear2 have it, so the piece steps about 10 px down then back over 0.2 s (small at phone size).
