# Lead model sheet v2 (TV-anime cel rules)

Our own original lead (Sourabh). Built from S1-03. The code reads the numbers in `model.json`.
The picture is `model_sheet.png`. The test frame drawn from it is in `../out/F/`.

## How a frame is drawn
1. Trace only the SHAPES from the key drawing: silhouette, hair locks, face features, eye opening.
2. Every colour, shadow, shine, eye fill and line weight then comes from this sheet, not from the
   source pixels.

## Light
- Key light from the upper left, warm.
- Rim light: thin, on the lit side only. Never a glow or halo.
- Grade: warm upper left to cool lower right (`light.grade`).

## Palette
Exact hex values are in `model.json` under `palette`. Each region has a base, one shadow and, where
needed, a highlight or shine. Lines are tinted by region: dark brown on skin, near-black on hair,
navy-black on the shirt, dark brown on the collar.

## Lines
- Silhouette 2.6 to 4.0, inner 1.0 to 2.2, detail 0.6 to 1.2, hair strands 0.6 to 1.4 (radius at 3x).
- The hair silhouette is 1.8 on the lit side and 3.2 on the shadow side.
- Both ends taper over about 15 px. Strokes under 20 px are dropped.

## Hair
- Near-black base, darker shadow, grey shine. Never blue.
- Shadow: the underside of each lock, plus a 4 px band under the fringe.
- Shine (v2): five separate short shapes on the head circle (`shine_band.segments`, angles in
  degrees). Each has a smooth top edge, a zig-zag lower edge and pointed ends. They are widest at
  the crown and stop before the sides. There are also three thin strand highlights. All are set relative to the head circle, so they move with the
  head and keep the same shape in every frame.
- Locks: crown, left sweep, left side tips, the right spikes at the top right, the right side over
  the hand, three fringe locks over the eyes, and the nape. Keep the spiky tips sharp.

## Eyes
- The opening is the shape between the lash centre line and the lower lid line. Every white, iris
  and catchlight fill is clipped to it, so nothing bleeds outside the eye.
- Upper lash: a thick tapered stroke, heaviest toward the outer end (`eye.design.*.lash_r`).
- Iris: a designed ellipse (`eye.design.*.iris`, centre and radii in source px), cut by the lid.
- Near eye: three hard steps from dark at the top to gold at the bottom, split at 40 and 70
  percent of the iris height. Far eye: one dark iris tone with one catchlight.
- Pupil: an ellipse at the iris centre.
- Catchlights: two, placed relative to the iris centre and radius (upper left large, lower right
  small).
- Lid crease: a thin line 2.6 px above the lash. Lower lash: a short brown hint.
- Closed eye: skin over the whole opening and one tapered, gently downward lash curve.
- Brows: one tapered stroke on the traced centre line, partly behind the fringe.

## Skin
One shadow tone. It goes under the fringe, on the neck under the chin, inside the ear, at the arm
crease and under the sleeves. No blush.

## Shirt and shorts
- Shirt: navy base plus one shadow, at most 6 shadow masses and 3 fold lines. The collar shadow
  sits on the inner half of the band.
- Shorts: #333336 base. The shadow covers at most 35 percent, in at most 4 masses. A grey
  stripe sits on the outer side seam, inset 3.3 source px so the outline does not cover it.
