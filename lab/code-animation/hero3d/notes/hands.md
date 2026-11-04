# Hands (hands agent, 2026-11-04)

Files: `src/parts/body/hand.js` (geometry, setHandPose), `src/parts/body/hand/poses.js` (pose table),
`hand/sheet.mjs` + `hand/sheet.py` (contact sheet), `hand/zoom.py` (full resolution crops).
main.js: only two new VIEWS lines, `handL` and `handR`.

Best shots: `shots/hand-sheet.png` (7 poses, both hands, palm and back), `shots/hand-sheet-sides.png` (thumb side and
pinky side), `shots/hand-blend.png` (fist closing), `shots/hand-phone.png` (phone size on the figure), `shots/hand-<pose>-<L|R>-<view>.png` (1080x1920 close-ups).

## How the animation code calls it
```js
import { setHandPose, blendHandPoses, HAND_POSE_NAMES } from './parts/body/hand.js';
const hand = hero.getObjectByName('handR');   // or 'handL'; the same call works on both
setHandPose(hand, 'fist', 0.6);               // 60% from relaxed to fist
setHandPose(hand, 'open', t, 'fist');         // fist to open, t 0..1
blendHandPoses(hand, { point: 0.7, fist: 0.3 }); // any mix; a total under 1 is topped up with relaxed
```
- Call it per frame with an eased amount. It is stateless and does not read the current pose, so it is seek safe
  (fits the deterministic player).
- It sets only the finger bone quaternions (and shows or hides the fill pieces). The `handL`/`handR` Group is free: rotate it for the wrist.
- Wrist twist (turning the palm toward or away): rotate the whole `forearmL`/`forearmR` about its local Y, not the hand
  Group. The wrist is a flat oval, so a twist on the hand alone makes a step at the wrist. Right side uses the opposite sign.
- Poses: relaxed (rest), open, fist, point, thumbsUp, grip, holdCup. Add a pose = one more row in `HAND_POSES`.

## Frame and signs
- Hand frame (left): origin at the wrist, -Y to the fingers, +X back of the hand, -X palm, +Z thumb side.
- Finger row `[spread, curl1, curl2, curl3]`: spread about X (+ toward the pinky), curl about local Z (stored positive,
  applied negative). Thumb: `dir` = where the base bone points in the hand frame, `roll`, `flex` about local X (+ across the palm).
- Tables are for the LEFT hand only. Right hand = same quaternion mirrored `(x, -y, -z, w)`, as mirrorTree does.
  Nothing is stored in userData, because mirrorTree does not mirror it.

## Thumb side (do not "fix" this)
Chirality was checked on the sheets and on `?pose=wave&hands=open` (palm to camera, left hand, thumb picture-left).
The rule "back of the RIGHT hand to camera = thumb picture-LEFT" holds with FINGERS UP. On a hanging hand (all sheets:
fingers down) the same back view has the thumb picture-RIGHT. That is the same hand turned 180 degrees in the picture, not a bug.
Fingers up: right back = left, right palm = right, left back = right, left palm = left.

## Build notes
- Each bone is a rigid tapered capsule with true round caps centred on its joints (circular in the bend plane), so a bend
  never opens a gap. No skinning.
- Own ink material in hand.js (same shell code, exported from toon.js) with underside boost 0.12 instead of 0.75. Full boost
  gave notches at every joint and a heavy black line under a hanging hand. Width `LW` 0.0017.
- Skin: `sideShade: 0` (it also keeps a hand near the neck out of the neck shade region in toon.js), threshold -0.12.
- Palm back thins near the knuckles so the finger caps form the knuckles and the palm edge does not draw a line across the fingers.
- Lines inside the hand are `COLORS.lineSkin`: thumb crease and one line across the palm, a joint mark on each bone, small knuckle marks.
- Fill pieces: rigid slim fingers leave a hole inside a closed hand. `<finger>FillL` (on each `<finger>1L`) is plain skin, no ink. It
  grows continuously out of the bone as the middle joint closes from 1.0 to 1.85 rad, so no pop in a fist close. `pocketFillL`
  (on the hand) appears from 1.7 to 1.88 rad. Mid close (fist 0.6 to 0.8) they show as a small inkless mound at the inner bend.
- `thumbLast` poses (fist, point): the thumb's weight is w^3, so fingers close first and the thumb folds over them, and it
  leaves first on the way out. Without this the thumb passes through the fingers around amount 0.8.
- `wristCapL` stays in the tree; body.js hides it now (forearm runs into the palm). Keep the name.
- Size: wrist to middle fingertip about 0.18 m, face (chin to hairline) about 0.19 m.

- Right hand trap: fills are moved by every pose, and mirrorTree clones the moved state, so the base offset lives in
  `fill.userData.x` (left value) and blendHandPoses flips its sign for R. Reading the live position put the right fills on the bone.

## Round 2 (judge w3: hands 7.5, wrists 7.5)
- Fist: finger curls now fan (index 1.22 to pinky 1.58 at the knuckle, middle joints 2.0 to 1.8), and the first two bones have a bowed back
  (`arch`), so the thumb side edge is a curve with stepped fingers, not a stack of cards. `pocketFillL` is now an inked pad that closes
  the gap beside the folded thumb; it shows only with the thumb folded in (fist, point), not in thumbsUp.
- thumbsUp: the thumb leans toward the palm side and bends back, so it has length from the thumb side, not a round stub.
- `thumbWebL` (on `thumb1L`): small inked skin piece that rounds the V between thumb and palm in open; it reads as thumb muscle elsewhere.
- Wrist ink: palm, wrist cap and thumb base shells start at 2x hand ink at the wrist and fade to hand ink by 3 cm (`handInk`, `WRIST_INK`).
  Waist frame, picture-left/right run in px: y1670 6/6, y1680 8/7, y1690 6/6, y1700 5/4, y1710 4/4, y1720 3/3. The peak at 1680 is the
  forearm's own shell at its end cap (body.js), hand side cannot lower it.

## Debug
- `?hands=<pose>` poses both hands in any view. `?handview=palm|back|thumb|pinky` turns both forearms.
  Close-ups: `SNAP_PREFIX=hand- node tools/snap.mjs 'handL&hands=fist&handview=palm'`.
- Whole sheet in one Chrome: `node src/parts/body/hand/sheet.mjs [--poses fist@0.5,open] [--views palm,back,thumb,pinky] [--sides L,R]`.
  `?handlab=1` is its hook (`window.__handLab(pose, view, amount)`); it hides everything but the forearms.
  Both debug params reach outside hand.js at run time only: `?handview` rotates the forearm Groups, `?handlab` hides meshes.
- Crops: `python3 src/parts/body/hand/zoom.py shots out.png fist-L-palm:150,500,800,1300 ...`.

## Checked
All 7 poses, both hands, four sides, at full resolution (about 6000 px per metre, more than 3x the waist view). Five digits
counted in every pose. Fist blend at 0.5 to 0.9 (left, three sides) and 0.7, 0.85, 0.95 (both hands, palm and thumb). On the figure: wave, fist, thumbsUp and rest at phone size.
Page errors: only the old 404 that was there before this work.

## What is weak
0. While a fist closes (amount about 0.5 to 0.9) the thumb and pinky side views show an open gap inside the fingers and a small
   inkless mound at the inner bend (`shots/hand-blend.png`). No pop and no see-through at 0.7 and up, but use these frames in
   motion only: hold a fist at 0 or 1.
1. Fist from the thumb side (what the front camera sees with the arm hanging): rounder after round 2, still a compact block with few
   finger lines. Turn the forearm a little for fist shots.
2. Tiny ink ticks at the outer corner of bent joints (holdCup, grip side views). About 5 px at close-up, invisible at waist size.
3. Small cel shadow flecks at the finger webs and a scalloped shadow along the knuckles on the back of a curled hand (grip is the
   busiest). Close-up only; on a fist it reads as knuckle shading.
4. holdCup and grip were shaped by eye with no prop; fit them to the real cup or the other hand when those exist.
