# S1-36 (OTS: over the milkman's shoulder; his head turns back, her head lifts with the smile on)

Start 2026-11-13 22:55. End 2026-11-13 23:16.
Output `render/cuts/S1-36.mp4` (1920x1080, 24 fps, 60 f). Comp `video/s1-prod/s1-36/`. Gate `cutcheck.txt`: PASS, all 16 rows.
FOCUS: his head turning from the back to profile, looking at her; her head lifting from the plate to him, smile held.

## Images: 6 (card 3, orchestrator's brief "about 6"), Codex quota 13.0% after
| # | Image | Use |
|---|---|---|
| 1 | `M-back-raw.png` | Milkman BACK key, in-place edit of a 9:16 crop of OTS (master 300,260 to 680,935), sheet + back heads + LOOK-A attached |
| 2 | `A-s1-raw.png` | Amma state 1, in-place edit of a 9:16 crop of the doorway (master 1230,180 to 1560,766), drawn from S1-29's approved last frame (`chk/s129-last.png`, arm-B figure), colour sheet, S1-38 FF-base face for the smile |
| 3 | `A-s2-raw.png` | Amma state 2 = in-place edit of #2, head and neck only (head up, eyes level to picture left, same smile) |
| 4 | `M-guide-raw.png` | GIF approach guide: 4x4 sprite sheet of the head turn (back to profile facing picture right), motion guide only |
| 5 | `M-prof-raw.png` | Profile key = in-place edit of #1 (head and neck only), guide cell 12 attached |
| 6 | `M-ib-raw.png` | 3 in-betweens: in-place edit of a pre-filled 2x2 sheet (`src/prefill.png`: our back crop x3 + our profile), guide cells 4, 6, 8 |

## Method per moving part
| Part | How |
|---|---|
| Camera | Card crop (300,45) w 1286 h 723 master; push 1.00 to 1.06 linear toward the doorway (doorway point held) |
| Milkman | ONE figure drawing (back) for the body; every head state pasted through ONE fixed feathered mask (head, neck, collar: `a1_layers.py` MH) on the back drawing, so body, shoulders and gamchha are pixel identical. Schedule back f0, ib1 f24, ib2 f27, ib3 f30, profile f33 (card). Soft focus = premultiplied blur sigma 3 plate px, same on every state. Layer `par 1.5` (drifts left, card) |
| Amma | s1 = whole figure; s2 = s1 with only the head region (ONE fixed mask) from #3. Hard swap f32. Breath from 1.5 s. Whole layer scaled 1.04 about her feet so she fills the opening as in S1-29 (0.875 to 0.91 of the opening) |

## Fixes during the build
- rembg kept the drawn post behind his head (a sharp slab next to his head at f0 to f29): cut per row in the post band, from the post's left edge to the first ink line of his head (`nopost`). The difference matte could not do it: the drawn post sits exactly on the plate's post.
- Pinholes filled (under 150 px, `pinfill`). His layer's bottom rows carried to the plate edge (crop ends at plate y 1870, far below the frame) so the matte has no straight cut.
- Amma's contact shadow layer dropped: `L.shadow` turned marks the edit drew on the floor into dark smudges right of her feet. S1-29 shows no visible shadow either.

## Against the card
- Bicycle grip and bell are drawn but sit below the frame (master y 781 to 825, frame ends at 768): not on screen.
- His gamchha shoulder edge is at master x 330 (card: right of 400). By f59 the shoulder edge leaves the frame; the gamchha itself stays readable at the left edge.
- Amma 400 master px tall before the 1.04 layer scale (416 after); card 423. Matched to S1-29's ratio in the opening instead.
- No leaf-shadow kit: the OTS master already has painted leaf shadows, and the library has no leaf kit; a second layer would double them.

## Eye check (`chk/crops-milk.jpg` f23 to f59, `chk/crops-amma.jpg` f31, f32, f59, `chk/strip.jpg`, `chk/f00.png`, `chk/f59.png`)
1 same people (sheet milkman, gamchha picture left from behind; Amma = S1-29 figure, S1-38 smile): yes. 2 placed and facing per card: yes.
3 plate empty, lota in front, her mat bare: yes. 4 door open, leaf out of sight: yes. 5 no walker, no hand on frame, no tears, no flutter: yes.
6 set = OTS: yes. 7 bodies possible: yes. 8 her feet on the verandah: yes. 9 no double head (gate print 0.0 to 0.3 px): yes.
10 plate identical outside mattes (gate): yes.

## Open issues
- His hair's picture-left edge is slightly trimmed at f27 where the post cut met it (soft, under the blur).
- The turn is the card's speed (3 in-betweens on threes); it may feel quick for a tired man. To slow it, change one line of the sched in `b_spec.py`.

## Round 1 (2026-11-13, code only, no images; fixes the 2 matte fails of `check-S1-36.md`)
Old render kept as `render/cuts/S1-36-r0.mp4`. Only `a1_layers.py` (`nopost`) changed; Amma, plate and `boxes.json` are byte-identical, so only the milkman layers differ.
- Collar rectangle: the per-row `nopost` cut ran to plate y 1205 and, on collar rows with no ink line before the right end, cut from the band's left to x 960. Now the cut is zero at or below y 1176 and right of x 880 (`CUT_Y1, CUT_X1`): the collar is whole; the post's far-left sliver below the neck still goes.
- Hair slits: the cut crossed the hair where tufts are lighter than the ink threshold. Now each state's own dark ink (lum under 90 and unlike the plate by over 60, opened so the post's thin outline does not count, grown 6 px, filled) is exempt from the cut (`keep`), so the hair stays whole in front of the post. Small pockets the cut left in the matte (under 400 px) are filled.
- Check: cutcheck PASS all 16 rows (matte holes 0 on every milkman state). Frame difference old vs new at f0, f27, f29, f59: strong change only in the hair's picture-left edge (x 20 to 260, y 470 to 780) and the collar (x 60 to 265, y 780 to 860); the rest is codec noise. 1:1 crops of the collar and hair edge on those frames looked at: hair whole, collar whole.
- Still open: the post's drawn left edge sits a few px left of the plate's post at the shoulder rows (faint, under the blur).
