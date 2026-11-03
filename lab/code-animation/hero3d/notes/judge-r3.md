# Judge, round 3 (independent)

Inputs: master `brand/characters/lead/master-face-phase2.png` (scaled 623 to 1080) against
`shots/r3f-match.png`, plus 50% overlay, region crops at 2x to 4x, phone size (360 px), and
`r3f-face`, `r3f-faceq34`, `r3f-faceside`, `r3f-q34`, `round3-final`.
Coordinates below are in the 1080 match frame.

Headline: feature placement is now very close (eyes, nose, mouth, brows sit within about 5 px of
the master in the overlay). What still says "different boy" is the lower face (round wide chin
with a dark jaw band), the ears, the neck, and the flat hard line art. The 3/4 and side views fall
off much more than the front.

## Scores

| Part | Score | Builder self-score |
|---|---|---|
| Face structure (outline, cheeks, jaw, chin) | 6.5 | 7.5 |
| Ears | 4.5 | n/a |
| Eye, picture-left (gold) | 7.5 | 7 |
| Eye, picture-right (brown) | 7.5 | 7 |
| Brow, picture-left | 8 | 9 |
| Brow, picture-right | 8.5 | 9 |
| Nose | 8.5 | 8 |
| Mouth | 8 | 8.5 |
| Neck | 6 | 7 (body) |
| Collar | 7 | 7 (body) |
| Shoulders | 6.5 | 7 (body) |
| Skin colour and shading | 7 | n/a |
| Line art | 6.5 | n/a |
| Hair (PARKED) | 4 | parked |
| Same boy, front | 7 | n/a |
| Same boy, 3/4 | 6 | n/a |
| Same boy, side | 5 | n/a |

Phone size (360 px): reads as a related boy, not the same boy. The things a viewer sees first at
that size are the hair (parked), the ears sticking out like flat paddles, the dark jaw band, and
the wide straight neck. Eyes, nose and mouth hold up well at phone size.

## Fixes per part, ranked by impact

### Face structure 6.5
1. Make the chin a pointed V. In the master both jaw lines run as near-straight diagonals from
   below the ears (about x 378 and x 745 at mouth level) and meet in a defined point at about
   (555, 788). Ours curves into a broad U, so the lower third is about 10 to 15% too wide below
   the mouth. Narrow the lower jaw vertices toward the midline and sharpen the chin apex.
2. Remove the dark brown crescent band hugging the lower jaw on the face side. At phone size it
   reads as a second chin or a beard. The master has no shadow on the face side of the jaw; its
   shadow is a cast V on the neck under the chin (see Neck).
3. Remove the stray vertical line and darker vertical band on the picture-left cheek near the ear
   (about x 340 to 360, y 470 to 640). The face outline shows through the ear region, so the ear
   looks pasted on.
4. Cheek side shading: the master darkens softly toward the sides under the hair. Ours is a flat
   field plus a hard band. Use one soft, wide gradient band at the outer cheeks instead.

### Ears 4.5
1. Draw a real anime ear: C-shaped helix rim, an inner antihelix fold, and a dark concha bowl
   whose opening faces forward. Now it is a flat vertical oval with a single brown blotch in
   front and a bullseye (two concentric brown rings) in 3/4 and side. The blotch and the bullseye
   are the biggest single errors.
2. Ear placement and size: the master ears flare out further (outer edge about x 250 left,
   x 830 right; ours about x 293 and x 790) and tilt out at the top. Push them out about 35 to
   40 px each side, tilt the top outward about 10 to 15 degrees, keep the top near the brow line
   (y about 455).
3. Thin the ear outline to the face line weight and let the ear meet the head with no closed seam
   line across its front.

### Eyes 7.5 each
1. Remove the two flat brown bars, one floating above each eye (lid crease band) and one below
   (under-eye band). The master has a thin dark crease line close above the lash and nothing
   under the eye. The bars make the eyes look tired and boxed.
2. Open the lower lid. Ours is a full dark line that closes the eye, meeting the upper lid in a
   sharp inner corner. The master's lower line is thin, only on the middle and outer part, and
   fades out toward the inner corner.
3. Upper lash shape: add the 2 to 3 short feathered lash strokes at the inner upper corner (both
   eyes in the master have them) and thicken the outer wedge so it is heaviest at the outer
   corner, about 20% thicker than ours.
4. Iris: let the upper lash cover the top 10 to 15% of the iris (the master iris is clipped by
   the lid, ours floats fully round). Brown iris about 7% too small: scale it up 7%.
5. Gold iris colour: ours is too pale lemon in the lower half and the radial spokes are too
   regular. Deepen to amber orange at the top, saturated gold at the bottom, softer and irregular
   lighter flecks. Brown iris: slightly darker and warmer red-brown.

### Brows: left 8, right 8.5
1. Picture-left brow starts about 35 px too far out (ours about x 350, master about x 385) and is
   too straight. Shorten the outer end and give it the same slight arch as the right brow.
2. Both brows: make the inner head blunt and thicker (about 20% thicker body), taper only the
   outer tail, and on the picture-right brow bend the tail slightly downward.

### Nose 8.5
1. The shadow wedge starts about 5 px too high and is a single flat tone. Start it lower, make the
   top a thinner point, and give it a darker gradient toward the tip.
2. Tip line: make the bottom hook thicker and shorter, a small bold black hook with a short soft
   tail. Ours is a long thin line.

### Mouth 8
1. Line weight: the master's smile line is thicker in the middle and left with small bulbous
   ends and a thicker hook up at the right end. Ours is thin and even. Add weight variation:
   about 1.5x at the centre-left and both ends, thin only just before the ends.
2. Add the small light lip highlight dash between the mouth line and the lower lip, just right
   of centre. Make the lower lip slightly narrower (about 5%) with a darker upper edge.

### Neck 6
1. Replace the U crescent under the chin with the master's cast shadow: a dark V on the upper neck
   that follows the pointed chin, fading down.
2. Neck lines: ours are two long hard black diagonals that never meet. Make them thinner, brown
   rather than black, shorter, and converging to a V at the throat notch, then add the small dark
   jugular notch shadow at the centre above the collar.
3. Neck sides: ours are straight parallel posts down to the collar. Curve them slightly inward
   under the jaw and flare them into the trapezius above the collar.

### Collar 7
1. The collar top corners form small pointed horns where they meet the shoulders. Make the inner
   and outer edges one smooth round U, as in the master.
2. Band thickness: even thickness all round (master about 35 px at the sides, about 30 px at the
   bottom). Ours is thin at the top sides and thick at the bottom.
3. Remove the thick dark gold stroke on the outer edge; use a thin dark outline.

### Shoulders 6.5
1. Remove the angular step where the shoulder line leaves the collar (a flat ledge then a corner
   at about x 235 and x 815). The master slopes smoothly and gently from the collar out to the
   frame edge.
2. Add 3 to 4 soft lighter fold strokes on the navy shirt near the shoulders and chest, as in the
   master. Ours is a flat dark fill.
3. Thin the shirt silhouette outline. In the side view a black arc runs across the shirt at the
   bottom (the arm or sleeve outline showing through): hide it.

### Skin colour and shading 7
1. Hue is slightly too orange-peach and fully flat. Shift toward the master's warmer tan, and add
   the hair cast shadow on the forehead under the bangs.
2. Replace the hard jaw and cheek bands with one soft side shade; keep shadow shapes few and soft.

### Line art 6.5
1. Outer outlines (jaw, chin, ears, shirt) are too heavy and uniform black. Cut them to about 60%
   width, vary weight (thicker in the jaw corners and chin underside, thin over the cheek), and
   use dark brown for inner skin lines (neck, collarbones, ear folds).
2. Remove double lines where two meshes meet (face edge through the ears, collar edges).

### Hair 4 (PARKED)
For the record only: ours is spiky clumps flaring sideways with a tall crown and a ponytail-like
mass at the back in the side view. The master is a rounded mop with many thin long spikes and
long side locks running down past the ears to the jaw. The side locks, missing in ours, are a big
part of why the lower face looks wider.

### Same boy: front 7, 3/4 6, side 5
1. 3/4: the nose almost vanishes (a small line, no shadow wedge). Keep the shadow wedge and a
   visible tip in 3/4. The jaw band reads as a beard patch here: remove it. The ear bullseye is
   the eye-catcher: fix it with the ear rebuild.
2. Side: the profile is nearly flat from brow to chin. Bring the nose forward (clear anime tip
   point), set the mouth back a little under it, and give the chin the forward point that matches
   the front V. Neck is too thick and long in profile: thin it about 15% and shorten it.
3. 3/4 far eye: the gold eye is a thin sliver clipped by the cheek. Let a little more of it show
   (rotate the eye shell or pull the far cheek line in) so the gold eye, his signature, stays
   readable.
