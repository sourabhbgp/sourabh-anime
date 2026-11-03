# Eyes (round 3: match the master)

Files: `src/parts/head/eyes.js` (all canvas drawing, placement, profile swap). `eyeShader.js` untouched
(experimental, `?eyes=shader` only, not on this round's path).

## Method
- `match` view (ortho, framed like `public/ref/master.png`, eye centres aligned by `refAlign.js`) resized to 623 px,
  then the same pixel box cropped from both and compared at 6x. White-pixel bounds per eye measured to keep the
  opening honest (script idea: count pixels with r,g,b > 225 per column inside each eye box).
- Master pixels sampled for the iris palette (values below).
- Measured opening after this round (623 px scale): gold white x 215-274, y 268-300 (master 214-275, 268-302);
  brown x 358-417, y 266-300 (master 357-420, 264-298). The size was already right; the 3/10 came from drawing.

## What changed
- Shape (`eyeShape`): flat heavy top (control points at -0.67 h), flat bottom, outer corner a little higher than
  the inner corner. Units: w = 48 mm eye width, h = 28.5 mm, origin = iris centre.
- Iris: radius 0.285 w, hard two-band fill sampled from the master. Gold: upper #7a3c02/#9a5204, lower
  #f7c21e/#fde050, edge #e39b0c. Brown: upper #21110b/#2e1912, lower #5e3829/#6f4433. 9 light radial wedges in the
  lower half, hard near-black rim, black pupil 0.42 R a little above centre. Old soft gradient and the translucent
  bottom crescent are gone.
- Highlights per eye (`HIGHLIGHTS`, picture space, not mirrored): gold = big spot upper-left of the pupil + small
  one left of it; brown = big spot right above the pupil under the lash + faint warm small one upper-left.
  Highlights are clipped to the eye opening.
- Whites: pure white with a thin grey band (#c9c7cc) under the lash instead of the big lavender ellipse.
- Upper lash: one wedge, about 3.7 mm over the outer third, thin at the inner corner, pointed flick up and out
  past the white (was flicking down). Small tear-duct tick at the inner corner.
- Lower lid: thin ink line the whole width (was outer half only) plus a soft skin-shadow under it, clipped to
  outside the eye so it never tints the white.
- Lid crease: soft skin-shadow stroke above the lash (master has it); fades out below open 0.95 and is gone at
  0.7 so half-closed eyes do not get a floating line.
- Profile (side) eye: same character: narrow opening, nearly straight heavy lid sloping back, thick lash with the
  flick up and back, same two-band iris, lower line to the corner.

## Fixes found on the way
- Blink: closed lid used to stop 0.07 h above the lower lid (white sliver under the lash); `closedUp` now meets
  the lower lid, so a blink is one clean curved line.
- Blink: a faint dark ring around the closed eye came from texture filtering mixing the skin edge with transparent
  black. Fixed with a skin-coloured `shadowBlur` fringe on the skin stroke. Same trick applies to any decal edge
  that shows a dark halo.
- Pink spots at the eye corners were the lower-lid skin shadow tinting the white; it is now clipped (evenodd) to
  outside the eye opening. (Densifying the patch did not help and was reverted.)

## Still weak
- Master's brown eye sits about 4 px (623 scale, about 3 mm) higher than the gold eye. We stay symmetric (3D
  head; the master likely has a small head tilt). If likeness needs it, shift the L eye up in `buildEye`.
- Master lash is painterly (feathered top edge, ink running down the outer side of the white). Ours is a clean
  vector wedge.
- Iris streaks are regular; master's are fewer, chunkier and uneven.
- In 3/4 the near eye's flick stretches on the curved temple (patch is projected along Z) and reads heavier than
  front on.
- snap.mjs prints a 404 on every view, with or without eye changes (not traced; likely a missing static asset).

## Phase 2
- API unchanged: `eye.userData.set({ open, gazeX, gazeY })`. Tested: `?expr=blinkLeft`, `blinkRight`, `happy`,
  `lookLeft`, `lookUp`. At lookUp the highlights tuck partly under the lash (fine, but a gaze-aware highlight
  offset would read cleaner).
- The front-to-profile swap at 60 deg is not tested between faceq34 and faceside (no snap view there).

# Round 4 (judge-r3: both eyes 7.5, same-boy 3/4 at 6)
- Removed both flat brown bars: the under-eye skin-shadow band is gone; the soft crease band is now one thin dark
  line (#5a2e1c, 1 mm) hugging the lash over the outer two thirds.
- Lower lid open: thin line from the outer corner that fades to transparent before the inner corner (gradient
  stroke). The tear-duct tick is gone, so the inner corner is open, as in the master.
- Iris raised (centre -0.035 h) so the lash covers the top 10 to 15%. Highlights moved down to stay visible.
- Brown iris radius 0.305 w (7% bigger than gold's 0.285). Iris look per eye in `IRIS_LOOK` (incl. radius).
- Gold deeper amber (#7c3500 top, #eea414/#f7bd22 below); brown darker, warmer. Flecks jittered in angle, width,
  length and strength (fixed pseudo-random), softer alpha.
- Outer lash wedge 20% heavier (tOut 0.16 h). Three short tapered lash strokes rise off the lash at the inner upper
  corner (sampled on the lid curve, hidden below open 0.5).
- 3/4 far eye: `updateEyeForCamera` sets `far` (0 front .. 1 at 40 deg round to the other side, quantized to 0.05
  so the canvas only redraws on change). The far eye is drawn squeezed 22% and shifted 0.3 eye widths toward the
  nose (`FAR_EYE`, `applyFar`), so the whole gold eye sits inside the face in faceq34. A polygon-offset depth pull
  was tried first and did not help (the eye is cut by the silhouette, not hidden behind geometry).
- Still blocking the 3/4 gold eye: a hair fringe strand crosses its middle in faceq34 (hair is parked; the brief
  says hair never covers the gold eye).

# Round 5 (judge-r4: gold 8, brown 8.5)
- Inner-corner lashes: short wedges with a wide base sunk into the lash along the lid curve, uneven sizes.
- Lower line fades from about 45% to 80% of the eye width. The false dark line left along the gold eye's inner third
  was probably texture filtering on the white's edge (white into transparent black), not the stroke; a skin-coloured
  soft fringe under the white removed it.
- Upper lid flattened over the iris (control points -0.45/-0.63 and 0.4/-0.62), so the lash cuts the iris top with a
  visibly straight edge. The arch used to follow the iris curve, so it looked fully round even though about 10%
  was already covered. Highlights moved down again so the lid does not clip them.

# Round 6 (judge-r5, pixel scans: gold 8.5, brown 8)
- Upper lash rebuilt as a band offset from the lid curve (`thick(t)`), about 13 px in the 1080 match frame over the
  outer half, ending in a sharp point; the wing leaves the lid at t = 0.2 and a thin ink line carries on to the corner.
  Scans, master vs ours: x 700: 12/13, x 715: 13/15, x 730: 13/9, gold x 455: 17/18. (The round 4 "20% thicker" is undone.)
- Inner lashes: small uneven barbs on the band's top edge, swept along the lid toward the inner corner.
- Gold lower band brighter (#f8bd14, #fdd42c), close to the master's sampled #fbd32e.
- Wing tip folds in as the eye closes (it left a hairline sliver when closed) and is 0.1 w shorter on the near eye in
  3/4 (`near`, same quantized redraw as `far`), where the patch stretches round the temple.
