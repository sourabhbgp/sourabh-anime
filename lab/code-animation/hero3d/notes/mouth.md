# Mouth (round 3: match the master)

File: `src/parts/head/mouth.js` only. Nothing shared changed.

## Method
- `match` view vs `brand/characters/lead/master-face-phase2.png`: same box (master px 250..390 x 350..440) cropped
  from both, 4x, stacked (`shots/mouth3-cmp2.png`, top = master, bottom = ours).
- Master line measured column by column (dark core, threshold 90): ends x 270..368, left end y 380, low middle
  y 383 (x 290..310), right side rising to y 375 at x 367. Core about 2 px, lighter in the middle.
- Lower lip shadow sampled: about #ac6943 (= our SKIN_SH), x 305..335, y 398..407, flat top, round bottom.

## How it is built now
- All shapes are in MASTER PIXELS from the mouth origin O = master (320, 381); 1 px = `matchFrame().mPerPx`
  (about 0.69 mm). Canvas 576x320 (4 canvas px per master px, square pixels). Patch 144x80 master px, centred
  8 px below the line so open mouths have room.
- Neutral: the master curve as Catmull-Rom knots (`MASTER_LINE`), drawn as one filled tapered ink ribbon
  (thicker toward the ends, thinner middle, round caps) plus the half-moon lower lip shadow. Our line now sits
  within about 0.5 px of the master along its length; ends within 1 to 2 px. (Before: 5 px too high, flatter,
  uniform 3.5 px stroke, lip shadow too thin.)
- Cells (`MOUTH_CELLS`, VRM names) have a `kind`:
  - `line` (neutral, relaxed, sad, angry): w, bend, master blend, lip, thickness, flat (straight with dropped ends).
  - `open` (aa, ih, ee, happy): superellipse lower edge (sq 0 lens .. 1 boxy), strong upper lip ink, one plain
    white upper teeth band, tongue ellipse at the bottom, thin rim. Dark interior #3b1513, tongue #a8473d.
  - `oval` (ou, oh, surprised): ellipse hanging from the line, heavier upper arc, teeth and tongue optional.
- Visemes, 6 distinct silhouettes: closed line, aa tall rounded box, ih small slit with teeth, ee wide flat grin
  with teeth band, ou small dark circle, oh tall oval with teeth and tongue. All read at 360x640
  (`shots/mouth3-strip-phone.png`).
- Happy: symmetric open D smile (curved upper lip, round deep bottom, small teeth band, tongue): a warm laugh,
  no smirk. Sad = soft arch, angry = short straight thick line with dropped ends (they were near identical).

## Round 4 (judge r3: mouth 8)
- Line weight follows the master's measured darkness per column (`masterWeight(u)`): full body (about 2 px),
  thin but unbroken middle, a thin stretch just inside each end, small bulbous ends, the right end a little
  heavier with a slightly steeper hook (last knot 49.5, -7.0). Asymmetry kept modest (no smirk).
- Lip highlight: tiny light dash #efb07f at master x 326..332, y 388 (neutral cell only).
- Lower lip shadow 5% narrower (half width 15 -> 14.2) with a darker top edge #7e432a.
- View cheat (mouth mesh `onBeforeRender`, stateless, redraws only when the view changes; head.js untouched):
  - 3/4: the far half shortens (to 0.7 by 50 deg yaw), so the far end no longer runs into the cheek outline.
  - Side: the near half stretches (VIEW.side 0..1 over 50..80 deg yaw), so the profile shows a short line back
    from the lips with the small upturn at its back end, instead of a tick. Per cell: line x1.4; open mouths up to
    x2.4; ovals reach at least 34 px (aa, happy, oh read as a small open wedge in profile). All capped at 66 of
    the patch's 72 px half width (more clips). Ellipses are polylines (`ellPath`) so they warp too.
  - `mouth.userData.yawCheat` exposes { sign, far, near, side }.
- ou in profile is only a small dark notch at the lips: a real pucker needs lip geometry (face structure).
- Chin moved forward by the face agent: the mouth still lands under the nose in 3/4 and side (checked).

## API (Phase 2)
- `mouth.userData.set(cell)`: a cell with `kind` REPLACES the shape (no stale keys). Old `{ smile, open, width,
  round }` still works (mapped by `legacy()`); neutral-like values give the master line.
- `mouth.userData.cells` = MOUTH_CELLS. expressions.js unchanged (it passes MOUTH_CELLS[name]).

## Weak / open
- Master neutral is asymmetric (right corner higher): matched as is. If it reads as a smirk in motion, blend
  `master` toward 0.6 with a small symmetric bend.
- Side view: the line is a short tick near the profile; fine for now, Phase 2 may want a profile mouth cell.
- No half-open in-between cells; anime lip sync swaps binary shapes on 2s, enough for stills.
- Left out on purpose (painterly): the master's tiny highlight under the line, the darker top edge of the lip
  shadow, the faded gap in the middle of the line (ours is only thinner there).

Shots: `shots/mouth3-cmp2.png` (match), `shots/mouth3-strip.png`, `shots/mouth3-strip-phone.png`,
`shots/mouth3-zoom.png` (aa ee happy oh at 2x), `shots/mouth3-angles.png` (3/4 neutral, 3/4 aa, side).
