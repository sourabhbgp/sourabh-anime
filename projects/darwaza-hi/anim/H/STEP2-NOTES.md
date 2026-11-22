# Darwaza Hook, video step 2 v1 (H-step2-v1.mp4)

Same 6.0 s, same cut, joins, timing and camera pushes as the approved step 1 v2 (H-TIMING.md), same audio (decoded
samples identical to H-slideshow-v2.mp4). Built by `build_step2.py` (run with `./py`, a uv env with numpy, pillow,
opencv, scipy, rembg). Prep: `prep.py` (mattes and masks), `prep_glasses.py` (glasses sprites),
`lipsync/make_states.py` (mouth chart). Guides and edits: `work/jobs-b1..b4.json` (Codex, 24 images, weekly quota 4% to 5%).

## H-01: turn and lip sync (0.00 to 3.17)
- Turn = 6 real in-betweens, no crossfade. Turn guide (`turn/guide8.png`, 4x2 from H-01a to H-01b), then full-size
  in-place edits: e02 to e04 from H-01a, e05 to e07 from H-01b. Eyes lead (e02), then head and shoulders together
  (e03, e04), then she rises (e05 to e07). Schedule: f0-8 H-01a, f9-11 e02, f12-13 e03, f14-15 e04, f16 e05, f17
  e06, f18-19 e07, H-01b from f20 (0.667, before "Sourabh?" 0.68). No blink.
- All drawings pass through ONE fixed feathered mask (`work/M1.png`, union of the figure mattes); the room and the
  table outside it are H-01b's in every frame, so nothing outside her moves.
- Lip sync from f20: 4 mouths drawn on H-01b's face (`lipsync/mouths-grid.png`: closed smile, slight, aa, o),
  aligned with `scripts/align_mouths.py`, pasted on the plate before the push, head locked. Chart from
  `scripts/lipflap.py` on `audio/H/stems/voice.wav`: "Sau" = o, the rest aa, the S slightly parted, closed in the
  pauses after "Sourabh?" and after the gasp, open never more than 4 frames. Every H-01b frame carries a pasted mouth.

## H-02: run and slip (2.77 to 3.60), GIF approach
- Guide v1 (`run/guide16.png`) failed the walk rule (the left foot never came forward); guide v2 (`run/guide12.png`,
  4x3) alternates L and R. 10 in-place edits of H-02a (`run/c02..c13`; c13 from guide v1 cell 15, the slip).
- Each drawing's figure plus its reflection and shadow is matted against the empty hall (`run/r/empty.png`, a Codex
  removal of her), so the hall is one still picture under every frame.
- Contacts: right (H-02a) at 2.77, LEFT at 3.02 (f91, step 1), RIGHT at 3.27 (f98, step 2), left heel lands f102,
  slides out f104, H-02b on the slip 3.50 (f105). Twos for the run, ones into the slip.

## H-03: glasses and fall (3.60 to 4.47)
- Plate = H-03a's floor without glasses (`fall/r/empty-a.png`). Her body swaps to H-03b's flat body on the thud
  (f122, 4.07) inside `work/M3body.png` (the settle).
- Glasses = sprites keyed from H-03a (tilted, motion arcs) and H-03b (flat), lenses at low alpha. Path: falling in at
  f108, hit f109 (3.64), bounce 30 px, second touch f114 where the flat drawing takes over, small hop, skid toward the
  H-03b spot, stop at f122. Their reflection is the sprite mirrored about its floor line, so it follows the bounce.
- No camera jolt on the thud (no shake).

## H-04: unchanged, still
- Tried a "fingers relax" edit (`h04/relaxed.png`): the fingers came back reshaped and sharper than the soft plate,
  so a swap would pop and a dissolve would ghost. Left out (the brief allows a touch only if it does not shake).

## Known and accepted
- The rise (e04 to e05, f16) is the largest single-frame change of the turn; it reads as her getting up.
- The chair scrape at 1.45 s plays while H-01b is already risen (as in the approved step 1).
- The two shot joins keep their approved 0.4 s dissolves (the only blended frames in the video).
