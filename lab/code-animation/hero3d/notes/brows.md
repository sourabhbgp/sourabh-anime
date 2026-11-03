# Brows (round 3: match the master)

File: `src/parts/head/brows.js` (only file owned). head.js calls `buildBrow(side)`; expressions.js sets
`position.y` (lift) then `userData.set({ bend })`.

## What was done
- The brow outline is TRACED from the master (`brand/characters/lead/master-face-phase2.png`) in master pixels
  relative to that side's iris centre (dx outward, dy up). One master px = `2*FACE.eyeX / (REF.eyeBrown.x -
  REF.eyeGold.x)` metres, the same scale the `match` view uses, so the brow lands where the master's does.
- Brown-eye brow (picture right) measured column by column against the master: top edge, thickness and length
  now match within about 1 px of 623 (thick 12-13 px in the middle, 7 at the inner wedge, tapering to a rounded
  tip; inner end low at 37 px above the iris, peak flat at 59 px over the outer third, short downward taper).
- Gold-eye brow (picture left): the master's is a little lower, flatter and thinner. Done as a per-side reshape
  (`SIDE.R`: drop 3.5 px inner / 6.5 px outer, thickness x0.85, inner end trimmed 3 px). The fringe strand that
  crosses it in the master is the hair agent's job (it already crosses in our render).
- Expressions (drawn into the texture, `outline()`):
  - angry (bend < 0): inner end down along a straight slant and a touch inward. Reads as a frown.
  - sad (bend > 0): inner end up past the outer one (the brow tilts the other way), tail drops a little.
  - small positive bends (happy 0.2) scale by bend^1.6, so happy stays near neutral and never reads worried.
  - surprise / any lift above 2 mm: `arch` bows the middle up (automatic from the lift, or pass `{ arch }`).
- Lift is drawn INTO the texture, not done by moving the mesh. Moving the conformed patch up made it sink into
  the brow ridge and the skin clipped the brow's lower edge (ragged notch at the inner end in `?expr=surprised`).
  So `set()` reads `position.y` as the lift and resets it to 0. `set({ lift })` (metres) also works.

## Shots
`SNAP_PREFIX=brows3- node tools/snap.mjs match face faceq34 faceside "face&expr=angry" "face&expr=sad"
"face&expr=surprised"` -> `shots/brows3-*.png`.

## Weak / open
- Colour: brows use the shared INK (very dark brown); the master's brows are pure black like its hair. A shared
  call (spec/COLORS), not changed here.
- Profile: the patch is projected along Z, so in the side view the brow is a short foreshortened wedge. Fine
  for now (hair covers most of it); a side patch like the eyes' would give a cleaner profile brow.
- Sad is moderate (eye shape carries most of it); bend values come from expressions.js EMO table.

- Gold-side reshape is a JUDGMENT CALL: the master hides most of that brow under the fringe, so the drop and
  thinning are estimated from the visible part. If it reads quizzical in gold-forward views, halve or zero `SIDE.R`.
- brows.js imports `REF` from refAlign.js for the px-to-metre scale: re-measured eye landmarks move the brows too.

## Phase 2
- Animate the brow by calling `userData.set({ bend, lift, arch })` (each call redraws a 512x360 canvas;
  cheap, but throttle to twos like the mouth). Do NOT animate `position.y` without calling set(): the mesh is
  reset to 0 and the lift lives in the drawing.

## Round 4 (judge-r3: left 8, right 8.5)
- Colour: brows now `#070707` (the master's brows sample #040405 to #080908), darker than the shared line ink.
- Both: inner head blunt (short near-vertical end INNER_TOP -> INNER_BOT), body about 20 to 25% thicker than the
  trace (thickness scaled about a traced centre line, fading to 1 over the tail so only the tail tapers), tail
  bent down 2.5 px.
- Gold side (picture left): outer end pulled in 19 master px (about 33 px in the 1080 frame), same arch as the
  brown brow now (drop only 3 to 3.5 px, thickness 1.12). Expressions, 3/4 and side rechecked (`shots/brows4-*`).

## Round 5 (judge-r4: left 6.5, right 7, "stern bars")
- Round 4's extra thickness and square inner end were a mistake: reverted to the traced thickness (`thick` 1, gold
  0.92). Kept the near-black colour and the gold-side outer trim. Inner end rounded with a small point at the
  bottom; tail drop 1.5 px.
- Measured thickness of the master's right brow is 12 to 13 px of 623 (about 21 to 22 px in the 1080 frame), not
  the 15 to 18 px judge-r4 quotes. We follow the measurement; the column profile matches within 1 px.

## Round 6 (judge-r5: left 8.5, right 9)
- Inner end on both brows is now a slanted point, rescanned from the master at the 1080 frame (right brow x 585 to
  x 618 within 1 px).
- Gold side, outer visible part: the thin reading at x 400 came from the compressed tail, and that part also sat
  about 10 px too high. `outerFat` 0.3 and `outerLow` 6 keep it full and nearly flat up to the strand. x 400 is now
  top 403, thick 18 (master 402, 20). x 465 to x 475 unchanged.
