# TESTS: shared library and cutcheck (toolsmith, 2026-11-13; round 2 in section 6)

All runs from `projects/film-01-do-thaliyan/` with `prod/lib/py`. Test outputs are under `/tmp/s1lib/` (reports in
`/tmp/s1lib/final/` and `/tmp/s1lib/checks/`); nothing was written into a wave 1 or pilot folder. Frames are 0-based.

## 1. cutcheck on the 22 approved wave 1 MP4s (picture only): 22 of 22 PASS

`prod/lib/py prod/lib/cutcheck.py render/cuts/<CUT>.mp4`. All 1920x1080, 24 fps, header count = decoded count.
Limits: flash 6.0 luma, duplicate ratio under 0.40, dropped ratio over 1.40.

| Cut | Frames | Black | Largest luma step | Step ratio min | Step ratio max | Swaps seen at | Result |
|---|---|---|---|---|---|---|---|
| S1-01 | 72 | none | 0.7 | 0.98 | 1.01 | 22, 24, 26, 28, 31, 36 | PASS |
| S1-02 | 84 | none | 3.1 | 0.90 | 1.11 | 56-83 | PASS |
| S1-03 | 96 | none | 0.2 | 0.90 | 1.07 | 8, 14, 20, 30, 42, 49, 55, 62, 69 | PASS |
| S1-04 | 84 | none | 2.4 | 0.98 | 1.01 | 16, 22, 28, 34, 48-64 | PASS |
| S1-05 | 60 | none | 0.4 | 0.98 | 1.03 | 5, 10, 14 | PASS |
| S1-08 | 48 | none | 0.2 | 0.85 | 1.18 | 6-8 | PASS |
| S1-09 | 62 | none | 0.2 | 0.88 | 1.17 | 4-12, 16, 21, 30, 36, 42 | PASS |
| S1-10 | 132 | none | 0.1 | 0.99 | 1.01 | 17-18, 20-21, 38-40, 52, 56, 60, 108 | PASS |
| S1-11 | 60 | none | 0.1 | 0.99 | 1.01 | none | PASS |
| S1-12 | 72 | none | 0.3 | 0.93 | 1.05 | 14, 16, 22, 24, 48, 52, 57 | PASS |
| S1-13 | 96 | none | 0.2 | 0.96 | 1.04 | 6, 10, 19, 21, 48, 52, 57 | PASS |
| S1-14 | 60 | none | 0.1 | 0.97 | 1.01 | none | PASS |
| S1-15 | 60 | none | 0.1 | 0.95 | 1.02 | none | PASS |
| S1-16 | 60 | none | 0.5 | 0.98 | 1.03 | 24, 28, 34, 42, 48 | PASS |
| S1-17 | 108 | none | 0.9 | 0.98 | 1.01 | 30 swaps, 14 to 103 | PASS |
| S1-18a | 48 | none | 0.5 | 0.98 | 1.02 | 19, 24, 29, 34 | PASS |
| S1-18b | 38 | none | 0.1 | 0.98 | 1.01 | 22, 26 | PASS |
| S1-19 | 77 | none | 0.8 | 0.86 | 1.07 | 10, 16, 21, 26, 31, 38, 48 | PASS |
| S1-20 | 36 | none | 0.2 | 0.96 | 1.02 | 17-19, 21-23 | PASS |
| S1-21 | 72 | none | 0.1 | 0.98 | 1.01 | none | PASS |
| S1-22 | 48 | none | 0.1 | 0.98 | 1.01 | none | PASS |
| S1-23-24 | 110 | 109 (fade) | 7.0 | 0.94 | 1.14 | 1-20, 22, 25, 41, 45, 58, 64, 70 | PASS |

One fail on the way, a wrong measure and not a real issue: S1-23-24 f97 first read as a duplicate (ratio 0.34)
because the fade-to-black frames after it were in its baseline. Fade steps are now left out of the baseline (0.94).
Without `--spec` the length row is SKIP (no plan given; use `--frames N`) and figure checks do not run.

## 2. Known-bad pictures FAIL

**Made-up bad encodes of S1-21** (one frame damaged at f30, plan 72 frames):

| Damage | Rows that FAIL |
|---|---|
| frame 30 dropped | length (71), dropped (ratio 1.67 at f30) |
| frame 30 doubled | length (73), duplicate (ratio 0.00 at f30) |
| frame 30 black | black (f30), flash (f30) |
| frame 30 brightened | flash (f30, step 31.4) |

**Earlier failed versions.** The round 1 MP4s are gone, but the checker's frame dumps survive in
`/private/tmp/dt-check-g1/` (S1-03, 04, 05, 16). The old layer files are gone too, so these ran with a spec of plate +
camera + steam only (`/tmp/s1lib/legacy/<cut>-min/spec.json`); the figure is then measured on screen.

| Old cut | Known issue (check-G1) | Gate result |
|---|---|---|
| S1-03 round 1 | body not on one registered drawing, lurches at swaps | **FAIL registration** f55 (12.3 px, r 0.44), f62 (9.2 px, r 0.51), f69 (1.7 px, r 0.88). **FAIL one base** f8, 14, 20, 30, 42, 49 (r 0.01 to 0.19). Also straight outline 85 px at f42 to 48 (the d1 mat corner, item 4) |
| S1-05 round 1 | straight matte edge f0 to 4 | **NOT caught** by the on-screen straight test (reads 0). Fails only on "plate outside mattes" (1755 to 2281 px, approved version 0 to 96) |
| S1-16 round 1 | same straight edge f32 to 35 | straight outline flagged at f28 to 31 (79 px) and f36 to 43 (120 px), not at f32 to 35 |

The same three cuts in their approved versions, same minimal spec: registration 0.0 to 0.2 px at r 0.61 to 0.88,
straight outline 0 everywhere. So the registration and one-base rows separate cleanly (approved edits r 0.52 up,
shift 0.3 px down; fresh redraws r 0.19 down; the limit is r 0.30 and 1.0 px). **The on-screen straight-edge test is
weak**: it missed the one seam it was aimed at. The straight-edge test on layer files is the real one (below); wave 2
specs always have layer files.

## 3. Spec mode on approved cuts (layer files present, specs converted from wave 1 data.json)

| Cut | Result | Detail |
|---|---|---|
| S1-16 | PASS | registration 0.0 to 0.2 px (r 0.57 to 0.77), holes 0, straight 38, tone step 0.0, plate outside 0 |
| S1-03 | FAIL one base at f62 | K3 to e1 share no line art (r 0.04). All other swaps 0.0 to 0.3 px (r 0.52 to 0.82). Holes 0 to 58, tone 0.0 to 1.0 |
| S1-05 | FAIL one base at f5 | w1 to w2 share no line art (r 0.02). Other swaps 0.1 to 0.2 px (r 0.53, 0.56) |

Both fails are real findings, not thresholds: `amma-e1.png` and `amma-w1.png` are the two drawings redrawn in the last
fix round (file time 14:19, the rest 14:03). They were approved by eye. In wave 2 such a swap needs `"free"` in the
spec, which the row then states. Not run in spec mode: the other 19 cuts (no converter for the G2 and G3 formats).

Two rules were wrong at first and were changed on this evidence: enclosed holes (a gap between arm and body is a real
hole: now only pinholes under 150 px count) and dead-straight outline (a level forearm read 112 px: an outline with
an ink line along it no longer counts). Centroid and scale could not tell a real pose change (approved S1-05 f5:
0.082) from a lurch (old S1-03 f8: 0.090), so they are only gross backstops (0.12, 1.35).

## 4. Rebuild through the library

| Cut | What it exercises | Against `render/cuts/` |
|---|---|---|
| **S1-22** (CAM: plate, push, dust) | camera, kit dust, render | **bit-identical after decode**: 48 of 48 frames, mean and max difference 0. (Frame to next frame in the cut: 3.26) |
| S1-15 (CAM + dissolve + steam) | opacity ramp, steam | mean difference 1.48 levels, PSNR 41.5 dB, 0.007% of px over 16 levels. Top third bit-identical at f0; the rest is the steam (wave 1 faded it as one group, the library per drawing) plus encoder knock-on |
| S1-05 (KEY: 4 poses, shadow layers, breath, turn) | states, sched, multiply, rot | mean 1.84, PSNR 38.5 dB, 0.61% over 16 levels. The wave 1 moth shadow is not in the kit. Not a like-for-like claim |

Render: 1920x1080, 24 fps, exact frame count checked by `render()` on all three. cutcheck with their specs: S1-22
PASS, S1-15 PASS, S1-05 FAIL one base f5 (as in 3).

## 5. Image functions (`/tmp/s1lib/unit.py`)

A made-up edit: the approved S1-05 base figure on its plate, then scaled 1.005, shifted 3.30, -2.10 px, tone x 0.94 + 7.

| Function | Result |
|---|---|
| register | scale 1.0050 (true 1.0050), shift 3.69, -2.06 (true 3.30, -2.10: 0.39 px off in x) |
| register + tone | plate error outside the figure box 7.64 to 0.78; figure error against the clean drawing 3.64 |
| matte (difference; round 2 `auto` = rembg+diff gives the same 0.982) | IoU 0.982 with the true matte; missed 1.8% of figure px, extra 0.0% |
| matte_report | good matte ok (holes 0, straight 34). Box cutting the figure: clipped 511, FAIL. 11x11 hole punched: holes 121, FAIL |
| paste | 0 px changed outside the matte |
| shadow, save_rgba, strip, crops | run, sane sizes (strip 2880x270, 1:1 crops 1600x400) |

## 6. Round 2 (toolsmith 2, 2026-11-13, after the S1-29 pilot)

Outputs under `/tmp/s1lib/t2/` (gate reports in `run/`, unit test `unit2.py`). Nothing written into a cut folder.

**Regression, same inputs as sections 1 to 4.** 22 of 22 wave 1 MP4s PASS (picture only). The 4 bad encodes fail the
same rows. Spec mode (S1-16, S1-03, S1-05 with layer files and with the minimal spec; the three round 1 frame dumps;
rebuilt S1-22, S1-15, S1-05): every old row keeps its result; the only detail changes are 0.0 to 0.1 px and 0.097 to
0.098 on S1-16. `s1comp.rows()` is identical before and after the `layer_tf` refactor on S1-29, S1-05, S1-15, S1-22.
New rows on those cuts: held slide PASS everywhere; print PASS on S1-16 (0.1 to 0.2 px, r 0.57 to 0.77), S1-15, S1-22,
and FAIL on S1-03 f62 and S1-05 f5, the same two redrawn drawings that already fail one base.

**S1-29 pilot (render and spec as built; old gate: PASS on every row).**

| Row | S1-29 (one head drawing) | S1-29-twostep |
|---|---|---|
| planned swaps | PASS: f31 5876 px / floor 163, f74 738 / 185 | **PASS** (old gate FAIL): f74 362 / 185, f80 320 / 186 |
| registration | PASS, now also at the jumps: f56 0.2, f60 0.3, f64 0.2 px (r 0.87 to 1.01), f74 0.1 px r 0.79 | PASS: f74 0.1 px r 0.82, f80 0.2 px r 0.90 |
| held slide | **FAIL** f56, f60, f64 (check item 4, the glide) | **FAIL** f56, f60, f64 |
| print | **FAIL** f22 (11.0 px, r 0.37), f28 (12.2 px, r 0.46), f31 (2.1 px, r 0.66): 4 prints in 12 frames | same |
| plate outside mattes | PASS, 0 px at f0, 31, 42, 56, 60, 64, 74, 83, measured UNDER the sliding dapple | PASS, 0 px |

Print row detail: with her layer off, her base drawing is looked for in the picture (share of it found within 48 px):
f14 to f18 0.18 to 0.33 (door, half hidden: not there), f19 to f27 0.74 to 0.84, f28 to f30 0.99 (there from 0.60).
**f25 (L4 to L5) measures as held** (0.1 px, r 0.80): those two cells share the body drawing in the overlap, so the
gate counts 4 prints where the checker's eye counted 5. The swap floor is 1% of the figure's area on screen (never
under 40 px, never over the old 400).

**Library (`unit2.py`: the S1-05 figure on its plate, returned as a 1.5x crop of the master, tone x 0.94 + 7).**

| Function | Result |
|---|---|
| `pose crop=` | scale 1.0000, shift 0.01, 0.00; matte IoU 0.981; figure error against the clean drawing 1.58; 0 px changed outside the matte; full frame, matte and `info['fg']` come out in plate px |
| `pose matte=` (the true matte, drawn at crop size) | IoU 0.997, figure error 1.11 |
| rembg through `prod/lib/py` | loads (rembg 2.0.87, no download). Alone it lost 20.1% of this kneeling figure (IoU 0.799); `auto` adds the difference matte: IoU 0.981 (`rembg+diff`). Difference alone: 0.980 |
| `tone inside=` (inside of the box at gain 0.4) | room error in the box 60.6 to 3.1 (0.16 with `fade=0`); without `inside` it stays 60.7 |
| `decontaminate` on the real S1-29 base layer | default (soft edge only): matte on old-room px 9182 to 9014. `deep=24`: 9182 to 6288, the brown patch beside neck and hair mostly gone on the 2.5x crop, bun kept. 0 px changed where the matte is 0 |

Finding: the S1-29 halo is a matte fault more than an edge fault. Of 9824 old-room px inside the matte around the
head, 8738 are SOLID matte (rembg kept room between the hair strands) and 1086 are soft edge. So the default pass does
not cure it; `decon=24` (opt in, look at the crop) or a warmer room (check item 3) does.

## Not tested, known limits

- **Print row**: tuned on one cut (S1-29). It finds the character outside its own layer only in a pose close to its
  first drawing and within 48 px; a half-hidden figure (f17) is not found. It cannot see two prints that share their
  line art in the overlap (f25). It does not judge feet, floor contact, eyes or the halo (check items 3, 5, 6).
- **Held slide** fails any whole-layer move over 3 render px in one frame with the drawing held, also a wanted one:
  mark it `"free"`.
- **`decontaminate deep=`** removes figure parts coloured like the old room; only S1-29's head was looked at.
- **`par`, `rot`, `fade_black`, glow, `zlog`**: rows computed, no render compared. `slide` and `scale` are now measured
  on the S1-29 render (registration at the jumps 0.2 to 0.3 px).
- The difference matte missed 1.8% of the figure in the made-up case (skin close to the mat). Look at the 1:1 crop.
- Thresholds come from G1 night cuts and one morning cut (S1-29). The constants are at the top of `cutcheck.py`.
- Pinholes and tone step never saw a real failing case (only the punched hole; old S1-03 read 5.0 at f14).
- No wave 1 cut has a figure inside another layer, a sliding figure or a sliding multiply layer, so the 22 passes
  show no regression, not that the new rows are safe on every cut.
