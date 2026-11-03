# Judge, round 5 (independent)

Inputs: master `brand/characters/lead/master-face-phase2.png` against `shots/r5-match.png`, region
crops at 2x to 4x with the same boxes as before, phone size (360 px), `r5-faceq34`, `r5-faceside`,
`r5-face`, `r5-q34`, `r5-front`, `r5-side`. Coordinates are in the 1080 match frame.

This round, every number below was measured with pixel scans unless marked "by eye". Numbers in
my round 3 and round 4 reports were read by eye from crops, and several were wrong (next section).

Headline: the best round so far. Right brow, nose and mouth reach 9, and the front holds up as the
same boy at phone size apart from the hair. Thirteen parts or views are still below 9 (hair
parked). The biggest measured misses left are the neck (19% too narrow), the brown eye's outer
lash (about 2.5x too thick) and the right jaw (up to 11 px high). The jaw was not in my earlier
lists, and on the lash I asked for the wrong direction (thicker).

## The three disputes: accepted, with one caveat on (c)

| Dispute | My number | Measured | Verdict |
|---|---|---|---|
| (a) Master right brow thickness | 15 to 18 px | 20.8 px through the body, 19 at the inner end, 13.9 near the tail | Builder right (21 to 22 is the body). Mine was wrong |
| (b) Master chin line | y 788 | Dark line core y 795 to 800 at x 555 (top edge 794 from x 540 to 570) | Builder right. Mine was wrong |
| (c) Skin hue | "too orange-peach, shift it" | Lit patches: left cheek master #dc996a, r5 #db9868; right cheek #db996b, #db9868; chin #d89566, #d89566 | Hue is right. Claim retracted. No hue shift needed |

Note on (c): the lit skin match is confirmed. The exact whole-face match (#d08e60 both) did not
reproduce with my mask: over a face plus neck box I get master #cc895c (hue 23.9), r5 #d08e60
(hue 24.6). The likely reason is a different mask, and the gap itself is shadow coverage, not hue:
29.6% of the skin pixels in that box are shadow in the master, 17.1% in r5. So the remaining skin
work is shadow area only.

## Corrections to my own earlier instructions

These came from me, not the builders. Do not act on the old versions.

1. Brows. In round 3 I asked for "about 20% thicker". Round 3 was already at 21 to 23 px against
   the master's 20.8. That instruction caused the round 4 slabs (27 to 28 px), and I then blamed
   the builders. My round 4 reading of "about 25 px" was also low.
2. Chin. "Narrow the last 30 px of the V" was wrong. The master's chin has a flat bottom about
   30 px wide (y 794 from x 540 to 570). It is not a sharp point.
3. Shirt folds. I asked for lighter strokes twice. The master's folds are darker than the base:
   luminance 35 to 39 against a base of 45, with nothing above 46. r5 has highlights up to 61.
   The sheen arcs in r5 come from my instruction.
4. Outer lash. "Thicken the outer wedge about 20%" was wrong. It was already too thick in round 3.
5. Collar. "About 35 px at the sides, about 30 at the bottom" was wrong. Measured vertically the
   master is 46 at the bottom and 52 to 56 at the sides.
6. Ears. The push-out requests are withdrawn per Sourabh's direct note. Ears are now judged on
   quality only.

## Scores

| Part | R3 | R4 | R5 | Note |
|---|---|---|---|---|
| Face structure (outline, cheeks, jaw, chin) | 6.5 | 8 | 8.5 | Chin height now right |
| Ears (quality only) | 4.5 | 7.5 | 7.5 | Better in 3/4 and side, worse in front |
| Eye, picture-left (gold) | 7.5 | 8 | 8.5 | |
| Eye, picture-right (brown) | 7.5 | 8.5 | 8 | Scoring correction, not a regression (see below) |
| Brow, picture-left | 8 | 6.5 | 8.5 | |
| Brow, picture-right | 8.5 | 7 | 9 | Top edge within 1 px of the master along its length |
| Nose | 8.5 | 8.5 | 9 | Seam and tone step gone |
| Mouth | 8 | 9 | 9 | |
| Neck | 6 | 7.5 | 8 | Shadow much better, width worse |
| Collar | 7 | 8.5 | 8.5 | |
| Shoulders | 6.5 | 8 | 8.5 | Silhouette within 6 px from x 120 to x 1020, except 10 to 14 px low right of the collar |
| Skin colour and shading | 7 | 7.5 | 8 | |
| Line art | 6.5 | 8 | 8.5 | |
| Hair (PARKED) | 4 | 4 | 4 | Unchanged, parked |
| Same boy, front | 7 | 8 | 8.5 | |
| Same boy, 3/4 | 6 | 7 | 7.5 | |
| Same boy, side | 5 | 6.5 | 7 | |

## Regressions and new defects in round 5

1. Neck is narrower than in round 4. Width at y 800: master 321 px (x 399 to 720), r4 283, r5 259.
2. Ears in front view lost the inner bowl: now pale with two thin lines and a small oval that reads
   as a mole by the cheek (by eye).
3. Shirt folds became glossy arcs that read as satin sheen. Cause: my instruction, see above.
4. Side and 3/4: moving the chin down made it a long tab, with a pinch in the 3/4 jaw outline just
   above the chin (by eye).
5. Side view: a faint thin line runs down the nose bridge from brow to tip (by eye).

The brown eye's drop from 8.5 to 8 is not a regression: the wing is the same as in round 4, and
this is the first round I measured it.

## Fixes for every part below 9, ranked by impact

### Neck 8
1. Widen the neck in the front view by about 60 px at y 800 (edges from x 418 and x 677 toward
   x 399 and x 720). Widen left-right only: the depth in the side view must not grow.
2. Neck lines: the master's are wedges that thicken toward the bottom and bend at the collarbones.
   Ours are thin and straight (by eye).
3. Keep the new soft shadow and teardrop notch. They work.

### Eye, brown 8
1. Cut the outer lash wing. Thickness by column: x 700, master 12, r5 17; x 715, 13 against 23;
   x 725, 12 against 30. Bring it to about 12 to 13 px with a sharp point past the white, not a
   fat rounded end.
2. Inner lashes: the three evenly spaced triangles read as sawteeth. Sweep them outward along the
   lid, closer to the line, with uneven lengths (by eye).

### Eye, gold 8.5
1. Same lash fix as the brown eye. Thicken the band slightly on the inner side (x 455: master 17,
   r5 13).
2. Lower iris: brighten the band to the master's saturated yellow gold; the amber now looks
   slightly dull (by eye).

### Ears 7.5 (quality only, do NOT move them out)
1. Bring back one dark inner bowl that fills the inside of the ear in the front view, with a soft
   edge. Keep the thin fold lines on top of it.
2. Remove the small separate oval next to the cheek; merge it into that bowl. Keep the 3/4 and side
   comma shape, which works.

### Face structure 8.5
1. Right jaw is too high. First dark y, master against r5: x 570, 794 and 789; x 590, 785 and 774;
   x 630, 753 and 745; x 670, 719 and 714. The left side is within 3 px. Lower the right jaw so the
   chin is symmetric around x 555.
2. Flatten the chin bottom to about 30 px wide (x 540 to 570 at y 794 to 796), replacing the point.
   This also helps the tab in side view.
3. Picture-left temple: there is still a light stripe and thin lines by the hair (about x 335 to
   355). Clean it to one edge (by eye).

### Brow, left 8.5
1. The inner end is cut square. The master's end is angled to a slanted point (by eye). Apply to
   both brows.
2. Outer visible part is a little thin (x 400: master 19, r5 15). Do not change the thickness
   elsewhere: x 440 to 460 is 20 to 21 against a master of 21.

### Collar 8.5
1. Band is too thick at the sides. Vertical thickness at x 400: master 56, r5 67. At x 700: master
   52, r5 67. Bottom at x 555: master 46, r5 52. Bottom edge is right (y 1061), so move the inner
   edge down.
2. Dark edge under the band: 5 px against the master's 2 to 3. Thin it. Also round the small bump
   at about (289, 847) and its mirror (by eye).

### Shoulders 8.5
1. Replace the light arcs with darker folds: 2 to 3 per side, luminance about 35 to 39 on the base
   of 45, nothing lighter than the base.
2. Lift the two ends of the shoulder line: at x 5, master 956, r5 986; at x 1075, master 948, r5
   969. Also raise the line just right of the collar: at x 810, master 841, r5 855; at x 840,
   master 851, r5 861.

### Skin colour and shading 8
1. Leave the hue alone. Add shadow area: 17.1% of skin pixels are shadow against the master's
   29.6%. The neck fix adds some of this.
2. Widen the outer cheek shade toward the master's width. The builder notes record 8 px against
   25 px, and a wider band left a smudge in side view, so gate it by view or shape it to avoid that.

### Line art 8.5
1. Thin the collar's dark edge (see Collar) and clean the left temple lines (see Face structure).
2. Remove the faint nose-bridge line in side view (by eye).

### Hair 4 (PARKED)
Unchanged. Same notes as round 3.

### Same boy: front 8.5, 3/4 7.5, side 7
1. Front: neck width and the brown lash wing are the biggest gains left, then the ears.
2. 3/4: fix the pinch in the jaw outline above the chin (the flat chin should help). The gold eye
   is still a sliver behind the hair strand (by eye).
3. Side: shorten the chin tab so the jaw runs into the chin in one line. The lower face is still
   flat between nose and chin (by eye).
