# Check: pilot S1-42 (morning title wide)

Checker run 2026-11-13, read-only, `continuity-check` questions 1 to 10. Facts used: `board/STAGE-SHEET.md`,
`board/LEDGER-S1.md` row S1-42, `director/PRODUCTION-S1.md` (rows S1-42, END-M, brass lota rule),
`prod/look/AMMA-colour-sheet.png`, `prod/look/LOOK-A-face.png`.

Result: 4 fails, all in the drawings (Q1, Q3, Q4, Q6). The animation questions Q9 and Q10 pass.

## Failed items

| Id | Q | What I see | Fix |
|---|---|---|---|
| `END-M-mw-raw.png` (the plate on screen for the whole cut; same in `END-M-mid-raw.png`, `END-M-wide-b.png`) | 3 | The lota stands beside the plate on the POST side (picture left of it), level with it. The ledger says morning = moved to the LANE side of the plate (in front of it, toward the camera). No wet ring where it stood at night (wall side). The plate sits a little right of the middle of his mat, with about one plate width of mat still free at the end nearest her mat. Brass lota, steel plate, empty and clean: correct. | Single-region edit on the MW plate only (floor strip with his mat). The mid and wide versions are always covered by the MW plate, so they need no edit. Amma and the hem states are door-only pastes, so they are not redone: rerun `layers.py`. |
| `END-M-mw-raw.png` (and every Amma and hem image, the render from frame 1) | 4 | Inside the open doorway, the picture-LEFT inner side is a wooden plank surface with a small latch mark at mid height. It reads as the door leaf folded in against the mat side. The stage sheet says the leaf is hinged on picture RIGHT and is out of sight when open: a plain opening. | Single-region edit of the doorway interior on the MW plate (plain dark plaster wall on the left). Cost: the Amma base and the two hem states were drawn over this interior and are pasted with it, so those 3 edits are redone on the new plate. Do it together with the Q3 edit. |
| `END-M-wide-b.png`, inherited by `END-M-mid-raw.png`, `END-M-mw-raw.png`, render | 6 | Her mat ends about a tenth of a door width from the door frame (render frame 1: mat end x 1110, frame at x 1135, door 250 px wide). The stage sheet order is door, ONE STEP of bare floor, her mat. There is room: about half a door width of bare floor lies between his mat and the post. | Same single-region edit as Q3 on the MW plate: both mats one step toward the post. |
| `MW-amma-raw.png` vs `MW-hemH-raw.png`, `MW-hemA-raw.png`; render frames 15 to 31 and every later gust | 1 | The bottom border print of the saree changes with the state: blocks and crosses at rest, round flowers in the two moved states. The hanging pallu end also gains a printed border only in the moved states. The sheet shows the flower border. Head, face, hair, blouse, bangles, body print, build: match the sheet. | Single-region edit of the rest state hem (draw it from `MW-hemA-raw.png`, hem hanging still) so all three states carry one print. |

## Passed, with what was looked at

- Q1 (apart from the hem print): Amma matches the colour sheet in the base edit at 4x and 8x. Dry eyes.
- Q2: in the doorway, looking down to picture left (his mat).
- Q5: nothing forbidden. Row items all present: both mats (hers bare), plate, lota, post, whole house, lane, gap,
  bamboo, straw stack, padlocked house with padlock, pole with sagging wire and lamp, neem, far lived-in house cut by
  the left edge, bulb on. The disc in the sky is the sun, not a moon. The title text is the title.
- Q7: Amma has two hands and two feet joined to the body in all 4 states. Pump woman: both hands on the handle in
  both states, nothing floats.
- Q8: Amma's feet on the door sill, pump woman's feet on the ground.
- Q9: hem changes stepped at frames 14, 15, 19, 27, 31 (5x crops): head, arms and feet do not move, no double edge at
  the mask, hem joins the body. Pump woman frames 166, 178, 190, 200: whole-figure swap, no ghost.
- Q10: local contrast at 8x on frames 40, 75, 100, 115, 135, 150: no plate edge, rectangle or mask edge in the sky or
  on the ground. The wide master's own house (smooth plaster, big lota) is never on screen. Frames 182 to 188 (pull
  landed) change by only the creep: no shimmer. No two frames identical.

Not fails (outside the 10 questions, for the creator): Amma a little soft in the first second; redraws crisper than
the far lane; the tree's leaves are hand-shaped, not neem; sunlit leaf shadows on the front wall while the sun is
behind the scene; last frame level 1.7, not full black.

## Counts

| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Fails | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |

Items checked: 9 images used (the dropped `MW-hemB-raw.png` was seen but is not in the film) and the render.

## Files opened at full size

`AMMA-colour-sheet.png`, `LOOK-A-face.png`, `END-M-wide-b.png`, `END-M-mid-raw.png`, `END-M-mw-raw.png`,
`MW-amma-raw.png`, `pump-up-raw.png`, `pump-down-raw.png`. Crops at 3x to 8x: Amma whole, head, feet; lota and plate
in MW, mid; doorway of the clean plate; the 4 hem states side by side; wide master left and middle (pump, far house,
padlocked house, pole). `END-M-wide.png` (first draw, not used) not opened.
Render `render/pilot-s1-42.mp4`: all 216 frames extracted; frames 1, 73, 115, 160, 185 at full size; hem strip and
5x hem crops; pump strip; 6 high-contrast seam views; per-frame change measured for frames 150 to 216.

# Re-check

Re-check run 2026-11-13 after the fix round, read-only. Only the 4 failed items, all 10 questions on the changed
images in use (`END-M-mw2-raw.png`, `MW2-amma-raw.png`, `MW3-hemH-raw.png`, `MW3-hemA-raw.png`) and the new
`render/pilot-s1-42.mp4` (216 frames).

Result: all 4 items now pass. No new fail.

| Item | Q | Now | Verdict |
|---|---|---|---|
| Lota and plate | 3 | Brass lota stands in front of the plate, on the lane side. Plate empty, steel, at the end of his mat nearest her mat. A small dark ring is on his mat behind the plate line. | PASS |
| Doorway | 4 | Plain dark opening, no plank surface, no leaf in sight. | PASS |
| Bare step before her mat | 6 | About one door width of bare floor between the door frame and her mat. His mat now starts at the post. Holds through the pull to the full wide (frame 150). | PASS |
| Hem border print | 1 | Rest state and both moved states carry the same flower border on the hem, front edge and pallu end; it matches the sheet. | PASS |

Other questions on the changed images and render:
- Q1, Q2: Amma on model in the new base (face, hair, blouse, bangles, saree), in the doorway, looking down to picture left. Dry eyes.
- Q5: nothing forbidden, nothing from the row missing.
- Q7, Q8: two hands, two feet, feet on the sill, in all 3 states.
- Q9: frames 14, 15, 19, 27, 31 at 2.2x and frames 14, 19 at 4x: head, arms, hands and feet do not move, no double edge.
- Q10: 8x local contrast on frames 75, 110, 135: no plate or mask edge in sky or ground; the old mats and lota of the
  mid and wide plates do not show round the new plate. No two frames identical (smallest change 0.25).

Remarks, not counted as fails (small, for the creator):
1. The wet ring reads as a thin dark hoop, like a bangle lying on the mat, more than a damp mark. It sits about a plate
   width toward his seat, not straight behind the plate.
2. The two mats now touch and his mat overlaps the end of hers; the stage sheet says a hand's gap.
3. In the swung state (frame 19) there is a soft smear about 10 px wide where the pasted hem meets the front border
   band below her hand, and the scattered flowers on the lower saree change place between states. Seen on a frame
   step only.

Counts after re-check: Q1 0, Q2 0, Q3 0, Q4 0, Q5 0, Q6 0, Q7 0, Q8 0, Q9 0, Q10 0.

Files opened at full size: `END-M-mw2-raw.png`, `MW2-amma-raw.png`; 4x crops of the floor strip and the doorway; the
3 hem states side by side at 3x (`MW2-amma-raw.png`, `MW3-hemH-raw.png`, `MW3-hemA-raw.png`). Render: frames 1 and 150
at full size, floor strip of frame 1 at 2.2x, hem strips, 3 seam views, all 216 frames compared pair by pair.
`MW-fix-raw.png`, `MW-fix2-raw.png`, `MW2-hemA/H-raw.png` (intermediate, not in the film) not opened.
