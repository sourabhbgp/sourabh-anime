# S1-33 (FACE-LOW: the smile arrives)

Start 2026-11-13 20:21 (built with S1-30, shared set in `prod/cuts/S1-30/`). End 2026-11-13 20:43.
Output `render/cuts/S1-33.mp4` (1920x1080, 24 fps, 132 f). Comp `video/s1-prod/s1-33/`. Gate `cutcheck.txt`: PASS, all 16 rows.

## Images: 0 here (the shared FACE-LOW set of 4 is booked in S1-30)

## Method per moving part (same set, files and scripts as S1-30)
| Part | How |
|---|---|
| Camera | Continues S1-30: background camera 1.06^0.55 to 1.18^0.55, centre 0.511 to 0.533; character scale 1.06^0.45 to 1.18^0.45 (total push 1.06 to 1.18). Join checked: S1-30 f66 vs S1-33 f0 differ by about one frame of push, no slide |
| Face | Hard swaps: seen f0-3, cheeks in-between f4 (6 f), cheeks f10, smile in-between f41 (`smile_ib3`, sheet 3), smile f47; blink with the smile on: half f89-90, shut f91-94, half f95-96, smile from f97 |
| Breath | held at S1-30's -2.6 px, then up 3.5 plate px (2 render px) over f97-120, held |
| Kit | leaf shadows (film time), shoulder dapple, the 3% shade lifts over the cut (light 3% stronger at the end) |

## Eye check (`../S1-30/chk/crops-s33-swaps.jpg`, `../S1-30/chk/strip-S1-33.jpg`)
Questions 1 to 10 as S1-30: all yes. No teeth, no open mouth, no tears, eyes never up to the lane.

## Open issues
- The smile cells (sheet 3) have heavier lids than the cheeks cells (sheet 2): the lids drop at f41 with the mouth
  in-between. Reads as the cheeks pushing up; the sheet 2 in-between (`smile_ib`) is there if a softer step is wanted.
- In the smile the eyes look left and only a little down (card: down and left).
- Sheet 3 added a small dark mole on the picture-left cheek from f41 (outside the focus).
- f4 and f10 (cheeks in-between, cheeks) differ only a little; the cheek lift is quiet.

# Round 1 (fix check-F4), 2026-11-13

Built in `prod/cuts/S1-30/` (see its NOTES Round 1; the 2 images are booked there). Gate `cutcheck.txt`: PASS, all 16 rows.
New face timing: seen f0, cheeks in-between f4, f10 the smile eyes (lids part-way, lower lids up, irises DOWN) over the
edited cheek-lift lower face (`cheeks2`), f41 mouth half way (`smile_ib3`), f47 smile (`smile2`); blink half f89,
shut f91, half f95, smile f97. Brows = the base in every frame. Moles gone. Upper face does not change from f10 to f88.

# Round 2 (fix check-F4-r1 fail 1), 2026-11-13

`seen` replaced by `seen_ib` (the card's "seen" face) in both layers at f0 (`b_spec.py` s33 schedule); f4 cheeks in-between and the rest as Round 1. 0 images. Gate `cutcheck.txt`: PASS. Frame difference against the Round 1 render: only f0 to f5 change in the face; f6 on differs by 1 to 3 levels of render noise only.
