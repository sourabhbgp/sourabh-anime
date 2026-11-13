# S1-30 (FACE-LOW: she sees it). Shared set with S1-33

Start 2026-11-13 20:21. End 2026-11-13 20:43 (22 min, both cuts; the shared set was built here).
Output `render/cuts/S1-30.mp4` (1920x1080, 24 fps, 67 f). Comp `video/s1-prod/s1-30/` (s1comp). Gate `cutcheck.txt`: PASS, all 16 rows.

## Images: 4 used of 4 (S1-30 + S1-33 together), Codex quota 12.0% after
| # | Image | Use |
|---|---|---|
| 1 | `LOW-base.png` | The ONE FACE-LOW head and shoulders, drawn into `BG-LOW-1672.png` (FF-base, colour sheet, LOOK-A attached). Head 37 to 100% incl. bun and shoulders, face 45 to 93%, chin at 73% |
| 2 | `sheet1.png` | blink half, blink shut, eyes dropped, seen in-between |
| 3 | `sheet2.png` | seen, cheeks in-between, cheeks lifted, smile in-between (not used) |
| 4 | `sheet3.png` | smile (FF-base smile attached), smile blink half, smile blink shut, smile in-between (`smile_ib3`, used) |

## Build (run from the project root, `PYTHONPATH=prod/cuts/S1-30`)
`a0_plate.py` plate, `a1_base.py` base + matte, `cut_cells.py` + `register2.py` (cells), `build_patches.py` (in the
folder), `b_spec.py` (kit + both specs), then `s1comp.py` and `cutcheck.py` per cut. Layer files in `assets/`.

## Method per moving part
| Part | How |
|---|---|
| Background | `BG-LOW.png` = CU-M crop (420, 20, 836, 470), 2x, blur 4.5 (= the pilot's BG-FF recipe). Towel and shelf painted out of the soft room (inpaint + blur, no image): the card hides them, and the towel showed through her loose strands |
| Camera | The camera IS the background's camera (55% of the push: z 1.00 to 1.06^0.55, centre 0.50 to 0.511). The character layers take the rest as a whole-layer scale (1 to 1.06^0.45) about one fixed point. Same picture as a parallax layer, but the gate can measure the plate (with `par` on the plate its "plate outside mattes" row failed by 37000 px: the gate projects the plate with the camera only) |
| Head, hair, body | `CHAR-base.png`, one drawing, never swapped. rembg matte, pinholes under 150 px filled, decontamination OFF (it made grey smoke between the loose strands; the drawn room equals the plate room) |
| Face | FACE method: cells fitted by `register2.py` (SIFT on forehead, bindi, nose, ear, jaw; uniform scale + shift, RANSAC; residual 1.6 to 1.9 px at 2x; the pilot's brute-force fit hit its scale limit on sheets 2 and 3), tone matched low-frequency, pasted through 3 fixed masks (UPPER, LOWER, EYES). Every change a hard swap |
| Timing | rest f0-18, blink f19 half, f20-21 shut, f22 half, eyes dropped f23 (no in-between), seen in-between f39 (5 f), seen f44 to f66 |
| Breath | char + patches up 2.6 plate px (1.5 render px) over f0-44, then held |
| Kit | leaf shadows on wall and jamb (multiply, drift 4 px per film second + sway, film time); leaf dapple on her sunlit shoulder (multiply, clipped to her, breathing opacity); 3% shade layer held (S1-33 lifts it) |

## Eye check (crops `chk/crops-swaps.jpg`, strip `chk/strip-S1-30.jpg`)
Continuity questions: 1 same woman as FF-base, pallu picture right, maroon blouse picture left: yes. 2 right third,
looking picture left: yes. 3 no props: yes. 4 door leaf out of sight: yes. 5 no bulb, tears, hand, smile, flutter: yes.
6 framing as CU-M crop: yes. 7 body possible, no hands: yes. 8 n/a. 9 no double head or ghost at any swap (gate print
row 0.0 px at every swap): yes. 10 plate identical under the layers (gate 0 px): yes.

## Open issues
- The head reads level to a hair chin-up (low camera), not clearly "tipped down" like S1-29 f80; the eyes carry it.
- Eyes "dropped" go down and left; in "seen" the irises sit lower and more central (down, a little left).
- Inner brows are raised more in the rest face than board P1 (already a worried look before she sees).
- The small soft pocket of drawn room between her neck and the strands at picture left rides with her (dark on
  dark, not visible at full screen).

# Round 1 (fix check-F4), 2026-11-13

Fixes every row of `prod/cuts/check-F4.md`. Images: 2 of 2 (`jobs-r1.json`, Codex quota 12.0% after). Old renders kept
in `/tmp/s1lib/f4/S1-30-r0.mp4`, `S1-33-r0.mp4`. Gate `cutcheck.txt`: PASS, all 16 rows (both cuts).

| Row | Fix |
|---|---|
| 1 join | Not re-staged here. S1-29 (NOTES Round 6b, eyes) keeps the eyes LEVEL during its head tip f74 to f83, so the only look down is S1-30 f23 |
| 2 brows | Every eye state now goes through the EYES mask (under the brows): `build_patches.py` STATES are {zone: cell}, UPPER is no longer used, `b_spec.py` drops the `up` layer. The base's crisp brows are on screen in every frame of both cuts (dropped included, for one brow throughout) |
| 3, 4 cheeks / f41 pop | Image 1 `r1/cheeks2.png`: ONE in-place edit of the cheeks cell (lids part-way to the smile, lower lids up, cheek lift). Its LOWER (cheek lift, mouth closed) is the f10 to f40 lower face. Its EYES were NOT used: the edit raised the irises to almost level, and the smile eyes after it are more open, so the lids would reopen at f47. Instead the irises-fixed smile eyes (image 2) arrive at f10 and stay; f41 and f47 change only the mouth. Face step at f41: 8.7 before, 3.5 now (mean abs, face box); f10 5.8 (the planned lid change) |
| 5 eyes down | Image 2 `r1/smile-pair.png`: irises-only edit of the smile cell and its blink half (source `r1/smile-pair-src.png`, `cells/seen.png` attached for iris size): irises down on the lower lid, smaller. Cells `smile2`, `sblinkhalf2`. Eyes stay DOWN on the plate f10 to f131; the shut blink cell has no iris |
| 6 moles | `r1_moles.py`: inpainted out of the registered smile and smile_ib3 cells (originals in `/tmp/s1lib/f4/reg-r0/`); the picture-left cheek is clean f0 to f131 |
| W1 | Not changed (creator's call) |

Also `register2.py`: scale limited to 0.8 to 1.25 (a cluster of repeated keypoints gave a scale-0 fit on cheeks2).
Build: `register2.py` (cheeks2, smile2, sblinkhalf2 into `reg/`), `r1_moles.py`, `build_patches.py`, `b_spec.py`, then
`s1comp.py /tmp/s1lib/f4/spec-S1-3x.json video/s1-prod/s1-3x render/cuts/S1-3x.mp4 prod/cuts/S1-30/assets/` and `cutcheck.py`.
Unused now: `p-*-UPPER.png`, `p-cheeks-*`, `p-smile-*`, `p-sblinkhalf-*` in `assets/` (old states, safe to delete).

Viewer check (face at 1:1 on every swap, render frames): brows identical in every frame; S1-30 f18, 23, 39, 44, 66 as
before apart from the brows; S1-33 f40 to f41 to f47 upper face identical, only the mouth moves; eyes down at f10, 47,
89 (half lid), 131; no moles; no seam at the EYES/LOWER edge; no tears.

# Round 2 (fix check-F4-r1 fail 1), 2026-11-13

The wide-eyed `seen` cell is gone. The `seen in-between` drawing (`seen_ib`, the card's face) is now the held seen face from f39 to f66 (`b_spec.py` schedules: the `[44, 'seen']` entries removed). 0 images. Gate `cutcheck.txt`: PASS. Frame difference against the Round 1 render: only f44 to f66 change in the face (more than 40 levels in about 26.5k px); the rest differs by 1 to 3 levels of render noise only. Unused now: `p-seen-*` in `assets/`.
