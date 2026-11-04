# Judge, upper body against references, baseline u0 (independent)

Renders: `shots/u0-matchbody.png`, `u0-matchbody_ref_0.5.png`, `u0-waist.png`, `u0-waistq34.png`, `u0-waistside.png`,
`u0-waistback.png`. References (approved only, `data-v2-rejected` not used): `lab/open-image/train/lead/data-v2/` 39, 40, 41, 42, 48, 49,
50, and `public/ref/model-sheet-v3.png`.

Method: ratios only, with **L = tee length** (top of tee to hem at centre) as the unit. Sheet front, sheet back and our matchbody are scanned
the same way; ref 40 against `u0-waistside` for the side. The sheet's head is too big and its body narrower, so its absolute widths
are **not** targets. Refs 39, 41, 42, 48, 49, 50 are posed, so they were read by eye for fit and marked so.

Verdict: **overall likeness 5.5, target 7.** This is a different measure from the w6 rubric 8: w6 asked "clean anime body?", this asks "is it
the approved character?" The biggest gaps are the missing drop-shoulder seam, the block-shaped tee, and arms with no elbow.

## Corrections to my own earlier rules

The references show four of my rubric calls pushed the body away from the character. Please drop them.
1. **Sleeve at most 1.5x the arm (w1).** Ref 40: 122 px cuff against about 65 px arm, **1.9x**. My old "fail" at 1.85x was right on the reference.
2. **Hem flare at most 5% (w1).** Sheet tee grows 18% from .55L to .95L (back 15%); ref 40 depth grows 27% from .20L to .90L. The tee is meant to be
   A-shaped. I removed what the reference has.
3. **Seam.** I reported the seam loops poking out, and the seam was then removed. I listed that as "fixed". All refs show the seam (by eye). The ends
   were the bug, not the seam.
4. **Long folds (w3).** Refs 42, 49, 50 have long diagonal folds (by eye). The w3 fault was two parallel, constant-width marks forming a V, not their length.

## Scores (likeness, 0 to 10)

| Part | Score | Main gap |
|---|---|---|
| Tee silhouette and oversized fit | 5.5 | Block, not A-shape; chest too deep |
| Drop shoulder | 4 | No seam at all |
| Sleeves | 5.5 | Too long, too narrow from the side, angle too flat |
| Cuffs | 6 | Thin, flatter tilt, ribbed, duller yellow |
| Collar | 7 | Size and band close; colour duller |
| Hem | 5.5 | Waistband shows below it; no stitched hem line |
| Folds | 5 | Few small marks; refs have long, soft-sided drape |
| Arms | 5.5 | Too long, widest at the top |
| Elbows | 4 | No pinch: the reference's main arm landmark |
| Shoulders | 5.5 | Too flat, with a flat knob |
| Forearms | 6 | Good taper, belly too high, 12% long |
| Wrists | 6.5 | Width ratio close; sits too low |
| Hands | 5 | Too curled and fanned, reads short |
| **Overall upper body** | **5.5** | |

## Measured ratios

| Ratio | Sheet front | Sheet back | Ref 40 side | Ours |
|---|---|---|---|---|
| Cuff bottom from tee top /L | .467 | .481 | .478 | **.518** (side .515) |
| Cuff to wrist /L | .50 | .50 | not scanned | **about .56** |
| Elbow pinch: width at .10L below cuff / belly | .84 | .86 | .89 (side, at .08L) | **1.0** (side .94) |
| Belly position below cuff /L | .22 | .22 | .20 | **.10 to .14** (side .12) |
| Wrist width / belly | .57 | .58 | not scanned | .54 |
| Wrist to fingertip / cuff to wrist | .61 | .62 | not scanned | **.40** |
| Cuff bottom to fingertip /L | .80 | .81 | not scanned | .78 |
| Arm outward slope, cuff to wrist | .096 | not scanned | | .096 (matches) |
| Shoulder slope, collar edge to shoulder point (dy/dx) | .50 | .50 | | **.375** |
| Flat vertical rows at shoulder edge | 0 | not scanned | | **20 rows** (`u0-waist`, y 865 to 885) |
| Cuff thickness /L | .046 | .047 | .045 | **.039** (side .043) |
| Cuff tilt (dy/dx) | .27 | .27 | | **.15** |
| Cuff width / arm below it | 1.1 to 1.2 | | **1.9** | 1.23 (side **1.6**) |
| Tee width, .95L / .55L | 1.18 | 1.15 | | **1.04** |
| Depth at .20L /L | | | .32 | **.40** |
| Depth at .90L /L | | | .41 | .42 (matches) |
| Collar band at centre /L | .032 | | | .034 (matches) |
| Waistband visible below hem /L | 0 | | | **about .02 to .03** |

Colours: navy (31, 48, 85) against ours (31, 44, 82): matches. Shorts match. Mustard (249, 195, 28) against ours (224, 165, 42). Skin
(243, 173, 116) against ours (219, 152, 104), but ours is on the README value, so that one is Sourabh's call and not an instruction.

## For the arms agent (ratios and removals; order matters)

1. **Wrist up.** Wrist sits at .97L from tee top in the sheet (level with the hem); ours is about 1.08L. Shorten the arm so cuff to wrist is .50L once the
   cuff is at .47L. Keep the outward slope, which already matches.
2. **Elbow pinch, the top item.** Width just below the cuff should be **.85 of the belly**, front and back (.89 side). Ours is 1.0. Narrow the top of the
   forearm; do not add a bump, cap or tick. Leave the elbow cap as it is.
3. **Belly lower.** Widest forearm point at **.22L below the cuff** (ours .10 to .14). Wrist width stays near .57 of the belly.
4. **Shoulders.** Slope .50 (ours .375), and remove the flat run: the edge should keep moving outward with no vertical section. Sheet has 0 flat rows,
   ours has 20. Remove, do not add a shape.
5. **Hands.** Open the `relaxed` curl and reduce finger spread, so wrist to fingertip reads .61 of cuff to wrist. Fingertip height barely moves (ours
   .78L, sheet .80L below the cuff, before the wrist moves), so this is a pose change, not longer bones. Fingers should hang loosely together (by eye).
6. Do not change the arm angle.

## For the tee agent (already rebuilding)

- A-shape: width at .95L = 1.15 to 1.18 of width at .55L. Depth at .20L = .79 of depth at .90L (ours .97).
- Sleeve end .47L, cuff tilt .27, side cuff 1.9x the arm. Front stays near 1.2x.
- Bring the armhole seam back, ends inside the silhouette. Long folds are allowed; keep them unparallel and tapered, no V.
- Hem: hide the waistband below it; refs have a stitched line above the edge (by eye).
- Cuff thickness .046L.

## Questions for Sourabh (conflicts, not mine to settle)

- **Cuff ribs:** README says ribbed, approved refs are plain (by eye). Removing `cuffRibGeo` would match the refs.
- **Mustard and skin:** refs are brighter than the locked values. Keep locked, or move to the refs?

## Limits

- L comes from the sheet's proportions. Cuff position is confirmed by ref 40; the hand and wrist ratios rest on the sheet front and back only.
- Sheet front and back are drawn from one design, so they are not independent checks.
- Arm width at the belly and the gap to the torso are not used as targets, since the sheet's body is narrower.
