# G3 notes: night close and lane (S1-08, 09, 10, 11, 12, 13, 23/24)

Builder self-check only (continuity-check questions 1 to 10 while working, every render stepped frame by frame with
`prod/cuts/framecheck.py` and strips at full size). NOT yet through the independent checker.

| Cut | MP4 | Frames | Length |
|---|---|---|---|
| S1-08 | `render/cuts/S1-08.mp4` | 48 | 2.000 s |
| S1-09 | `render/cuts/S1-09.mp4` | 62 | 2.583 s (2.6 s is 62.4 frames) |
| S1-10 | `render/cuts/S1-10.mp4` | 132 | 5.500 s |
| S1-11 | `render/cuts/S1-11.mp4` | 60 | 2.500 s |
| S1-12 | `render/cuts/S1-12.mp4` | 72 | 3.000 s |
| S1-13 | `render/cuts/S1-13.mp4` | 96 | 4.000 s |
| S1-23/24 | `render/cuts/S1-23-24.mp4` | 110 | 4.583 s (4.6 s is 110.4 frames), ONE shot, last frame black |

All 1920x1080, 24 fps, silent. Every plate is the approved master upscaled 2x once (Real-ESRGAN anime, as the pilots).

## Shared code
- `video/s1-prod/g3lib/engine.py` + `comp.tpl.html`: one small engine for all seven cuts, the pilots' approach (one
  fixed plate, drawn states swapped HARD on frame numbers, kit overlays, one camera). Each cut's `build.py` writes one
  row per frame; the composition only looks the row up. Nothing is warped or skewed; only whole separate layers turn
  (a moth, the leaf spray). Kit sprites (steam, moths) are copied from the S1-06 pilot.
- `prod/cuts/g3tools.py` (register an edit on its plate, tone match, strips), `prod/cuts/render.sh` (shared render
  lock, 1 worker, dumps frames), `prod/cuts/framecheck.py`, `prod/cuts/py` (python with numpy, scipy, opencv via uv).
- Image jobs: `prod/cuts/make_jobs1.py`, `2`, `3` (the exact prompts), logs `jobs-g3-*.log`, `codex-images.jsonl` per folder.

## Per cut

### S1-08 BULB (CAM). Images: 0
| Part | Method |
|---|---|
| Plate | BULB-N, push 1.00 to 1.06, drifting a little toward the bulb |
| Moths | 2 kit sprites, wings on twos, circling the bulb. One is drawn to the wall spot lower left of the bulb over 0.55 s, lands at frame 26 (1.08 s): wings down 2 frames, then the folded drawing, head up the wall, small soft shadow |
| Glow, dust | Code, as the pilot (glow breathes over 6.4 s, never a flicker) |
- Not done: "a bamboo leaf crosses the far light" (no wind in the scene; pilot rule).

### S1-09 LAP (KEY). Images: 3 (`LAP-T3`, then `LAP-T1`, `LAP-T2` as in-betweens of the plate and T3)
| Part | Method |
|---|---|
| Plate | LAP-N (lap and hands are in the master), push 1.00 to 1.08 |
| Thumb stroke | Single in-place edits of a tight crop of the master (1x box 540,480 to 1040,761). Each registered whole (scale 1.0000, shift under 0.25 px), toned, pasted through ONE fixed feathered mask (`states.py`). Outside the mask it is the plate |
| Timing | Still to frame 11. T1 at 12, T2 at 16, T3 at 21 (held 9), T2 at 30, T1 at 36, rest from 42. Still to the end |
| Steam | One thin kit steam on her plate at the top |
- Not done: "bangles slide 2 states". Only the thumb moves; the wrists are still, so the bangles are too.
- Open: the three thumb drawings differ a little in thumb width and in the web of skin at its base (drawn swaps, 4 to 9 frames each).

### S1-10 and S1-13 FACE-N (FACE). Images: 5 (`FN-base`, `sheetA` to `sheetD` = 16 states)
See the FACE section below.

### S1-11 POV (CAM + LAYERS). Images: 1 (kit: `prod/cuts/kit/neem-spray.png`, cut-out on transparency)
| Part | Method |
|---|---|
| Plate | POV-N, push 1.00 to 1.08, held on his plate (the first try drifted toward the lane and pushed the plate out of frame) |
| Steam | 2 kit steams on his plate |
| Leaves stir at 1.3 | One neem spray close to the lens at the top left: its own whole layer, soft and dark. It hangs almost still, then the WHOLE layer turns about its twig (about 1.5 degrees, one swing, dying away). No part of the plate moves |
- Open: the spray is a new foreground object over the master's own neem canopy; it is dark on dark, so the stir is quiet.
- No mist, far light steady.

### S1-12 DOG (KEY). Images: 7 (`DOG-K0` on the master; `B2`, `E1`, `S3` as edits of K0; `B1`, `S1`, `S2` as in-betweens with both keys attached)
| Part | Method |
|---|---|
| Plate | DOG-N, push 1.00 to 1.05 |
| Dog | Every drawing registered on the plate (shift about 1 px, scale 1.000). Body, hind legs and tail are ALWAYS the K0 drawing; a state replaces it only inside one fixed feathered FRONT region (head, neck, chest, front legs). Each composed drawing is cut by difference from the plate with its soft contact shadow (`layers.py`) |
| Grade | The cel came back day-bright. The dog layer is graded to the night in code (x0.50, 0.58, 0.74); its cool rim light stays |
| Timing | Awake 0 to 13. Bark: B1 at 14, B2 at 16 (held 6), B1 at 22, K0 at 24. Listens: ear turned (E1) 31 to 44. Settles: S1 at 48, S2 at 52, S3 (head on paws) from 57 |
- Not done: flank breath (would need a part warp or more drawings), straw ends and bamboo sway (no wind).
- Open: the dog is about one fifth of the frame width (the brief to the model said one seventh). Stranger animal: no master exists; K0 is its reference.

### S1-23/24 HAND (KEY), one shot. Images: 10 (`HAND-K2`; `DIP`, `K3`, `K4` as edits of K2; in-betweens `IBA`, `IBB`, `IBC`, `IBD`; `HAND-K2-arm` on transparency; `HAND-K2-clean`)
| Part | Method |
|---|---|
| Camera | Travels right 6% with the wrist (most of it in the first 1.2 s, then a creep), zoom 1.04 to 1.10 |
| Travelling arm, frames 0 to 21 | The K2 arm ALONE (`HAND-K2-arm.png`, drawn on transparency from K2, fitted and toned to K2) slides in from the left edge: 560 px (1x) in 0.8 s, easing to a stop. Warm lit from frame 0. Its shadow is a soft black layer made from its own shape, straight below it, never ahead of the fingers |
| Hand states | Whole-arm drawings on the plate, swapped hard: in-between at 22, DIP at 25 (comes down beside the rim and stops: asking leave, no hover, no tremor), in-between at 41, K3 at 45 (two fingertips on the rim), in-betweens at 58 and 64, K4 at 70 (pinches the roti edge) |
| Shadow | Per drawing: the dark core stays with the arm cut-out, the soft outer shadow is a separate black layer (no mat weave is carried by it) |
| End | Fade to black over frames 98 to 109 (last frame black). Dust in the warm light |
| Stranger | Forearm and hand only, a frayed grey-brown sleeve, darker skin than Amma, no body, no face. Enters from the LEFT edge |

**RED, for the checker and Sourabh: the lower half of this cut is not the HAND-N master pixel for pixel.** Every hand
drawing (all are edits of K2) came back with the mat weave repainted and the steel plate about 45 px (1x, 2.7% of the
width) to the right of the master, a little smaller. Two tries at cutting the arm clean of that (difference matte,
then ink outline and texture) failed, so the method was switched: this cut uses ONE fixed lower plate,
`HAND-K2-clean.png` (the K2 picture with the arm removed, one more in-place edit), below a soft line across the
cement floor; above the line it is the master (post, night, wall, pot top). It is the same on all 110 frames, so
nothing shimmers. HAND-M (S1-32, morning, after the black) is an edit of the master and has the plate 45 px further
left. If that must match, either S1-32 takes its lower half from this cut's plate, or these 10 drawings are redrawn.
- The arm passes IN FRONT of the post (as board S1-23 P1 and S1-24). The plan says "from behind the post"; with this
  floor plan the mat is nearer the lens than the post, so an arm over the mat cannot pass behind it.
- The static drawings keep their own shadow core, so the mat weave inside that core is each drawing's own (it changes
  only on the 7 drawn swaps, under the moving hand).
- The sleeve folds are redrawn per drawing (small differences at the cuff on swaps).
- The travelling shadow (frames 0 to 21) is lighter than the drawn shadow from frame 22.

## FACE: S1-10 and S1-13
Files: `prod/cuts/S1-10/` (shared by both cuts), comps `video/s1-prod/s1-10/` (`face.py`, `build.py`) and `s1-13/`.

| Part | Method |
|---|---|
| Plate | FACE-N master, flat (no parallax). S1-10 push 1.00 to 1.12; S1-13 continues 1.12 to 1.18 from the same window |
| Head, hair, body | ONE drawing for both cuts: `FN-base.png` (in-place edit on the master, colour sheet + LOOK-A + board P1 attached), pale dots on cheek and nose painted out (`prep_base.py`), cut from the plate by difference (`matte.py`). Never swapped |
| States | 4 sheets of 2x2 = 16 cells from one face crop (870,120, 600 px). `cells.py` + `register.py` (the pilot's, copied): each cell fitted WHOLE (scale + shift) on bindi, nose, ear, cheek spots, jaw by the ear |
| Patches | `patches.py`: three fixed feathered masks, UPPER (brows + eyes), EYES (eyes only), LOWER (mouth, chin, folds; the nose is the base). One more whole-patch shift per mask on the landmarks beside it, low-frequency tone match. The bindi is never in a patch (hole in the masks, and each cell's own bindi is painted to skin) |
| Changes | HARD drawn swaps only, every frame one drawing, no fades |
| Breath | Whole character layer: 3 px (2x) up and back over 4.4 s in the rest; frozen from the bark; in S1-13 the figure sinks 2 px on screen with the breath out |

| Cut | Frame | Drawing |
|---|---|---|
| S1-10 | 0 | Rest (base): eyes lowered, mouth closed |
| | 17, 18 to 19, 20 | Blink: half, shut, shut, half |
| | 38, 39, 40 | The bark (1.6 s): eyes snap left through two in-betweens (EYES only), hold 0.5 |
| | 52, 56, 60 | Hope arrives: brows a quarter up, then brows + lips starting to part, then hope. Hold 2.0 |
| | 108 | Eyes dart further left ("listen" eyes and brows, the hope mouth stays). Hold 1.0 |
| S1-13 | 0 | S1-10's last drawing |
| | 6, 10 | Lips close through one in-between; the lids a little lower. Hold to 0.8 s |
| | 19, 21 | Eyes come down: lids half for 2 frames, then down. Hold 1.1 |
| | 48, 52, 57 | Breath out: heavy through two in-betweens, with the 2 px sink. Hold 1.6 to the end |

- First registration failed on four cells (forehead lines used as landmarks move when the brows rise: doubled bindi, a
  smear at the jaw). Fixed by dropping the forehead from the landmarks; residual per-mask shifts are now 0 to 8 px (2x)
  except the sheet B eyes (listen 16, lid_half 12, closed 8).
- Open: the "listen" eyes (sheet B) are drawn a little smaller and rounder than the hope eyes (sheet A); the change is
  on the dart at frame 108, where the eyes move anyway.
- Open: the 2x2 cells were framed a little wider than the crop, so the features are slightly softer than the base.
- Open: she is lit warm overall (bulb behind her at the right), not a cool dark front as the stage sheet words it.
- Open: the pallu is on her near shoulder, as board S1-10 P1 and the S1-06 pilot.
- No hair strand loop (no wind). No blink in S1-13 (the eyes are nearly shut from 0.9 s).
- Expression check at phone size (1/8): rest reads tired; snap reads alert; hope reads worried hope (brows up, lips apart,
  no smile); the end of S1-13 reads heavy, hurt held in. Eyes dry on every drawing.

## Quota
Codex weekly limit: 6.0% when G3 started, 9.0% after the last image (other builders drew in the same window).
26 images in all: 5 keys, 12 states and sheets, 7 in-betweens, 2 for the hand cut's method switch.

## For the checker
- Strips and zooms per cut: `prod/cuts/<cut>/chk-*.jpg`, every frame in `prod/cuts/<cut>/fr/`.
- `framecheck.py`: no identical consecutive frames in any cut; no black frame except the last of S1-23/24 (the fade).
  The only change spikes are in S1-23/24: the slide (frames 1 to 18), the 7 drawn swaps, the fade.
- Q10 is NOT met literally in S1-23/24 (see RED above): the lower plate is this cut's own, fixed for the whole cut.

## Fix round 1 (after `check-G3.md`: S1-09, S1-10, S1-23-24 failed, 4 items)
Rerendered: S1-09, S1-10, S1-13, S1-23-24 (same lengths: 62, 132, 96, 110 frames). S1-08, S1-11, S1-12 untouched.
Self-checked only (strips at 1:1 or larger, `framecheck.py`); NOT re-checked by the independent checker.

| # | Cut | Fail | Fix | Images |
|---|---|---|---|---|
| 1 | S1-09 | Q10 mask edge on the thumb's shadow band | `states.py`: the mask no longer ends on the band. It follows the whole band and its ink line out to where the states and the plate meet again (the saree fold past the hand) and fades to nothing 16 px inside the crop border. Checked at 1.2x on f11, 12, 16, 21: the band runs through, no step | 0 |
| 2 | S1-10, S1-13 | Q9 the listen eyes smaller and rounder than the hope eyes | New dart drawing `listen2` and new half-lid drawing `lidhalf2`: single edits of a tight eye crop of the HOPE state (`crop-eyes-hope.png`), so the eye openings are the hope eyes; only the irises (and the upper lids in lidhalf2) move. Both came back traced (scale 1.0000, shift under 0.6 px; `eyes2.py`). S1-10 f108 is `listen2`. S1-13: `listen2` from f0, `lidhalf2` at f19, `down` at f21; the sheet B `closed` and `lid_half` eyes are no longer used (the lips still close at f6 and f10) | 2 |
| 3 | S1-23-24 | Q6 lower half is not the HAND-N master | Orchestrator's decision: keep this cut's lower half and make it the master. `prod/masters/HAND-N.png` is now this cut's plate at 1x (old one in `prod/masters/old-r4/HAND-N.png`). `prod/masters/HAND-M.png` is redone as a morning edit of the new HAND-N (old one in `old-r4/`): plate empty and clean, no bowl, brass lota empty with one drop on its lip, front left of the plate on the mat, no ring (STAGE-SHEET line 15), no sun disc. Fitted on the new HAND-N (scale 0.9975, shift under 0.4 px) | 2 (one edit, one same-chat correction: mat too orange, a sun disc) |
| 4 | S1-23-24 | Q3 food in the hot look | `HAND-cold.png`: one region edit of the cut's plate (dull dal with a skin, greyed rice, dry paler rotis; `P2-COLD.png` of S1-15 attached for the look). Only the food region is pasted (`cold.py`, one fixed feathered mask) = `plate-cold.png`. The 10 hand drawings are not redrawn; the roti and plate pixels their cut-outs carry (found by ink-outline regions, not by colour) get the same hot to cold tone as the plate's top roti | 1 |

Open after this round:
- HAND-M: the plate's left rim sits about 15 to 18 px (1x) left of the new HAND-N's rim (the morning edit redrew the empty plate a little wider). Post, mat, wall and floor line match. S1-32 is not built yet, so nothing else depends on the old HAND-M.
- New HAND-N: its upper half is the old master unchanged; the lower half is this cut's plate (2x Real-ESRGAN, scaled back to 1x).
  `prod/cuts/S1-23-24/plate.png` is still the OLD master at 2x: the cut's layers were built against it and the hot plate (`plate-cut.png`), then moved onto `plate-cold.png`. Do not rebuild `layers.py` from the new master without that in mind.
- S1-23-24 pinch (f64, f70): the roti edge under the fingers is the hand drawings' own roti, toned cold; its surface is a little smoother than the plate's cold roti beside it.
- S1-13 no longer has a separate "lids a little lower" step at f10; between the lips closing and the eyes coming down the eyes hold on `listen2`.
- The checker's "seen, not counted" items (food layout differs between masters, black doorway in BULB-N, the dog's head swap f13 to f14, arm in front of the post) are unchanged.

Quota: 5 images this round (31 in all for G3); weekly Codex limit 10.0% after the last one.
