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
