---
name: hair-wind
description: Use when a character's hair should move in wind or a breeze in a scene built from still images (anime lead, Mummy, Beta), when hair sway looks like two layers swapping, zigzags, swings back and forth, is invisible at viewing size, or when choosing how strong or from which side the wind blows.
---

# Hair in wind (from a still)

**Goal:** air visibly flowing through the hair the way anime does it, from one approved still, locally and free, so
it can be iterated without limit. Status 2026-10-26: about 75 to 80% (Sourabh). Good starting point, not finished.
Evidence, sources and every version's numbers: `docs/research/hair-wind/README.md`.

## The method (cut-out layer, pinned travelling wave, held drawings)

Reference implementation: `lab/hair-wind-test/wind_v5.py` (built for the platform shot; copy and adapt per shot).

1. **Mask the hair** from the still. Klein helpers (Modal `lab/open-image/klein-modal/klein_gen.py` or local):
   "hair painted green" as a guide and "hair removed" as a plate. No AI-redrawn hair pixel is ever shown.
   Mask = guide region AND dark AND different from the plate, grown into thin strands and the outline ring.
   Expect one per-shot exclusion box (roof/sky edges look like hair).
2. **Fill behind the hair:** outside the head from the original's own background (blurred), the forehead from the
   original's own bright unshadowed skin. Never use plate pixels near the eyes, brows or ears (the plate redraws them).
3. **Two layers:** the fringe (forehead columns, outer edge of one eye to the inner corner of the other) drawn over
   the back hair. One shared layer smears when the fringe moves.
4. **Motion:** roots pinned. Fringe rotates about the hairline in an arc (keeps strand length). Back hair in about
   9 lock sectors. One slow wave starts at the upwind edge and travels across the head; root-to-tip lag makes C and
   S curves. Lean downwind only, never back. Gust eases in and out; hair follows it through a damped spring
   (lags, settles with a slight overshoot). Dust and streaks use the same gust; hair answers 0.15 s after the dust.
5. **Held drawings, not smooth warps:** hold 3 frames in calm, 2 while moving fast; add a drawing early if the tips
   moved more than 7 px (1080 frame). Smooth per-frame warping looks rubbery.

## Wind controls

`--wind-speed breeze|steady|strong|storm|0..1|LOW:HIGH`, `--wind-from right|left|DEGREES`. Speed sets everything:

| On the 1080 frame | breeze | steady | strong | storm |
|---|---|---|---|---|
| Back tip travel, px | 8 | 16 | 30 | 48 |
| Fringe swing, rad | 0.32 | 0.72 | 0.90 | 1.05 |
| Flutter cycle, s | 2.6 | 2.0 | 1.2 | 0.7 |
| Hold moving / calm, frames | 3 / 3 | 2 / 3 | 2 / 2 | 1 / 2 |
| Dust motes / streaks | 60 / 0 | 120 / 6 | 180 / 16 | 260 / 30 |

Breeze moves only tips and loose fringe; storm moves the whole mass (and should move clothes: not built yet).
The fringe should lead: at breeze-to-steady about 34 px fringe vs 23 px back at the peak.

## Checks before Sourabh sees it

- **Calm vs peak at normal size, side by side:** the movement must be obvious. Count changed pixels: about 3,000 of
  2 million read as "nothing is moving"; 30,000 to 40,000 read as wind.
- **Per-drawing tip travel list:** no step over 7 px (v5 max 3.6 px). Big hops read as zigzag.
- **Changed-pixel map:** eyes, nose, mouth, body and background untouched (only hair, dust, lamp, glints).
- **Every drawing at full size:** no double outlines, holes, curls, stretched masses, pale streaks on the skin.

## What failed (do not repeat)

| Tried | Result |
|---|---|
| AI-edited "hair blown left/right" drawings, cycled | each edit is a new hairstyle: read as two hair layers swapping |
| Cycling left, none, right | hair swings against the wind |
| Tip travel 2 to 18 px | invisible at viewing size ("completely static") |
| Back hair moving more than the fringe | wrong; the front should lead |
| Independent random wobble per lock, 3-frame holds with 35 px jumps | zigzag |
| Wan 2.2 image-to-video on Modal, hair only | US$0.66 and 8.5 min per try, little motion; dropped for good (cost blocks iteration) |

## Next improvements (open)

New lock shapes instead of only bending the drawing; sleeves and clothes on the same gust (storm); fringe swing for
wind from above or below; generalise the mask and eye-zone steps so a new shot needs no hand-tuning.

## Verdict on close-ups (Sourabh, 2026-11-16, Thoda Waqt S1 motion v2)

The pinned travelling-wave deformation reads as "a wave going through" on CLOSE elements (hair in close and medium
shots, near leaves, near cloth). Use it only on DISTANT foliage (small background trees, far plants) where the eye
does not study it. Close hair or cloth that must move needs drawn frames (held drawings / in-betweens), not warps.
