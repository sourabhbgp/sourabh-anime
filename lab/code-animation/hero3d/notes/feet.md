# Feet and slippers (feet agent, 2026-11-04)

Files: `src/parts/body/foot.js` (bare foot, setFootPose, footAnkleHeight), `src/parts/body/slipper.js` (sole, strap, post),
`src/parts/body/foot/shape.js` (shared numbers, zLoft, ink), `src/parts/body/foot/debug.js` (debug poses).
`src/parts/body/shoe.js` is now a one-line shim (`buildFootL as buildShoeL`), so body.js needed no edit; rename the import when the legs work is done.
spec.js: added `COLORS.slipperSole`, `COLORS.slipperStrap`. `COLORS.shoe` and `COLORS.sole` are now unused.
main.js: four VIEWS lines, `feettop`, `feetfront`, `feetside`, `feetback`.

Reference: `public/ref/model-sheet-v3.png`, its `sheet-*.png` crops and `train-*.png` only. White sole, navy edge line, navy thong strap.

Best shots: `shots/feet1-sheet.png` (top, front, side, back; rest views; flex, toe off, heel strike, stride), `shots/feet1-legsback_foot_swing.png`.

## How the animation code calls it
```js
import { setFootPose, footAnkleHeight } from './parts/body/foot.js';
const foot = hero.getObjectByName('footL'); // or 'footR'; the same call works on both
setFootPose(foot, { roll, toe, lag });      // every frame; missing values mean 0
const { height, contactZ } = footAnkleHeight({ roll, toe, lag }); // pure maths, no scene
```
- `roll` radians about the ankle: + heel up, toes down (push off). - toes up (heel strike).
- `toe` radians at the ball: + toes bend up.
- `lag` 0..1: the sole behind the strap plugs hangs away from the heel, 0.26 rad at 1. Off at rest.
- `height`: how high the ankle must be for the lowest point of the sole to touch y = 0. `contactZ`: that point, forward of the ankle along the foot.
- Stateless and seek safe: it rebuilds from the rest arrays, and never reads the current pose.
- The `footL`/`footR` Group is never written. It stays free for the leg or an IK solve; roll goes on the inner `footRollL`.
- A walk cycle: heel strike roll -0.38; flat roll 0; push off roll 0.8 toe 0.8 lag 1; swing roll 0.5 toe 0.05 lag 1, lag easing to 0 before the next strike.
  Keep `lag` above 0 only while the heel is off the ground.

## Joints
```
footL (body.js, leveled, free)
  footAimL (static turn-out, TURN_OUT 0.14 rad: one constant in foot.js; sheet v3's front view is nearer parallel, set it lower if the judge prefers)
    footRollL (roll)
      footSkinL, footPrintL                    bent on the CPU where they cross the ball
      slipperL: slipperSoleL, slipperBaseL (bent by toe and lag), slipperStrapL (bent by toe)
      toesL (at the ball, turns by toe): bigToeL, toe2L..toe5L, toeLinesL (prints, grooves, nails), slipperPostL
```
Frame: origin at the ankle, +Z toes, +Y up, ground at y = -0.08. Left foot: +X outer, -X inner, so the big toe is on -X. mirrorTree makes the right foot.

## Build notes
- Bend, not two rigid halves: skin, sole and strap are single meshes, so the ink is one line through the ball. Soft zone z 0.10 to 0.143 about the ball;
  in front of it the mesh turns exactly like `toesL`, so toes and post stay attached. All moves are rotations about local X, which mirrorTree leaves unchanged.
- Rest arrays live in a WeakMap keyed by geometry, not userData: `geometry.clone` shares userData, so L and R would overwrite each other.
- Do not call setFootPose before mirrorTree runs; the mirror must clone the rest shape. Debug poses wait for a microtask for this reason.
- Strap: two ribbons laid on the skin with a ray walk around the foot axis, so they stay on the surface. Both arms are at the same height at the apex, so their shells merge
  with no line across the join. The arms land at z 0.012 to 0.02, about 31% forward from the heel, as on the sheet. The lag pivot sits there too, so the strap holds still while the sole drops.
- Sole: rim of constant rounded profile round the outline, top and bottom zipped across in z steps. A pole at the toe end left a seam on the rim.
- Sole cel threshold 0.6 puts the top in the lit tone and the rim in the cool shadow tone.
- A shell cannot draw where skin meets rubber, because that edge is not a silhouette. `footPrintL` and the toe prints are dark plates on the sole, a little wider than the contact, so only a thin line shows.
  They bend with the skin, not with lag, so a hanging sole shows clean rubber.
- SINK 0.012: the skin runs into the rubber. A tangent crossing gave a jagged contact line and a wide dark undercut.
- `aInk` is a per-vertex ink weight: it fades the skin's shell at the toe bases and at the ankle stub, and the strap's shell where it enters the rubber.
- Ankle stub: skin half width 0.0285 up to local y about 0.034, buried in the shin end. Ankle bones and their lines belong to legs.js (world y 0.094 and 0.104); the foot has none, or there are two sets.

## Debug
`?foot=flex|toeoff|heelstrike|swing|stride` (the last four solve the leg with a small two-bone IK; stride poses both legs). `&footonly=1` hides all but the feet; needs a `foot` value, e.g. `?view=feettop&foot=rest&footonly=1`.

## Checked
Rest, ground and pose checks were run on the page (not by eye): the navy base of both slippers has its lowest vertex at y = 0.0000 at rest (white layer starts at 0.0024); skin lowest 0.0035; foot length 0.26 m (heel -0.0665 to big toe 0.194 in the foot frame);
after `setFootPose` to two other poses and back to rest, every bent mesh returned with a maximum difference of 0 and the roll quaternion was identity.
`footAnkleHeight`: rest 0.080, push off (0.8, 0.8, 1) 0.148, heel strike (-0.38) 0.104. It samples seven points along the sole centre line, so it ignores the rim width.
Toes: 5 on each foot from the top (`feet1-feettop_foot_rest_footonly_1.png`) and front, big toe on the inside on both. From the outer side 4 tips show, the big toe is behind them. From the back none show, as expected.
Lowest sole point in the solved debug poses: push off -0.0012 m, heel strike +0.0019 m, swing +0.103 m (lifted on purpose). So footAnkleHeight is good to about 2 mm.
Page errors: only the old 404.

Measured on `sheet-side.png` (v3), against sole length: thickness 7.6% (ours 6.9%), strap width about 6% (ours 6.3%), side anchor 29% from the heel (ours about 31%, moved from 38% after this scan).

## What is weak
1. Side view at close-up: the cel shadow has a hook under the ankle and a wavy upper edge along the low side of the foot. Gone at phone size, plain at 2x. It stayed after the foot's own ankle bumps were removed, so it is the cel edge where the shin shadow runs into the foot; not fixed.
2. The outer strap arm comes very close to the sole's edge in the top view. Inside it, but tight.
3. Strap and sole in the flex and lag poses were judged at full size on still frames only, never in motion. The lag angle (0.26 rad) is a guess until a walk plays.
4. The underside of the sole is plain navy, no tread. Seen when the foot swings (`legsback&foot=swing`); the sheet does not show the underside.
5. Toes are one rigid piece each and all bend together at the ball: no separate toe curl.
6. Front view: the shin's cel shadow stops in a small step where the foot starts (the two meshes do not share a shadow edge). No ledge or second ink line at the outline.
7. No contact line at the very back of the heel in the back view: small white slivers beside the heel.
