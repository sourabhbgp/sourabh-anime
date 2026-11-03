# Judge, round 6 (independent)

Inputs: master `brand/characters/lead/master-face-phase2.png` (scaled 623 to 1080) against
`shots/r6-match.png`, region crops at 2x to 4x, phone size (360 px), `r6-faceq34`, `r6-faceside`,
`r6-face`, `r6-q34`, `r6-front`, `r6-side`, with r5 beside r6 for 3/4 and side. Coordinates are in
the 1080 match frame. Numbers are pixel scans. Anything marked "by eye" was not measured.

Headline: the shapes are now very close. Jaw, chin, neck width, brows and shoulder line all track
the master to within a few px, and six parts are at 9. Ten parts or views are still below 9 (hair
parked). The worst new problem is a regression: the ink line on both jaw diagonals has gone, in
all three views. Line art dropped from 8.5 to 7.5 because of it.

## Corrections to my own earlier instructions

1. Outer cheek shade: I was wrong. In round 3 I wrote that the master darkens toward the sides, and
   in round 5 I asked for the shade to be widened. Scanned 6 to 31 px in from the outline at five
   rows, the master stays at luminance 164 to 169. It has no outer cheek shade. Delete it.
2. Collar: my round 5 vertical scans at x 400 and x 700 cut the band at an angle, so they misled
   the fix. The side band should be judged by a horizontal scan (see Collar).
3. Lash: my round 5 instruction stopped at x 725 and left out the master's corner wedge at x 735.
   That is why the wing became a flat flick.

## Scores

| Part | R3 | R4 | R5 | R6 | Note |
|---|---|---|---|---|---|
| Face structure | 6.5 | 8 | 8.5 | 9 | Jaw within 3 px at every column read; flat chin bottom matches |
| Ears (quality only) | 4.5 | 7.5 | 7.5 | 8 | Bowl is back; p10 tone 94 and 90 against master 94 and 96 |
| Eye, picture-left (gold) | 7.5 | 8 | 8.5 | 8.5 | Iris better, lash corner worse |
| Eye, picture-right (brown) | 7.5 | 8.5 | 8 | 8.5 | Band now 12 to 15 px against 12 to 13 |
| Brow, picture-left | 8 | 6.5 | 8.5 | 9 | 18 to 21 px against 20 to 21 |
| Brow, picture-right | 8.5 | 7 | 9 | 9 | Unchanged thickness, inner end better |
| Nose | 8.5 | 8.5 | 9 | 9 | |
| Mouth | 8 | 9 | 9 | 9 | |
| Neck | 6 | 7.5 | 8 | 8.5 | Width 324 against 321 at y 800; chest shadow too big |
| Collar | 7 | 8.5 | 8.5 | 8.5 | Bottom right; sides now too thin |
| Shoulders | 6.5 | 8 | 8.5 | 9 | Within 9 px everywhere; fold tones match |
| Skin colour and shading | 7 | 7.5 | 8 | 8.5 | Means match, some shadow is in the wrong place |
| Line art | 6.5 | 8 | 8.5 | **7.5** | REGRESSION: jaw ink gone |
| Hair (PARKED) | 4 | 4 | 4 | 4 | Parked |
| Same boy, front | 7 | 8 | 8.5 | 8.5 | The gap to 9 is mostly hair and the missing jaw ink |
| Same boy, 3/4 | 6 | 7 | 7.5 | 8 | |
| Same boy, side | 5 | 6.5 | 7 | 7.5 | |

## Regressions and new defects in round 6

1. Jaw ink missing. Darkest pixel on the jaw at each column (master, r5, r6): x 440, 2, 27, 108;
   x 460, 0, 27, 88; x 650, 1, 27, 108; x 670, 6, 27, 108. Values of 88 to 108 are only the shadow
   tone, so there is no line there. x 420 and x 690 still have ink (27). In 3/4 and side the jaw is
   defined only by the shadow edge for much of its length.
2. Chest shadow too large. Row 985, x 620 onward: master 160 to 162, r6 133. Between the neck
   lines at row 960 (x 545 to 605): master 166, r6 133. Its left edge is a visible vertical
   boundary at about x 590, dropping from 164 to 133 in about 12 px at row 985.
3. Collar sides over-corrected, now too thin (see Collar).
4. Lash corners: both wings are flat thin flicks now (x 735: master 26 px, r5 34, r6 7).
5. Side view: a pointed skin wedge now sticks out behind the ear under the hair, and the shadow on
   the jaw has a wobbly raised edge (by eye).

## Which 3/4 and side losses come from the parked hair

The point splits are my estimates, not measurements.

| View | Score | Lost to parked hair (about) | Lost to other parts (about) |
|---|---|---|---|
| 3/4 | 8 | 1 | 1 |
| Side | 7.5 | 1 | 1.5 |

Caused by the parked hair:
- 3/4: the strand across the gold eye, which is why the eye reads as a sliver. The eye itself is
  not the fault, so do not change the eye for this.
- 3/4 and side: wrong silhouette, swept back to a ponytail-like mass with no side locks by the ear
  and jaw, so the head shape and the frame around the face are wrong.

Caused by other parts, fixable now:
- 3/4 and side: missing jaw ink (line art). This is the largest non-hair loss.
- 3/4: lash flick on the brown eye; collar sides.
- Side: wobbly shadow edge on the jaw, flat area between nose and chin, faint nose-bridge line (by
  eye).
- Side, unclear: the skin wedge behind the ear is a head or neck shape, so I count it here, but a
  rebuilt hair mass might cover it. Fix it anyway, because it is a new defect.

## Fixes for every part below 9, ranked by impact

### Line art 7.5
1. Restore the ink on both jaw diagonals, from about x 420 to the chin and x 690 to the chin, at
   luminance 27 or below and 3 to 5 px wide, in all views. Compare with r5, which had it. An ink
   setting for lit areas is the first place to look: `notes/lineart.md` records the lit jaw line
   vanishing before, at `lightThin` 0.4.
2. Upper cheek outline is thin at y 560 (darkest 45, r5 63). Darken it to 27 next to the ears.
3. Remove the faint nose-bridge line in the side view (by eye).

### Skin colour and shading 8.5
1. Delete the outer cheek shade. At 6 to 16 px in from the outline, left side, rows 540 to 700:
   r6 113 to 145; master 164 to 169. The right side has a weaker one (158 to 166). This also clears
   the left temple stripe.
2. Shrink the chest shadow (see Neck fix 1). Leave hue alone. The skin mean is #c9885b against
   #cc895c and shadow share is 30.7% against 29.6%, but that match partly comes from shadow in the
   wrong places. Check the share again after both fixes and add any lost area under the jaw.

### Neck 8.5
1. Bring the shadow back up. Keep the strip between the neck lines lit from y 950 down (master 166
   at x 545 to 605), and lit right of it from about y 985 (master 160 or more). Keep the shadow on
   the upper neck and right of the right neck line above that. Remove the vertical edge at x 590.
2. Keep the width, lines and teardrop notch. They work.

### Collar 8.5
1. Side band too thin. Horizontal width (master, r5, r6): y 880, left 51, 55, 38, right 48, 55, 41;
   y 900, left 54, 62, 44, right 51, 61, 46; y 930, left 60, 71, 52, right 57, 72, 54. Add about
   10 px. Do not change the bottom: 45 against 45 at x 555 is right.
2. Add it on the outside on the right, where the outer edge is too far in (x 814 against 828 at
   y 900, x 819 against 830 at y 880). Left outer edge is within 4 px, so add it on the inside there.

### Eyes 8.5 each
1. Brown eye: keep the band at 12 to 13 px through x 725, then add the master's corner wedge: at
   x 735 dark from y 456 to y 482 (26 px, r6 7), running down beside the white instead of flicking
   out flat. Gold eye: do the same on its outer corner where the hair allows (by eye).
2. Inner lash edge on both eyes is ragged with small steps. Make it 2 or 3 clean swept strokes
   along the lid (by eye). Keep the gold iris: its new colour works.

### Ears 8 (quality only, do NOT move them out)
1. The bowl is one soft mass. Add crisp inner shapes: a darker fold inside the bowl with a clear
   edge, and keep the thin lines (by eye).
2. The bowl blurs into the cheek edge, worst on the right. Give that side a clean edge. Deleting
   the cheek shade and restoring the outline should do most of this.

### Same boy: front 8.5, 3/4 8, side 7.5
1. Front: jaw ink and cheek shade, then collar sides. The remaining gap to 9 is hair.
2. 3/4: jaw ink, then brown lash corner. The gold eye waits for the hair.
3. Side: jaw ink, remove the skin wedge behind the ear and smooth the jaw shadow edge, then add a
   little shape between nose and chin. The silhouette waits for the hair.

### Hair 4 (PARKED)
Unchanged. Rebuild notes as in round 3, plus: move the strand clear of the gold eye at 3/4.
