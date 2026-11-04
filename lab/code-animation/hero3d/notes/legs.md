# Shorts and legs (legs agent)

Files: `src/parts/body/legs.js` (everything skinned below the waist, poses), `src/parts/body.js` (only the joint chain
hipL > thighL > shinL > footL, the call `buildLowerBody(root, pelvis)` after `mirrorTree`, and `legPose` in
`applyDebugPose`). The old seat, waistband, shorts tubes, thigh, kneecap and shin meshes are gone.

## Reference
Only `public/ref/model-sheet-v3.png` (approved) and `train-*.png` (ChatGPT). `fullbody.png` (local model) and sheets v1, v2 are
not references and none of their numbers remain. v3's head is large, so widths are scaled by our tee hem (sheet 94 px = 0.177 m,
0.00188 m/px), heights by hem to ground (0.535 m = 336 px, 0.00159 m/px), side depths by our tee depth (75 px = 0.118 m).
Its tee hem lands at 0.858, ours is 0.862: the heights agree.

Scans (front, sheet scaled as above), half widths:
| y | shorts outer | shorts inner | | y | leg half width |
|---|---|---|---|---|---|
| 0.84 | 0.179 (under the tee) | | | 0.505 knee | 0.052 |
| 0.75 | 0.173 | crotch at 0.71 | | 0.46 | 0.050 |
| 0.68 | 0.193 | 0.005 | | 0.39 calf | 0.060 |
| 0.62 | 0.198 | 0.010 | | 0.30 | 0.045 |
| 0.57 | 0.201 | 0.013 | | 0.215 | 0.031 |
| 0.55 | 0.190 at the corner | 0.014 | | 0.17 ankle | 0.030 |

Legs use a little less than these (knee 0.047, calf 0.055, ankle 0.028): the sheet is stocky (5.5 heads) and he is slim at
7.5 heads, so a straight copy of the widths makes heavy legs on our long ones. Depths: shorts about 0.21 to 0.23 total, knee
0.104, calf 0.11, ankle 0.066.

## Shorts
One welded surface, two grids (columns round the leg, rows up it). Each grid is a tube that widens upward and overlaps the other;
it is clipped at x = 0. The crotch is where the tubes cross (`shortsTop` solves it per column), so there is no seat piece, no
pole, no arrow, and nothing to tear. Rows are shared heights, clipped columns collapse onto the centre line, zero-area
triangles are dropped. Rim and a dark inner lining close the hem.
- Tones are local (`SHORTS`, `SHORTS_FOLD`, `SHORTS_INK`): spec.js is not touched. `COLORS.shorts` is not used any more.
- Silhouette ridges (`shortsDisp`) move the surface; cel and ink keep the plain normals, like the tee.

## Painted lines
`paintedToon` wraps `toon()` and reads a canvas in the surface's own (angle, height) space. No geometry on the surface: lines
ride the skin exactly and cannot z-fight or sink. Three channels, each with a colour and a fade per side; edges are thresholded
with `fwidth` so they stay hard at any size.
- Shorts: R folds, G hip-flex folds (fade in with the thigh), B thin lines (waistband line at 0.8475, fly, pockets, side seam,
  hem stitch, back patch pockets) and the dark lining band.
- Leg: R knee arcs, calf end, Achilles, ankle bones; G hem shadow on the knee (fades out with the bend); B back-of-knee crease
  and kneecap top edge (fade in with the bend).
- Column wrap of the shorts is the inseam (`TH0 = -180`). A stroke that crosses the wrap smears across the whole canvas.

## Bones and helpers (all added by `buildLowerBody`, driven in a pelvis.updateMatrixWorld wrap)
```
pelvis
  hipL > thighL > kneeHelperL (half the knee bend, z stretched by the mitre factor: front of the knee)
               > kneeBackL (same half bend, no stretch: the crook folds in, normals stay honest)
               > shinL > footL
  hipHelperL (half the thigh swing)
  shortsLegL (thigh rotation; slides up the thigh and narrows when lifted)
  shortsCrotch (rises and moves forward as a thigh lifts, so the cloth between the legs never webs)
```
- Leg skin: bones thigh, kneeHelper, kneeBack, shin. Zone 5 cm in front, 8 cm behind. Outside it both bones are rigid. This keeps the
  anime-motion rule (rigid pieces, no rubber) while having no gap and no cut: only the knee deforms, and it keeps its width.
- Shorts skin: pelvis, hipHelper, shortsLeg, crotch by `shortsWeights`. Tube below 0.69 is rigid on the leg bone, so the hem
  always follows the thigh; the centre line stays on pelvis and crotch.
- A lifted tube hangs: it trails the thigh by 5 percent of the swing, drops 6 mm, rides 7.5 cm up the thigh and narrows 12 percent in depth.
- Everything in the update is a pure function of the pose: no state, so cloth cannot buzz, and a seek gives the same frame.

## How animation drives the legs
- Rotate `hipL/R` (identity at rest) or `thighL/R`, and `shinL/R`; both work, the helpers read them. Knee flex is +X on the
  shin, premultiplied onto its rest quaternion; thigh forward is -X on the hip.
- Never set kneeHelper, kneeBack, hipHelper, shortsLeg or shortsCrotch: they are overwritten each frame.
- Footing: `footL/R` stay at the ankle anchors. Plant the feet in world space and solve hip and knee to them (leg-spec R15, R16).
- Cloth lag, if wanted: add a delta after `s.leg.quaternion` is set in `update`, baked per frame as `clothBake.js` does for the
  sleeves (leg-spec: 1 frame behind). Not added yet: no leg clip exists to bake from.
- The head and hair are not children of the body. `legPose` shifts the whole hero for that reason; a real rig must carry them
  the way src/anim/rig.js does.

## Ankle handover (feet agent)
Leg ends in a round cap at y 0.038, inside the foot. Half widths: y 0.10: 0.030 x 0.033 front / 0.035 back; y 0.07: 0.031 x
0.0355 / 0.037. Ankle bones are bumps on the leg at y 0.094 (outer) and 0.104 (inner).

## Legs cel
Cel and ink read a plain leg: radii averaged over about 14 cm, no bumps (`legPoint(..., plain)`). With the real normals the calf
made a blotchy shadow in the side view.

## Poses
`?pose=step` (leg-spec frame 1), `stepback` (frame 15 left, frame 3 right), `kneeup`, `squat`, `sit`, `relaxed` (feet out a little).
Feet are planted on the rest spots where possible; the whole hero shifts. The floor shadow does not follow (main.js).
Use `side` or `q34` for whole-body checks: legs views crop a raised knee.

## Checked
- Waist views against the shots taken before this work (`legs0-*`): every changed pixel is at or below the tee hem (rows from 1642 in
  the front waist view). Nothing above it changed.
- anim, hands, mocap load with no page errors; cloth table still hits (444 unique poses).

## Still weak
1. The tee is not told about the legs: in kneeup and sit the thigh goes through the tee's front wall. It reads as the shorts
   coming out from under the hem, but the hem does not lift. Fix needs a hem bone in `teeWeights` (rest look unchanged); left alone
   because the tee is finished work. Owner's call.
2. Hem is one rigid ring on the thigh. Fine for walking; in sit the ring stays round where real cloth would slump.
3. Seat in sit from the back: two lobes with a dip at the centre.
4. Stance: the sheet's ankles sit about 2.5 cm wider than our anchors. Kept the anchors (feet handover).
5. Legs are a little slimmer than the sheet scaled by hip width, on purpose (see Reference).
