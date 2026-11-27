# Step 1: v3 changes (2026-11-28)

From `../STEP1-FIX2-BRIEF.md` (the two v2 QA reports in `../reviews/`), narrow. Output: `out/step1-v3.mp4`,
`out/step1-v3-silent.mp4`, `out/step1-v3-sheet.jpg`. Blind checks: `CHECKS.md` (top section).

## Art (old versions in `../board/studio/versions/`)

| Frame | Change | How |
|---|---|---|
| S1-02 | counter top pale stone to the warm red-brown wood of the wides; brush, bottle, tin, towel unchanged | Codex edit (frame + S1-03Wr1 as the wood ref, `../board/jobs-step1-fix4.json`), then pasted back onto the original **only where the counter changed** (`art/region_paste.py`), so nothing else in the frame moved |
| S1-03r1 | counter strip to the same wood | same |
| S1-03Wr1, S1-04Wr1 (one file), S1-03Wr2 | black hair flecks removed from the bristle dome, now clean white with the strand lines kept | local pixel fill, no AI (`art/clean_bristles.py`: dark pixels inside the dome filled from the white round them; the outline and the handle untouched) |
| S1-06r2 | the carrying arm is a bare tan forearm out to the right edge (short sleeve, no cuff, no check fabric) | Codex edit (S1-07r1 as the barber ref), pasted back on the hand and arm only |

Each Codex edit took one round. Weekly Codex limit after: 23 %.

## Build (`build.py`)

- 08r1 to 08r2 (24.1) and 08r2 to 08r3 (26.3) are now hard cuts (were a 10-frame and a 4-frame dissolve). Checked
  frame by frame: single-frame changes, no double face.
- Nothing else changed: same timing (28.7 s), cameras, other transitions.

## Sound (`mix.py`)

- The set-down cut now starts at 0.47 s in the source (was 0.095), so the click at 0.105 s is gone; the anchor moved
  from -0.385 to -0.01 s so the knock still lands on 07r1's first frame. Measured above 6 kHz: v2 had +32 dB over the
  bed at 19.51; v3 has nothing there; the knock peaks at 19.91 in both.
- Loudness: -22.9 LUFS integrated, -1.5 dB peak (unchanged by choice, as in v2).

## Checked by me

Every cut of v3 (frame before / mid-dissolve / after, all 19), the edited regions of each frame at full size, and the
composite seams. All clean.

## Not done (outside the brief)

- 03Wr1/04Wr1: the blind read calls the mouth "a faint, closed-mouth smile" (face untouched; see `CHECKS.md`).
- A transient in the room bed at 19.71 s (+23 dB above 6 kHz, also in v2), during 06r2; not flagged by the QA.
- The other v2 minors (04Wr2 bed clink at 13.40, 05r1 scissors, dissolve ghosts between set-ups, opening grip in the
  button zone, loudness) stay as in v2.

# Step 1: v2 changes (2026-11-28)

From `../STEP1-FIX-BRIEF.md` (both QA reports in `../reviews/`). Output: `out/step1-v2.mp4`, `out/step1-v2-silent.mp4`,
`out/step1-v2-sheet.jpg` (middle frame of every shot). Blind checks of the fixed frames: `CHECKS.md`.

## Art (Codex edits with the frame as image 1, `--force` past the Studio gate as the brief says; jobs in `../board/jobs-step1-fix*.json`)

| Frame | Change | Rounds |
|---|---|---|
| S1-01e | irises only: both slid to the lower-left corners (toward the brush, picture-left) | 1 |
| S1-03r1 | brush moved up out of the caption zone: it now stands on a counter strip at about 89 % of the height, bristles at about 69 to 79 % (was 74 to 85 %) | 2 |
| S1-03Wr2 | redrawn on the S1-03Wr1 plate: same camera, set, barber, brush centre-front; only the head tilts up, eyes on the barber's face, mouth small and closed | 2 + a local recolour of the picture-right iris back to his brown (round 2 had made both eyes gold) |
| S1-04Wr2 | mouth only: flat and sealed, cheeks a little full, no smile; wide eyes kept | 1 |
| S1-06r2 | the hand carrying the brush is now the barber's tan with a pale blue check cuff, and passes higher across the cape. (The QA filed the pale hand under 06r1; 06r1 has no hand, the hand is in 06r2, so the fix went there.) | 2 (round 2 moved it only a little; the build framing does the rest, see below) |
| S1-07r1 | the brush is set down directly in front of the boy (the S1-02 / S1-03Wr1 spot), the barber's right hand round its base | 2 |

Codex weekly limit after all edits: 23 %. Old versions are in `../board/studio/versions/`.

## Build (`build.py`)

- **Cuts:** hard cuts at every same-face change: the opening poses (0.8, 1.6, 2.3, 3.1), 03Wr1 to 03Wr2 (now one plate, so
  a dissolve would double the head), 04Wr1 to 04Wr2, 06r1 to 06r2 and 08r3 to 08d. 08r1 to 08r2 is a 10-frame
  dissolve. The snaps into 05r1 and 06r1 stay. Dissolves between different set-ups (8 frames) are unchanged.
- **Pacing:** 03r1 1.5 s, 03Wr1 1.2 s, 06r1 1.8 s, 08r1 2.6 s, 08r2 2.2 s. Total 28.3 s to 28.7 s.
- **Sharpness:** every board frame is upscaled to 1188 px wide (1188x2112, Lanczos) before framing.
- **Safe zone:** the brush shots' camera groups sit on the bottom edge (focus y 1.0): hope (03r1) zoom 1.04 to 1.08,
  stun (06r1, 06r2) 1.04 to 1.10, wideA/wideB/back 1.00 to 1.04. In the wides the brush stands at the frame's very
  bottom, which no crop can lift, so those frames get 7.8 % more counter below (`pad_counter`: their own bottom rows
  mirrored; the brush base, scissors and shadows in that band are filled along the row from the wood, so nothing
  is duplicated). Measured at each shot's middle frame: every brush head is now above y 1500 of 1920 (03r1, 03Wr1/
  03Wr2, 04Wr1, 06r2, 07r1). The red handles and bases still reach into the caption zone. A faint smear in the
  counter grain where the base's shadow was filled sits at about y 1820, under the caption.
- **Scissors:** opening focus x 0.47 (and the end group too, so 08d still loops onto frame 0). The grip still touches
  the right edge of the button zone a little.
- **SFX anchored to shots** (offsets from a shot's start), so pacing changes move them with the picture. The pickup click
  lands on the cut into 04Wr2 (12.3 s); the set-down knock lands on 07r1's first frame (19.9 s); the off-screen snip
  moved from 08r3's 0.6 s to 1.1 s (v1 26.5 s to 27.0 s, now 27.4 s).

## Sound (`mix.py`)

- Room bed and fan 8 dB down, snips and strokes 3 dB up.
- Re-gain: toward -16 LUFS, capped so a fast limiter takes at most 6 dB off the snip tips. Result **-22.8 LUFS integrated,
  true peak -1.5 dBTP** (v1: -16.2). Gaining to -20 would have meant about 9 dB of limiting on every snip, so I
  stopped at -22.8. The song goes on top in Edits.

## Not done

- Item 12, the scissors on the counter in 05r1: the continuity QA did not say it is the same stretch of counter (it
  passed 05r1), so they were not added.
- The dissolves between different set-ups (02 to 03r1, 03r1 to 03Wr1, 06r2 to 07r1, 07r1 to 08r1, 08r2 to 08r3) still
  show two sizes of the boy for 4 to 10 frames, as in v1. Not in the brief.
- Nobody has listened to the mix by ear.
