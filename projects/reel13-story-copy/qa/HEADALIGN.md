# Head and hair alignment (Sourabh's note on FULL-v1, 2026-12-02)

His note: "the head part is not aligned properly: the head and hair are not aligned". His frame = Scene 2 shot 05,
the eating close (the reel at 44.3 to 48.5; drawing `05-bite`, hand at the chin with the burnt piece).

## 1. Audit: every close shot, drawing by drawing

Method: for each shot, every drawing in its `seq.json` was diffed against the shot's first drawing (board size,
threshold 30), the changed pixels mapped over the plate (`qa/sourabh/headalign/audit-all-close-shots-changes.png`),
then every change touching hair or the head outline was cropped and checked at 300% (dark pixels appearing or
disappearing = a hair or outline change). The HD (Real-ESRGAN) copies of shot 05 were diffed too (hair identical).

| Shot | Drawings | Hair and head outline between drawings | Verdict |
|---|---|---|---|
| S1-03 | 16 | identical; only eyes, mouth and the hand change | OK |
| S1-04 | 9 | identical; eyes and mouth only | OK |
| S2-03 | 11 | the boy's head identical; KID2 rises (whole-figure drawings, as planned) | OK |
| **S2-05** | 16 | hair identical in all 16 (one strand tip at the far left differs in `seat`, sub-pixel at phone size). **The fault is in the plate S2-05a itself**: the hair piled up high and loose off the skull (crown about 2.6x the brow-to-chin height, 1.3 to 1.6 in his other shots), the picture-left eyebrow drawn ON TOP of the fringe strands, thin scratchy hair strokes painted on the skin at the picture-right temple. Every drawing inherited it. | **FIXED** |
| S2-06 | 7 | identical; eyes only | OK |
| S3-03 | 17 | identical; the 03a to 03b switch inside her closed eyes changes brows, lids, mouth only (nose, jaw, ears, hair register exactly) | OK |
| S3-04 | 36 | identical; eyes and mouth only | OK |
| S3-05 | 9 | identical; hands only | OK |
| S3-06 | 18 | the boy's head identical; Maa's hand only | OK |
| S4-44 | 17 | identical; the b set changes brows and eyes only, fringe strands kept | OK |
| S6-61 | 56 | identical; eyes and mouth only | OK |

So no head jumps, no face-against-head shifts and no cut or doubled strands at any drawing change in either half.
The one wrong head is the S2-05 drawing.

## 2. Fix (Scene 2 shot 05)

- One new image (Chrome queue, `imgqueue/p1-head-s205a.json`): an in-place edit of S2-05a that changes only the
  hair: smaller, sitting on the skull, centred over the face, the fringe IN FRONT of the brows, clean temples. Output
  `art/s2/head/S2-05a-hair.png` (registered 0,0 with the plate on the window, desk and shirt).
- `s2anim/fix3/head05.py` pastes the new head (hair, forehead, brows, skin around the eyes) over ALL 16 drawings with
  ONE fixed matte (`qa/sourabh/headalign/S2-05-matte.png`), so the head stays locked; every drawing keeps its own
  eyes (soft ellipses), mouth, hand, paratha, tin and lid. The redraw's skin was 4 to 8% lighter: its skin is scaled
  to the plate's tone and the face fades back to the drawing over 24 px under the eyes (no tone step). After the fix the
  hair and forehead are pixel-identical in all 16 drawings. Originals: `s2anim/fix3/orig/`.
- Checked at full size: no box edges round the eyes, no cut strands, eyes and closed lids intact, gold eye picture
  left, face unchanged, tears none (as before).
- Before/after: `qa/sourabh/headalign/S2-05-before-after.jpg` (7 drawings), the frame he saw at full size:
  `qa/sourabh/headalign/S2-05-bite-pair-full.jpg`.
- `board/frames/S2-05a.png` (the approved board frame) is not overwritten.

## 3. Re-rendered

- **Scene 2 only: `s2anim/out/s2-step2-v6.mp4`** (same build, only shot 05's drawings changed). Checked: 26.5 s;
  picture diff against v5 changes only from 15.2 to 19.5 s (shot 05 and its two dissolves); rain stays in the
  window glass (none on the wall the old hair used to cover). Frames: `qa/sourabh/headalign/S2-v6-16.5.png`, `S2-v6-18.0.png`.
- Scene 1: no change, no render. Scene 3: no change in any drawing (nothing for the touch agent to pick up from me).
  Scenes 4 to 6: no change.
- For the touch agent's HALF1-v4: join with Scene 2 = `s2-step2-v6` (third argument of
  `media/half1/join_half1.py`; it renders `transition-s2-step2-v6.mp4` next to it; Scene 2's first frame is
  unchanged), Scene 1 = `s1-step2-v6` as in HALF1-v3.
