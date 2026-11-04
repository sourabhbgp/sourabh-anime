# Body, clothes, hands, shoes (body agent)

Files: `src/parts/body.js` (buildBody, assembly and hierarchy), `src/parts/body/geo.js` (loft, smoothLoft,
Curve1D, mirrorX, sweepClosed, blob, strokeGeo), `src/parts/body/hand.js` (left hand), `src/parts/body/shoe.js`
(left shoe). The right arm and right leg are mirrored copies of the left subtree (`mirrorTree`): positions
x -> -x, quaternions (x, -y, -z, w), geometry mirrored with winding fixed. No negative scales anywhere.

Best shots: `shots/body-front.png`, `body-q34.png`, `body-side.png`, `body-back.png`, `body-bust.png`.

## What is built
- Neck (skin, slim, overlaps into the head from neckTop up to ~1.49).
- Oversized navy ringer tee: one boxy superellipse loft, drop shoulder (body covers the shoulder out to x 0.214,
  sleeves come out from under it at ~1.27), gentle drape waves stronger toward the hem, hem at 0.862 just over
  the shorts' waistband, front-dipped crew neckline.
- Mustard ribbed crew collar (closed band with fine rib ripple) sitting on the neckline, following the dip.
- Sleeves (on the upper arm piece), mustard ribbed cuffs just above the elbow, open dark sleeve mouth.
- Drawn ink lines: drop-shoulder armhole seam on each sleeve, armpit pull folds front and back, three short hem
  folds. Flat ink tubes (`strokeGeo`) placed on the analytic tee surface (`teeAt`).
- Black knee shorts: seat piece on the pelvis + one leg tube per thigh with its own opening, slight flare, drape.
- Bare forearms (brachioradialis bulge, flat wrist), knees, shins with a medial calf, ankles into the shoe.
- Hands: palm, 4 fingers x 3 phalanges, thumb x 3 (fleshy thenar metacarpal), each a separate inked piece,
  loosely curled (curl grows from index to pinky), palms toward the thighs, thumbs forward.
- White canvas shoes: upper + boxy sole, ink collar ring, laces, eyelet rows, toe-cap seam.

## Joint hierarchy (Group names; every origin sits on its joint anchor)
```
body
  pelvis (hip 0,0.93,0)            shortsSeat
    spine (0,1.08,-0.01)           tee, teeFoldInk x9
      chest (0,1.25,-0.01)         collar
        neck (neckBase, -Y aimed at neckTop; mesh flipped so it runs up)   neckSkin
        shoulderL (shoulderL)
          upperArmL (shoulderL, -Y aimed at elbowL)   upperArmSkinL, sleeveL, cuffL, sleeveSeamL
            forearmL (elbowL, -Y aimed at wristL)     elbowCapL (hidden round cap), forearmSkinL
              handL (wristL)                          wristCapL (hidden cap), palmL
                index1L > index2L > index3L, middle1L > 2 > 3, ring1L > 2 > 3, pinky1L > 2 > 3
                thumb1L > thumb2L > thumb3L
        shoulderR ... (mirror, same names with R)
    hipL (hipL)
      thighL (hipL, -Y aimed at kneeL)   thighSkinL (hidden), shortsLegL
        shinL (kneeL, -Y aimed at ankleL)   kneeCapL (hidden round cap), shinSkinL
          footL (ankleL, world-aligned)     shoeL (shoeUpperL, shoeSoleL, shoeInkL)
    hipR ... (mirror)
```
Limb groups have a rest rotation (local -Y = bone). Each finger segment's origin is at its knuckle and every
phalanx has round overlapping ends, so curling later will not open gaps. Mesh names end in the side letter.

## Phase 2 notes
- The tee is ONE mesh on `spine`; for bending it should be skinned to pelvis/spine/chest (and the sleeve roots
  to the upper arms). The shorts seat is on `pelvis`; leg tubes are rigid on the thighs (fine for walking, a
  deep hip bend will show the seam at the crotch).
- Ink fold strokes are separate flat meshes; they will need the same skinning as the tee or to be hidden in
  big poses. Outline shells push along object-space normals (see toon.js note) so skinning needs the skinned
  normal there.
- Forearm twist: the wrist is a rigid piece; for pronation add a twist joint or skin the lower forearm.
- Finger curl axis is local Z (negative = toward the palm on the left hand; mirrored on the right).

## Round 2 changes (orchestrator review)
- Tee: rounder sections (superellipse 2.4 instead of 2.7), real cloth fold ridges pushed along the normals
  (`bumpGeo`): drape from each drop shoulder toward the belly, armpit pulls, hem side folds front and back,
  chest planes and shoulder-blade planes, a small centre dip at the hem. Each big fold has a tapered ink line
  (`taperStroke`) beside it. Hem is slightly uneven (`hemDy`) and flares a little at the sides (`hemFlare`).
- Shorts: seat goes lower and the leg tubes are fuller at the back, so the side-view step is now a slight kink.
- Hands: palm about 10% slimmer, knuckle bumps on the back of the hand, a tendon ridge, and PIP knuckle bumps
  on the middle phalanges. Still loosely curled.
- Shoes: upper and sole use a lower cel threshold (-0.66 and -0.45) so the heel reads white from the back.
  There is also a small heel pull tab.
- The neck is unchanged (the head agent's chin shadow depends on its width at y 1.40 to 1.46).
- Round 2 shots: `shots/body2-front.png`, `body2-q34.png`, `body2-side.png`, `body2-back.png`, `body2-bust.png`.

## Round 3: match the master (neck, collar, shoulders)
Measured on the master at 0.000691 m/px (eye spacing = 2*FACE.eyeX), then rebuilt to those numbers.
- Neck (`NECK_ST`, world coords, still on the `neck` group): thick anime neck flaring into the trapezius and
  the upper chest inside the neckline. Half width X / half depth Z (centre z):
  y 1.40: 0.075 / 0.062 (-0.009); 1.41: 0.068 / 0.060 (-0.008); 1.43: 0.062 / 0.057 (-0.006);
  1.46: 0.056 / 0.054 (-0.004); 1.49: 0.045 / 0.045. The front surface sits at about z = 0.050 to 0.052 for y 1.41 to 1.46.
  The head agent's chin-shadow band (cylinder r 0.041) is now inside this neck and must move out to these sizes.
- Neck ink: two tapered neck-muscle lines forming a V toward the collar, and short collarbone lines just above
  the front of the band (`neckInk`, placed on the analytic neck surface `neckAt`).
- Collar: sloped mustard band (inner edge high on the neck, outer edge lower and wider), outer half width
  0.109, ~2 cm visible at the sides and the front. The round neckline sides sit at y 1.404 and the front is
  6.3 cm lower (`NECK_DIP`, U shape from the front). The tee top follows the same dip so it never covers the band.
- Shoulders: the tee top is higher and wider (x 0.214 at y 1.357, 0.226 at 1.33), matching the master's
  shoulder line within about 1 cm in the match view.
- Shots: `shots/body3-match.png`, `body3-match_ref_0.5.png`, `body3-bust.png`, `body3-q34.png`, `body3-side.png`.

## Round 4 (judge r3: neck 6, collar 7, shoulders 6.5)
- Neck width table, round 4 (superseded by round 5 below). Half width X / half depth Z (centre z),
  world metres:
  | y | half X | half Z | centre z | front surface z |
  |---|---|---|---|---|
  | 1.396 | 0.084 | 0.058 | -0.010 | 0.048 |
  | 1.406 | 0.070 | 0.053 | -0.009 | 0.044 |
  | 1.418 | 0.058 | 0.050 | -0.008 | 0.042 |
  | 1.435 | 0.052 | 0.048 | -0.006 | 0.042 |
  | 1.46 | 0.049 | 0.046 | -0.005 | 0.041 |
  | 1.49 | 0.041 | 0.040 | -0.005 | 0.035 |
  About 15% thinner than round 3 above y 1.41, sides curve in under the jaw and flare into the trapezius
  just above the collar (y 1.40). Values between rows are PCHIP-interpolated (`NECK_ST`).
- Neck lines: thin (r 0.0011) dark brown 0x7a4026, shorter, converging to a V at the throat; small dark notch
  shadow (0x9c5a37) where they meet; collarbones thin brown just above the band.
- Collar: one smooth U (inner and outer edges continuous, back slightly higher), even band. Measured in the
  1080 match frame against the master: sides 55 to 69 px (master 51 to 58), bottom 1008 to 1058 (master
  1010 to 1058). Ribbing reduced to a hint, cel shadow off (threshold -0.55), thin outline.
- Shoulders: the tee's shoulder slope now starts right under the collar's outer edge (no ledge), straight
  gentle slope to the frame edge; the front of the top rings keeps monotonic heights so no crease line forms.
  Four soft lighter-navy fold strokes per side near the collar and shoulders (raycast onto the real tee
  surface), thinner tee silhouette line, and the sleeve seam is now only the outer arc (no stray arc in side view).
- Shots: `shots/body4-match.png`, `body4-match_ref_0.5.png`, `body4-bust.png`, `body4-q34.png`, `body4-side.png`, `body4-back.png`.

## Round 4b (line art)
- Neck lines and collarbones use `COLORS.lineSkin`; skin silhouettes get the default skin ink from toon.js
  (`lineSkinOuter`); tee, shorts, collar and shoes keep near-black `COLORS.line`. No other interior skin lines
  exist on arms, hands or knees (knuckles are shape only).
- Collar double edge fixed: the collar's ink shell was showing as a second line just outside the band (the tee
  surface sat between the band edge and its shell). The tee neck opening now tucks 4 to 5 mm lower under the
  band, and the collar ink is thin (`LINE.detail * 1.2`): one clean outer line. The back of the band tucks
  slightly lower so its inner rim does not draw a second line at the top corners.
- Shots: `shots/body4b-match.png`, `body4b-match_ref_0.5.png`, `body4b-bust.png`, `body4b-q34.png`.

## Round 5 (judge r4: neck 7.5, collar 8.5, shoulders 8)
- Neck width table, round 5 (superseded by round 6 below). World metres:
  | y | half X | half Z | centre z | front surface z |
  |---|---|---|---|---|
  | 1.396 | 0.084 | 0.056 | -0.010 | 0.046 |
  | 1.406 | 0.068 | 0.050 | -0.009 | 0.041 |
  | 1.418 | 0.053 | 0.046 | -0.008 | 0.038 |
  | 1.435 | 0.047 | 0.043 | -0.006 | 0.037 |
  | 1.46 | 0.044 | 0.041 | -0.005 | 0.036 |
  | 1.49 | 0.037 | 0.036 | -0.005 | 0.031 |
  About 10% thinner than round 4 above y 1.41. Shorter in profile: the back of the collar sits 7 mm higher.
- Throat: the diamond is now a soft teardrop (`notchGeo`, per-vertex alpha, skin shadow colour), and the neck
  lines end right beside it.
- Collar: the tee top lifts at the sides and back (`sideLift`) so the shoulder line runs into the band, and stays
  tucked at the front. New `collarEdgeInk`: one continuous thin line where the band meets the tee on the front
  half. New `collarBackEdge`: thin darker inner edge on the far side of the band.
- Folds: the long straight strokes are gone (lighter and black). Now 2 to 3 short curved soft folds per side,
  not mirrored, painted on the tee with fading alpha (`teeSoftFolds`, `softPatch`), plus short curved ink ticks
  at the armpits and hem. The sleeve seam is dark navy, not black.
- Page load: fold rays run against a probe of the upper tee only (one side at a time).
- Shots: `shots/body5-match.png`, `body5-match_ref_0.5.png`, `body5-bust.png`, `body5-q34.png`, `body5-side.png`,
  `body5-faceside.png`, `body5-back.png`.

## Round 6 (judge r5, pixel scans: neck 8, collar 8.5, shoulders 8.5)
- NECK WIDTH TABLE (CURRENT; the head agent's jaw shadow follows it). Wider from the front only, depth unchanged.
  The neck also sits slightly right of centre above the collar, like the master. World metres:
  | y | half X | half Z | centre x | centre z | front surface z |
  |---|---|---|---|---|---|
  | 1.396 | 0.090 | 0.056 | 0.0020 | -0.010 | 0.046 |
  | 1.406 | 0.077 | 0.050 | 0.0035 | -0.009 | 0.041 |
  | 1.418 | 0.066 | 0.046 | 0.0045 | -0.008 | 0.038 |
  | 1.435 | 0.059 | 0.043 | 0.0045 | -0.006 | 0.037 |
  | 1.46 | 0.054 | 0.041 | 0.0030 | -0.005 | 0.036 |
  | 1.49 | 0.045 | 0.036 | 0.0010 | -0.005 | 0.031 |
- Neck lines are flat wedges (`neckInk`) that thicken downward; the collarbones bend into them. The neck skin has
  a low cel threshold so the flare has no shadow smudge. Lines and teardrop sit 4 mm right of centre (`NECK_LINE_X`).
- Collar thinned from the inner edge, band 3 mm right of centre (`COLLAR_X`), dark edge thinner.
- Folds are darker than the base, never lighter (`FOLD`), broad and soft. Shoulder line raised at the frame edges
  and just right of the collar (`rightLift`, one side only: the master is not symmetric).
- Shots: `shots/body6-match.png`, `body6-match_ref_0.5.png`, `body6-bust.png`, `body6-q34.png`, `body6-side.png`.

## Waist step (paused 2026-11-04, resume here)
Done:
- Tee, sleeves and tee fold strokes are real `SkinnedMesh`es; the existing Groups are the bones. Tee skeleton:
  pelvis, spine, chest, upperArmL, upperArmR (`teeWeights`); sleeve skeleton: chest, upperArm (almost rigid).
  The drop-shoulder overhang (|x| over 0.15, y over 1.2) follows the arm fully. The tee now lives on spine but
  follows chest too.
- toon.js: `outline()` builds a skinned shell (bind the mesh first, then call outline); `outlineVertexOffset`
  reads the skinned normal under USE_SKINNING.
- Debug poses in body.js (`applyDebugPose`): `?pose=armup`, `wave`, `across`. They rotate the shoulder Groups and elbows.
- Dark streak gone (tee and sleeve cel threshold -0.25). Cuffs: smooth edge, fine rib lines (`cuffRibGeo`).
  Sleeve seam removed (its ends poked out of the wider shoulder).
Checked: front waist view, armup (bust, front, q34, back), wave (front), across (q34, front). One anim frame
rendered with `FRAMES=72 node tools/render.mjs smooth`, no errors. `snap.mjs anim` timed out (the clip view is
checked with render.mjs, not snap).
Still breaks:
- armup: a small step on top of the raised shoulder where the tee overhang meets the sleeve.
- Back view: the cel shadow on the tee back has a wavy edge, seen in `waistback&pose=armup`.
- Neck groups were not changed, but the rig note in src/anim/rig.js still says the tee is rigid.
Next:
1. Snap the full set with SNAP_PREFIX=body7-: waist, waistq34, waistside, waistback and the three poses (only
   waist is done on the final code; the q34 and back pose shots are in body7t-).
2. Read notes/judge-w0.md when it lands (not there yet) and fix anything below 8 in the body parts. hand.js belongs
   to another agent.
3. Check the neck and collar match numbers are unchanged (r6 scan), since the cel threshold moved on the tee.

## Waist round w2 (judge w1: overall 6.5, in pose 5)
- Tee cel: normals come from the plain loft (`teeGeo`: no drape, no ridges), threshold back to the default 0.18.
- Folds are hard tapered shapes in the shadow tone (`teeShapes`): one long diagonal per side (not mirrored) plus one
  short. The airbrushed alpha folds are gone from the tee.
- Sleeve edge: `crossX` finds where the sleeve leaves the torso by raycast; a tapered ink line and a hard strip follow
  that curve. Shown only with the arm down (`armDown`); armpit folds show with it raised (`armRaised`).
- Sleeve at most 1.5x the arm by construction (cuff rx 0.055, rz 0.05), cuff sits on it, dark `sleeveMouth` floor.
- Bones: `shoulderHelperL/R` (children of chest) take half the arm rotation; `teeLift` (child of pelvis) lifts the
  hem. All are driven each frame by the override of `pelvis.updateMatrixWorld` in buildBody, which also lifts the
  shoulder 2.4 cm above about 60 degrees and swaps the painted shapes. Tee bones: teeLift, spine, chest, helpers,
  upper arms (overhang tip). Sleeve bones: helper, upper arm (blend over 9 cm).
- Animators: drive `shoulderL/R` quaternions (or upperArm); do not set shoulder position.y or helper rotation.
- Hem nearly straight with square corners; less depth swing. `collarWarpZ` bends the neckline in profile (z only,
  so the front view scans are unchanged). Real `shortsWaistband`, small `shortsCrotchV`.
- Wrist: forearm runs into the palm and `wristCapL/R` is hidden from body.js (hand.js untouched). `elbowTick`.
- `wave` and `across` re-posed: forearm at chest height, wave hand in the waist frame.

## Waist round w4 (judge w3)
- Folds: three short curved shapes, fat at a tension point and thin fast (`shape(..., true)`); strong at his left armpit,
  small at each shoulder. Armpit strip: removed in w6.
- Crotch mark deleted. Shorts inner ink uses the shorts shadow tone, so the hip crease lines vanish.
- armup: `shoulderLiftL/R` bones (children of chest) rise 5 cm between 0.9 and 1.6 rad of arm angle; the tee top is
  weighted to them on a gradient (|x| 0.10 to 0.20, y 1.31 to 1.345). Sleeve outer side nearly rigid, armpit side blends 9 cm.
- `?pose=a30` etc: both arms at that angle. `sleeveFoldL/R`, slight waist line.
- q34 collar: neckline warp softened to 0.8 (the neck skin warp was reverted in w6).

## Waist round w6 (judge w5, reverts)
- Sleeve edge ink back on the raw `crossX` curve; `sleeveEdgeShade` deleted (ink alone separates the sleeve).
- `neckWorldGeo` warp and the elbow point reverted. The q34 dark gap beside the neck and the round bent elbow are accepted.
- Arm-down ink fades out over 0.45 to 0.75 rad, armpit folds fade in over 0.85 to 1.15 rad (`downMat`, `upMat`, per side).

## Cloth in motion (mocap clip, 2026-11-04)
Tools: `tools/cloth-scan.mjs` (per-frame bones, rig outputs, skinned vertices), `tools/cloth-report.mjs`, `tools/cloth-buzz.py`,
`tools/cloth-determinism.mjs`. Jitter = point minus its own 5-frame smooth, px of the mocap frame.
- `src/parts/body/clothBake.js`: fades, lifts and lag are tables per frame, baked at load from the clip. body.js has no clock,
  so the frame is found by exact match on both shoulder rotations (armRig's Fu * up0Inv). If armRig changes that formula the
  lookup misses and the plain formulas run: check `window.__clothHits()` and teeLift jitter near 0.
- Only clips with unique poses bake (mocap). The hands clip has holds (101 unique of 438), so it keeps the plain formulas, and
  a hook in player.js passing the time would be the clean way to bake it. `?noclothbake` turns the table off.
- `sleeveLagL/R` (child of the shoulder, same rest as the upper arm) carries the sleeve end, cuff, ribs, mouth and sleeve fold:
  trails the arm up to 0.06 rad (soft limit) and settles. Helpers trail up to 0.12 rad.
- Pixel buzz is not a clean measure here: a fast arm sweeping past a pixel counts as out and back. Use the point numbers.

## Reused open code and research (Sourabh asked for open building blocks first)
- REUSED: scottstts/Threejs-Awesome-Graphics-Agent-Skills, MIT (c) 2026 Scott Sun,
  https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills
  (skills/threejs-procedural-geometry/examples/procedural-optimus-humanoid/source/optimus-humanoid-system.js):
  `pchipSlopes` + `Curve1D` (shape-preserving Hermite station curves, ported nearly verbatim into geo.js),
  the station-loft method (dense rings resampled from interpolated stations) and the rounded 5-ring cap
  (cos^0.85). This is what turned the polygonal limb silhouettes into smooth curves. Finger segment length
  and taper ratios were checked against its `buildFinger` (0.44/0.33/0.23, taper to 0.74).
- Looked at, not used: boytchev/mannequin.js (procedural articulated figure, but GPL-3.0, outside the allowed
  licences). img2threejs (MIT, humanoid generator in progress, no usable body code found). No permissive
  procedural t-shirt or anime-body code exists that I could find; garment papers (Garment3DGen) are research only.
- Open assets Sourabh could approve (NOT imported, assets are not allowed without his OK):
  - Quaternius Universal Base Characters, CC0, rigged humanoid (Teen proportions included), glTF/FBX/Blend:
    https://quaternius.com/packs/universalbasecharacters.html (and CC0 Modular Character Outfits,
    https://quaternius.com/packs/modularcharacteroutfitsfantasy.html). Hands with fingers not confirmed.
  - MakeHuman exports (FBX/OBJ/DAE) are CC0 per its licence file (MHX2 debated), e.g.
    https://github.com/threos/makehuman-macos/blob/master/LICENSE.md (check the current official repo first)
  These would give a skinned, finger-rigged base; our toon/outline materials would still apply.

- The MIT repo was cloned only into the session scratchpad to read its source; nothing was cloned or committed
  in this project repo.

## What is weak
1. The torso sides are still nearly vertical in the front view, and the hem flare reads a little puffy. The
   folds are static shapes (fine for Phase 1, but they will need skinning or blend shapes when he moves).
2. Hands: the knuckles are subtle (shading only, no ink) and there are no nails. They read at 2x but not as
   expressive hands.
3. Shoes are simple slip-on shapes. A slight kink remains at the back where the shorts seat meets the legs.
- No shared-file changes needed. A debug hook would help: main.js does not expose the scene on window, so
  hiding parts for checks meant editing my own file temporarily.
