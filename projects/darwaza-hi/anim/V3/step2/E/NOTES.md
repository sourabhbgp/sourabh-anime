# Darwaza step 2, the end (builder3): E1, E2, E3

Segments: `anim/V3/step2/seg-E1.mov|json`, `seg-E2`, `seg-E3` (1080x1920, 30 fps, ProRes 422 HQ, silent, reel clock,
2 s handles). Built by `E/build_e.py <scene>` on `seglib.py`: step 1's shots, cuts, joins and cameras imported from
`build_v3.py` unchanged; only what is drawn inside a shot changes. Run everything with `anim/H/py`.

Prep: `prep_e.py` (work copies, face boxes), `make_jobs.py` (Codex jobs-1, 12 images), `prep2_e.py` (each edit
registered on its key by ORB outside the changed zone, low frequencies corrected to the key's light, difference matte),
`make_states_e.py` (lip chart from `scripts/lipflap.py` on `stems-v3b/voice.wav`). Mouths: `scripts/align_mouths.py`.
Rule everywhere (hand-action skill): one key plate per shot, only the moving part pasted, outside the matte every pixel
is the key's own.

## E1 the call (89.61 to 97.61)
- **S3-07 / E1-01** (one locked plate with the floor): rendered exactly as step 1 in seg-E1's head, so the joiner cuts
  F into E1 at 89.61 between identical pictures. Her eye move at 90.11 stays step 1's 8-frame change (a face ~30 px).
- **E1-02 the phone shivering:** E1-02a's phone as a sprite over the table with the phone inpainted out. On each ring
  (0.75 s from each onset, rings 91.01 and 92.41) it buzzes: alternating 2 px sideways, 0.7 px up/down, 0.7 deg, a
  little irregular, soft attack and release. It creeps toward E1-02b's spot: 35% on ring 2, the rest on ring 3
  (eased, done 92.79). No dissolve. Scale held to 1.03 (E1-02b's phone is drawn about 11% larger).
- **E1-03 the face change:** E1-03a to 92.96, then a 2-frame blink (`edits/e13-blink`, b's face eyes shut), then b.
  A change point, so the blink is allowed.
- **Her broken try at his name (lip sync, face e13 on E1-03b):** the exhale and 'S...' only part the lips (state 1),
  'Sau...' is the round o (94.58 to 94.71), then slight, closed by 95.46. Head locked.
- **SLOW 3, the hand lifts off the tiles:** real in-betweens h1 (fingers peel up, heel of the palm down), h2 (hand
  lifted, fingers curled), h3 (higher, fingers open, reaching): h1 94.01, h2 94.18, h3 94.38 held as the peak of the
  reach to 95.01, then down the same drawings (h2 95.01, h1 95.24, flat on the tiles 95.45). E1-03c is not shown:
  its reach has the wrist about 300 px further back than h3 (a jump on a strip check); h3 carries the same reach.
  Her face stays b's with the mouths.
- **E1-04:** as step 1.

## E2 the days (97.61 to 106.01)
- The three dissolves and the locked picture as step 1 (the dissolve INTO E2-01 is the joiner's, from seg-E1's tail).
- E2-01: her hand fall shortened from a 9-frame to a 4-frame change (tiny figure, less ghost). No dust (grey light).
- Small life: a few faint motes drift up and sideways in the light (output space, they catch the light: brighter on
  bright areas), 22 at noon (E2-02), 40 warmer ones at dusk (E2-03). E2-03: the sun stripes fade 12% from 103.0 to
  106.0 (the clock stops 103.51; the light goes). 'Kitne duble ho gaye ho, beta.' has no face on screen.

## E3 (106.01 to 125.31)
- **E3-01 the palm down the sleeve:** three in-betweens s1 s2 s3 (edits of E3-01a; s3 = E3-01b's hand on a's sweater)
  at 106.55, 106.66, 106.77 (3 frames each), then s3 held. One shared matte for the three (their union), because Codex
  redrew the knit everywhere and a per-drawing matte cut the upper arm. E3-01b itself is not shown (its sweater is
  redrawn; a switch would boil the knit).
- **E3-02 the line and SLOW 4:** plate E3-02b (her face b's for the whole shot), lip sync (e32) on 'Tumne kaha tha
  na... aake pehnunga.' (soft laugh pulses first, o on Tum, aake, nun). Hands pasted: E3-02a's grip until 111.13,
  p1 (lifting), b 111.27, p2 (coming down) 111.42, E3-02c on the wool 111.52 (pat 111.55), p2 111.85, b 111.95,
  p2 112.12, c 112.22 (pat 112.25), held; her face held to 113.31.
- **E3-03 the zoom:** step 1's camera code and layer logic unchanged (copied into `e3_frame`; it re-registers the
  layers: E3-03b (17:39) and the final b2/c/c2 (17:50) are exact 2x nests, rot under 0.02 deg; b2's plate lands where c has it, within about 10 px, so the move is about 4.3x to
  1x now). Layer mattes re-cut from the new layers into `work/e3-masks` (`e3_masks_e.py`; step 1's folder untouched).
  - a layer: E3-03a2 throughout, the laugh lip-synced (e33a): closed smile until 114.81, laugh pulses to 115.81,
    then a2's own open smile (matches b's smile at the handover). No a to a2 face dissolve.
  - b layer, the plate push: E3-03b with q1 (hand leaves its rest, 117.15), q2 (fingers at the plate rim, 117.25),
    then E3-03b2's arm (117.35). Jobs-2 (Codex).
  - c layer, the palm-down reach: E3-03c2 throughout for her face (laughing), lip-synced (e33c, a 140 px face box)
    on 'Bajne do, beta. Tum khao.' 120.91 to 122.76; her arm is E3-03c's (hand on the plate) until 120.10, r1
    (lifting off the rim, palm turning down; drawn on a 2x crop, put back) for 4 frames, then c2's reach.
  - Black on bell 8 at 123.81 (hard), black to the handle end.

## Codex
jobs-1 (12 images) + jobs-2 (4) + jobs-3 (r1 and the c2 mouths redrawn on the 17:50 c/c2; the 17:57 c2 changed only her hand, so the arm layers were re-registered and r1 and the mouths kept), weekly limit 10% before, 11% after. Logs: `step2/b3.log`, `b3-2.log`, `b3-3.log`.

## Known and accepted
- E1-02: the board's drawn shiver marks around the phone stay on the table (they are painted into the plate) while the
  phone sprite moves; the inpainted strip it uncovers is at most 12 px.
- E1-03c and E3-01b (approved frames) are not shown: h3 and s3 carry their poses on the locked key plates.
- E3-01: s1 to s3 show the maroon sleeve below the shawl as the arm extends (a has the shawl lower); changes with the
  move.
- seg-E1 starts inside S3-07 (handle 87.61); its frames up to 91.01 are step 1's. If the floor segment adds life on
  S3-07 before 89.61, cut F into E1 exactly at 89.61 (same plate, hard).

## QA step 2 fixes (reviews/qa-darwaza-v3-step2.md)
- #1 E3-02 framing: the plate is now the bottom 1672 rows of the 941x1872 drawing (6% higher than step 1's centre
  crop, all the outpaint allows) and the push ends at [2, 4, 96, 96] (2% more): the hands and the knit shoulders sit
  at about y 1200 to 1480 at every moment (checked 108.0 to 113.3).
- #2 E1-03a: the sheet's parted lips (e13 state 1) from the cut 92.81; no drawn open mouth.

## Polish round 1 (POLISH-BRIEF-R1.md)
- **#1 her body never fades (E2):** `e2_frame` renders 97.61 to 103.96 itself. The three time dissolves blend only
  the room's light; her figure is always one whole drawing (mattes `e2_mattes.py`, output px), relit by the blended
  light (low-frequency ratio from the room with her left out): lying (E1-04) until 98.11, sitting (E2-01a/b, hand
  falls 99.21) until 100.31, standing (E2-02) after, and she stays standing as noon goes to dusk 102.01 to 103.01
  (the neglected empty-hall drawing S0-hall-gone-low around her, its stripes fading from 103.0). Each pose change is
  one clean switch on the dissolve's middle frame (a time jump), never a crossfade of her.
  On 'Kitne duble ho gaye ho, beta.' we are on her: E3-01 (her hand on the sweater) hard from 103.96, its push from
  there; the stroke stays at 106.55.
  seg-E1's tail (97.61 to 99.61) and seg-E2's head (95.61 to 97.61) carry the SAME frames, so the joiner's 1.0 s
  E1/E2 dissolve is a no-op. seg-E2 ends on E3-01 (103.96 to 108.01) and seg-E3 starts on it: identical frames, the
  joiner's hard cut at 106.01 is invisible.
- **#2:** E3-02 into E3-03 dissolves through the cut over 15 frames (113.06 to 113.56), was 6. The zoom is unchanged.
- **#3 the look:** `grade.py` on every output frame: edge-preserving flatten (OpenCV recursive filter sigma_s 15,
  sigma_r 0.16, then a light bilateral, 85% mix: outlines stay, painted texture, knit and pores calm down),
  saturation x1.12, contrast x1.06. Ramped in on the floor plate shared with seg-F (0 at 89.61, full at 91.01).
  Checked side by side with Scene 2 frames (21, 36, 47, 53 s).

## Polish round 2 (POLISH-BRIEF-R2.md, reviews/qa-darwaza-final.md)
- **#1 no face-to-face dissolve:** E3-02 holds her face after the last pat, then the camera moves down onto her
  hands on the knit shoulders (112.70 to 113.12, eased, box [17.5, 35, 65, 65]: chin out), then a 10-frame dissolve
  through the cut (113.14 to 113.48) into E3-03, on drawer2's new E3-03a/a2 (19:05: cracked left lens, black eye,
  scab as E3-02a; nesting still exact 0.5x; the a2 mouth zone unchanged, e33a kept; layer mattes re-cut).
- **#2 100.33:** a clean hard time cut of the whole picture at frame 3010 (100.333), grey morning to noon; no room
  dissolve, no pop inside it. The other two time dissolves keep her solid as in R1.
- **#3 zoom seam 117.9 to 118.4:** E3-03b now fades as one picture (its room is c's: no matte, feather 7%), and its
  bottom-left corner (the foreground chair and sweater, which c redrew lower and further left: b's chair top has no
  counterpart in c) crosses to c in 8 frames as the plate push lands (117.30 to 117.57, the eye on her hand), long
  before b's edges enter the frame. No layer edge, no half-transparent chair lingering; the chair top does fade there.
- **#4 E1-04:** the push ends at 1.04 (was 1.02); E2 stays locked at E1-04's end framing (mattes re-cut).
- Shared frames re-checked: seg-E1/seg-E2 at 98.0 and seg-E2/seg-E3 at 105.0 identical (mean diff 0.0).
