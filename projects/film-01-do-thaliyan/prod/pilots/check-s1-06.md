# Check: pilot S1-06 (night side wide)

Checker run 2026-11-13, read-only, `continuity-check` questions 1 to 10. Facts used: `board/STAGE-SHEET.md` (SIDE
camera, along family), `board/LEDGER-S1.md` row S1-06, `director/PRODUCTION-S1.md` (rows S1-06, SIDE-N, brass lota
rule), `prod/look/AMMA-colour-sheet.png`, `prod/look/LOOK-A-face.png`. Render checked: `render/pilot-s1-06.mp4`
(NOTES names it as the result; `alt-post-1.6.mp4` not checked).

Result: 5 fails (Q1, Q3, Q6, Q10 twice). The character animation itself is clean: Q9 passes.

## Failed items

| Id | Q | What I see | Fix |
|---|---|---|---|
| `SIDE-N.png` (inherited by `SIDE-N-nopost.png`, all 9 Amma drawings, the render). **RED, creator's call** | 6 | The two mats lie SIDE BY SIDE across the verandah: her mat against the wall, his mat on the lane side of it. The seam between them runs parallel to the wall (it points at the same vanishing point as the wall foot and the verandah edge). The stage sheet says end to end in ONE ROW ALONG the wall: door, a step, her mat, a hand's gap, his mat, the post. Pilot S1-42's master (`END-M`) draws them end to end along the wall, so the two pilots show two different floor plans. The post also stands part way along the front edge, not at the far corner where his mat should end. | Space fail: fix the text, redraw the SIDE-N master (his mat beyond hers, further from the camera, ending at the post). Every Amma drawing is an edit on this master, so all of them follow. If this layout is kept instead, the stage sheet and END-M change. He decides which. |
| `SIDE-N.png`, `SIDE-N-nopost.png`, render all frames | 3 | The lota stands to picture LEFT of his plate and a little behind it: the lane and seat side. Ledger and stage sheet: night = on the WALL side of his plate (picture right in this camera). Brass, both plates full, steam on both: correct. | Goes away with the master redraw. If the master is kept: single-region edit on the no-post plate (the lota is outside every Amma matte, so no drawing is redone). |
| `KEY-A.png`, `IB-1.png` vs `IB-2.png` to `KEY-S.png`; render frames 0 to 10 | 1 | The pallu changes cloth during the pull. KEY-A: small dense flowers, no border band. IB-1: large sparse flowers, thin edge. From IB-2 on: a wide flower border band, which is what the hold shows. Face, hair, blouse, bangles, thread, build match the sheet in all 9 drawings. | Redraw KEY-A and IB-1 as in-place edits of KEY-B (same cloth, arm and drape changed). 2 images. |
| Render, far end of the house wall, all 108 frames (frame 1 about x 885, frame 60 about x 845, y 200 to 600) | 10 | The wall's far corner is a jagged, scalloped cut against the bamboo, with a dark strip beside it; in frame 1 a thin zigzag outline stands off the wall. The master has a clean straight corner. This is the mid plate's matte edge showing where the far background slides behind it. | Code only: cut the mid plate matte as one straight line down the wall corner (and fill the strip from the far layer). No image. |
| Render, the post, frames 1 to 108 | 10 | The post slides against the roof it holds and the floor it stands on: its top moves about 35 px to the left of the crossing rafter between frame 1 and frame 108. Its top is a flat cut under the roofing, not joined to the beam as in the master. | Code only: lock the post to the plate (factor 1.0). It is fixed to the floor, so it cannot have its own rate. |

## Passed, with what was looked at

- Q2: seated on her mat next to the door frame, facing picture left, her plate in front of her.
- Q4: door open, a plain opening at the right edge, no leaf over the verandah.
- Q5: nothing forbidden. Both mats, both plates, lota, post, open doorway, bulb on, cold street light, shut house,
  straw stack, bamboo, tree. No moon, no lit window, no mist, dry eyes (the pale dots on her cheek are the sheet's
  freckles).
- Q7: two hands joined to the body in all 6 arm drawings. IB-2 (arm swung out, hand open) is an odd pose but a
  possible one. Head in profile on a profile body.
- Q8: she sits on the mat, foot on the mat.
- Q9: head position measured in the 6 arm drawings: hair centroid stays within 3 px (x 1158 to 1161), so the head is
  locked through the pull. Head lift (HEAD-1, HEAD-2, KEY-S) rises in one direction, no bob. Eye turn frames 25 to 28
  and blink frames 65 to 70 at 2.6x: only the eyes change, no double edge. Legs never change.
- Q10 (the rest of the plate): frame-to-frame change on the bare wall and on the mats is flat through every drawing
  change (wall 1.6 to 1.8, mats 8.3 to 8.7, no spike at frames 6, 11, 13, 15, 17, 18, 21), so nothing shimmers under
  the cels. Her plate is the master's, unmoved. Hem patches frames 37 to 51 at 2x: joined; one soft smear about 10 px
  wide at the pallu edge in frame 43, not counted.

Not fails (outside the 10 questions, for the creator): head about a third of her seated height; roof beams differ
from the with-post master; moths tiny; the hem "out" swing is strong for a still night.

## Counts

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 2 |

Items checked: 11 drawings and the render. The three eye edits, the hem sheet, the steam and moth sheets were checked
only as they appear in the render, not as source files. Rejected sheets (pallu 2x2, eye 2x2) not opened.

## Files opened at full size

`SIDE-N.png`, `SIDE-N-nopost.png`, `KEY-B.png`, `KEY-S.png`, `KEY-A.png`. As crops at source size or 2x:
`IB-1.png` to `IB-4.png` (arm and head region), `HEAD-1.png`, `HEAD-2.png` (head region); head position measured in
all 9 Amma drawings.
Render: all 108 frames extracted; frames 1 and 60 at full size; strips of frames 1, 7, 12, 14, 16, 18, 19, 22, 26,
27 (action), 25 to 28 and 65 to 70 (eyes), 37 to 51 (hem), wall corner and post top at 3x in frames 1, 60, 108;
per-frame change measured for every frame.

# Re-check

Re-check run 2026-11-13 after round 2 (new master, all poses redrawn), read-only. All 10 questions on every image
now used and on the new `render/pilot-s1-06.mp4` (108 frames). Frame numbers 0-based.

Result: the 5 old fails all pass. 2 new fails, both small (Q5, Q10).

## The 5 old items

| Item | Q | Now | Verdict |
|---|---|---|---|
| Mat layout (was RED) | 6 | One row along the wall foot, going away from the camera: door, bare step, her mat, a hand's gap, his mat, the post at its far end. Her plate at the far end of her mat, his at the near end of his, close together. Same floor plan as pilot S1-42. | PASS |
| Lota | 3 | Brass, on his mat, between his plate and the wall. Both plates full, steam on both. | PASS |
| Pallu cloth in the pull | 1 | Same border band and flower print in KEY-A, IB-1 to IB-4, KEY-B, HEAD-1, HEAD-2, KEY-S and in render frames 0 to 26. | PASS |
| Wall corner | 10 | Straight, clean edge against the far layer in frames 0, 53, 107. | PASS |
| Post | 10 | Part of the plate: foot on the floor at the end of his mat, top joined to the roof beam, no slide (post zone has no extra motion). | PASS |

## New fails

| Id | Q | What I see | Fix |
|---|---|---|---|
| KEY-B and all 8 drawings made from it; render every frame (clearest frames 25 to 107) | 5 | A white curved streak runs down from under her eye onto the cheek, with a pale dab below it. At 2.7x it reads as a tear track. The colour sheet has round pale freckle dots there, not a streak. The stage sheet forbids tears and wet eyes. Small on screen (about 8 px). | Paint the streak out to skin on the cels (code, same spot on the locked head; the lifted heads need their own spot), or one single-region edit per head drawing. Keep the round dots if wanted. |
| Render, between the post and the bamboo, growing from about frame 30 to 107 | 10 | As the far layer slides, a flat dark band opens beside the post (about 40 px by the end) and the bamboo clump shows a straight vertical left edge and a straight top edge, like a pasted rectangle, with leaves cut off on the line. It is the far layer's inpainted fill. The pilot's notes list the dark band; the straight edges are what gives it away. | Code or one image: extend the far layer with painted bamboo and night behind the post (one wider far-background image), or stop the far layer's slide before its edge comes out. |

## Other questions, passed

- Q1: Amma matches the sheet in all 9 drawings (face, hair, bun, bindi, thread, blouse, bangles, saree). The pallu
  lies over her near shoulder, which is her left as she faces picture left: the sheet's side.
- Q2: seated on the door end of her mat, facing picture left along the row.
- Q4: door open, plain opening at the right edge.
- Q5 (apart from the streak): nothing forbidden, nothing from the row missing. No mist, no moon, no lit window.
- Q7: both hands joined to the body in all 6 arm drawings; near hand on her lap throughout. Her near knee overlaps the
  right rim of her plate: she is nearer the camera than the plate, so it is possible.
- Q8: she sits on the mat, foot on the mat.
- Q9: head position in the 6 arm drawings within 2 px (hair centroid x 1086 to 1088, y 312 to 314). Head lift rises
  one way. Eye turn (25, 26), blink (65, 66), hem patches (36 to 46, 85): only the part changes, no double edge.
- Q10 (the rest): wall, plates, post and near-mat zones change only with the camera at every drawing swap (frames 6,
  11, 13, 15, 17, 18, 21 show no spike there). No two frames identical. Her plate and the lota are the master's.

Counts after re-check: Q1 0, Q2 0, Q3 0, Q4 0, Q5 1, Q6 0, Q7 0, Q8 0, Q9 0, Q10 1.

Files opened at full size: `SIDE-N.png`, `KEY-B.png`, `KEY-A.png`, `KEY-S.png`; body crops of `KEY-A`, `IB-1` to
`IB-4`, `KEY-B` at source size; head crops of `KEY-B`, `HEAD-1`, `HEAD-2`, `KEY-S` at 2.1x; the mats, plates and lota
of the master at 3x; head position and plate difference measured in all 9 drawings. Render: frames 0 and 107 at full
size; wall corner and post at 2x (0, 53, 107); action strips (0, 6, 11, 13, 15, 17, 18, 21, 25, 26); eyes at 2.7x;
hem at 2.1x; per-zone change measured for every frame. The eye and hem source crops were checked only in the render.

# Re-check 2

Re-check run 2026-11-13 after round 3, read-only. The 2 items of '# Re-check', the hem removal, and all 10 questions
on the one new image (`FAR-nopost.png`) and the new `render/pilot-s1-06.mp4` (108 frames). Frame numbers 0-based.

Result: both items pass, the hem loop is gone, no new fail.

| Item | Q | Now | Verdict |
|---|---|---|---|
| White streak under her eye | 5 | Gone in every head drawing as rendered: frames 0, 11, 16, 21, 59, 66 at 4x show clean skin under the eye, with only the dark round freckles. Nothing reads as a tear, in the bowed, lifting or settled head, eyes open or shut. | PASS |
| Far layer beside the post | 10 | Painted bamboo and night now sit behind the post. Frames 0, 53, 107 at 2x: no dark band, no straight vertical or top edge, no cut leaves. The far layer slides sideways under the post and the wall corner and nothing comes out. | PASS |
| Hem loop removed | 9, 10 | The pallu end is one drawing from the end of the pull to the last frame (frames 29, 39, 43, 47, 85, 107 at 1.6x identical in shape). The hem zone changes only during the pull drawings (frames 6, 11, 17) and with the camera after that. | PASS |

Other questions on the new image and render:
- `FAR-nopost.png`: same set as the master with the post taken out; mats, plates, lota, wall, door, bulb unchanged
  (only its far region is used). Q3, Q4, Q5, Q6 pass.
- Q1, Q2, Q7, Q8: Amma unchanged from the last check apart from the cheek: on model, seated on the door end of her
  mat, hands and foot as before.
- Q9: no double edge at any drawing swap; head locked through the pull.
- Q10: wall, plates and post zones change only with the camera at every swap; wall corner still straight; post still
  joined to floor and roof. No two frames identical.

Counts after re-check 2: Q1 0, Q2 0, Q3 0, Q4 0, Q5 0, Q6 0, Q7 0, Q8 0, Q9 0, Q10 0.

Files opened at full size: `FAR-nopost.png`. Render: frame 107 at full size; post and bamboo gap at 2x and the far
layer at 1.4x (0, 53, 107); cheek at 4x (0, 11, 16, 21, 59, 66); pallu end at 1.6x (29 to 107); per-zone change
measured for every frame. The other drawings did not change this round and were not re-opened.
