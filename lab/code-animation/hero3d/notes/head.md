# Head and face (Phase 1) - head-face agent notes

## Files
- `src/parts/head.js`: `buildHead()`. Skull mesh, ears, chin shadow, face features, expression API.
- `src/parts/head/sdf.js`: head shape as an SDF (`HEAD_SHAPE` tunables = the shape sliders). Exports `sdfHead`,
  `gradient`, `projectFromCentre` are also used by the hair: keep names and signatures.
- `src/parts/head/face.js`: code-drawn CanvasTextures: eye ball, lid (lash line + blink skin), brow, mouth cells, nose.
- `src/parts/head/faceShadow.js`: face threshold map + Genshin-style face shadow injected into the skull toon material.
- `src/parts/head/expressions.js`: VRM-named expression and viseme hooks.
- `src/parts/head/eyeShader.js`: experimental GLSL eye (AnimuEyes port). Not the default: `?eyes=shader` turns it on.

## Structure (what Phase 2 rotates and drives)
```
head (Group, origin = ANCHORS.neckTop: the head pivot)
  headLocal (Group at ANCHORS.headCenter; children in head-local coords)
    skull (+ skull:outline), earL, earR, chinShadow
    face: eyeR {eyeRBall, lidR}, eyeL {eyeLBall, lidL}, browR, browL, nose, mouth
```
R = character's right = -X = picture LEFT = gold eye. L = +X = brown eye.

## How it is built
- **Skull**: an icosphere (detail 48) projected from an inner centre onto the SDF (cranium superellipse with a
  boxy front, a big-sphere face plane, jaw/chin ellipsoids, jaw side planes, jaw underside plane, a tiny nose bump,
  a thin upper-neck stub r 0.03 that blends into the nape). One indexed surface, so the ink shell does not crack.
- **Shading normals** (technique: normal transfer / "normal spherizing" from a proxy, as in Blender Data Transfer,
  BNPR Abnormal, Fondant; no code copied): face normals blended toward a squashed sphere behind the face; jaw
  sides lose their downward tilt so only the real underside is in shadow; upper-neck stub under the jaw is turned
  to shadow.
- **Face shadow map** (Godot "Anime Style Face Shader", MIT): the face region (vertex mask `aFaceMask`, planar UV
  `aFaceUV`) ignores normals and uses a code-drawn threshold map. With the current key light only a thin strip on
  the far cheek is dark; a side light moves the terminator to the nose line; the nose-side shadow appears past ~45
  deg. Head forward/right are read from the skull's world matrix each frame, so head turns work in Phase 2.
- **Ink**: own outline shell with per-vertex width (`aLine`): no ink around the nose bump (it drew ticks), no ink
  on the neck stub (the body neck carries the line). Thickness = LINE.head.
- **Features**: decal patches (grid projected along -Z onto the SDF, lifted 0.6 to 0.8 mm), transparent
  CanvasTextures, polygonOffset. Eyes 1024 px canvases (drawn in 512 units). They conform to the face, so nothing
  floats at 3/4.
- **Chin shadow**: a shadow-coloured strip on a cylinder r 0.041 just outside the body neck, front only, tapering
  to zero at the sides.

## Phase 2 API
- `head.userData.expressions.setExpression(name, weight)`, `.reset()`, `.weights`. Names (VRM 1.0 presets):
  `neutral aa ih ou ee oh blink blinkLeft blinkRight happy angry sad relaxed surprised lookUp lookDown lookLeft
  lookRight`. Mouth is binary (strongest viseme wins, else strongest emotion): cells in `MOUTH_CELLS`, drawn by
  `drawMouth` (the "atlas"). Emotions blend eye openness and brow lift/bend. Test with `?expr=aa` or
  `?expr=happy,blinkLeft`.
- Low level: `eyeR.userData.set({ open, gazeX, gazeY })`, `browL.userData.set({ bend })`, `mouth.userData.set({
  smile, open, width, round })`. Blink = lid redraw (skin fills down from the top; lash follows).
- Brow height = `browX.position.y` offset (metres).

## Reused open code and sources
| What | Source | Licence | Used how |
|---|---|---|---|
| Face shadow map logic | https://godotshaders.com/shader/anime-style-face-shader/ (evident0, demo github.com/evident0/Face_Toon_Shader) | MIT | Ported to GLSL in `faceShadow.js` |
| Procedural anime eye SDF shader | https://github.com/Francesco149/AnimuEyes | Unlicense (public domain) | Ported in `eyeShader.js` (experimental, not default); shape idea (two lid ellipses, blink = top ellipse slides to bottom) |
| Proxy normals | BNPR Abnormal normal sphering (https://bnpr.gitbook.io/bnpr/shaders/toon-shading-nbpr-abnormal-normal-sphering), Blender Data Transfer tip | technique only | Own code |
| Expression names | VRM 1.0 expressions spec (https://github.com/vrm-c/vrm-specification) | spec | Names only |
| Same face-map idea | NoiRC256/URPSimpleGenshinShaders | MIT | Reference only |

Model files found (not imported, Sourabh decides): OpenGameArt "Generic Anime Face" by Barely_Banquo, listed CC0
(https://opengameart.org/content/generic-anime-face; page returned 403 to me, licence not verified). Research doc
also lists VRoid CC0 sample avatars.

## The AnimuEyes port: why it is not the default
It renders (crisp, uniforms for open/look, conforming patch), but its lash `border()` falloff was hard to steer
into our boy's thick upper lash with an outer flick within the time box; I replaced the lash with my own band
construction and it still read weaker than the canvas eye. The canvas eye matches the master's feel better at
phone size. Worth a second pass in Phase 2 if close-ups need resolution independence.

## Requests for other agents
- **Hair**: `HAIR_DEBUG = true` in hair.js draws gold/brown spheres and a red bar over the eyes (these were the
  "floating iris discs" seen in faceq34). Set it false. The strand between the eyes ends as a black dot on the nose
  tip in face and faceq34: end it higher (between the brows/eyes) or taper it out.
- **Body**: under-chin shadow is my strip at r 0.041 around the neck axis (z -0.009). If the neck gets thicker than
  ~0.039 between y 1.40 and 1.46, tell me (or give the neck its own shadow and I remove `chinShadow`). The body neck
  top must stay inside the head (it does: pole at ~1.49).

## Round 2 (profile and nose)
- Profile structure in `sdf.js`: brow shelf (a displacement band at brow height that fades toward the temples,
  not an ellipsoid: that stuck out like a beak at 3/4), a pointed anime nose (thin bridge capsule from the eye line
  to a small tip, plus an underside capsule back to the lip), a jaw angle under the ear (the `ramus` cut: behind
  z -0.006 the head only reaches down to the ear bottom at the sides), a sharper chin.
- New export `projectOutermost` (the skull mesh uses it): the old bisection skipped the thin nose bridge and the
  profile showed a square stub. `projectFromCentre`, `sdfHead`, `gradient` are unchanged for the hair.
- Icosphere detail 72 (smoother nose and jaw silhouettes; build is slower, about 2 s).
- Camera-angle cheats in `updateForCamera(camera)` (run from the skull's onBeforeRender, stateless):
  - nose ink: the nose region (`aNose`) has no ink from the front; it fades in from 22 to 48 deg of yaw at 0.55
    of the normal width, so the 3/4 view gets one thin anime nose line and the profile gets the nose silhouette.
    Where the ink is off, the shell is sunk 2 mm inside the head (a zero-width shell z-fought in the creases and
    drew ticks).
  - front nose: one small soft shadow card in front of the tip, fading out by 38 deg.
  - profile eye: past 60 deg of yaw toward an eye, that eye swaps (no blend) from the front drawing to a side-view
    drawing (`drawProfileEye`: "<" wedge, narrow tall iris at the front, thick upper lash with flick) on a patch
    projected from the side (`sidePatch`). Blink/open also redraws it.
  - `head.userData.cameraYaw` exposes the yaw.
- Debug flag `?noink` hides the skull ink.
- Not done: yaw-driven jaw/cheek morphs at 3/4 (research 3e). The 3/4 face holds without them.

## Round 3 (match the master) and the split
- Split (pixel-identical render before/after): features moved out of head.js into head/eyes.js, brows.js,
  nose.js (incl. the nose SDF term and ink mask), mouth.js (incl. MOUTH_CELLS); shared helpers in head/decal.js;
  head/face.js deleted. This agent now owns face STRUCTURE only: head.js (assembler, skull, ears, chin shadow,
  per-camera update), sdf.js, faceShadow.js, expressions.js, decal.js.
- refAlign.js landmarks corrected to the iris centres read from a gridded zoom: gold (247, 282), brown (386, 282)
  (0.69 mm per master pixel).
- Structure matched to the master in the `match` view (row-by-row outline compare, script idea: walk out from
  the face centre through skin to the first ink pixel, master vs ours resized to 623):
  - cheeks/jaw: jaw ellipsoid rx 0.071, jawLine top [0.087, -0.066] bottom [0.015, -0.127]. Outline now within
    about 4 px of the master on every clean row (the master is drawn ~3 px right of the eye midline, so one side
    reads +4 and the other -4).
  - chin: flatter and wider (chin ellipsoid rx 0.03).
  - ears: the master's ears stick out to ~122 mm from the centre (ours were ~98). Ear now roots at the head side
    and extends outward and back, inner face open to the front (group rotation y = -0.87 * side), 66 mm tall,
    C-shaped shadow fold plus a small inner bowl.
  - face shadow map: far-cheek band thinned to the face edge (it crossed the gold eye as a stripe).
- Before the split I also applied measured feature numbers (eyes 48 x 26 mm opening with 27 mm iris, brows
  30 mm above the eye centre and longer, mouth 69 mm wide and higher, nose wedge plus nostril tick); those now
  belong to the feature agents.

## Round 4 (judge-r3 fixes)
- Ears rebuilt in `head/ears.js` (structure-owned): a thin cupped plate per ear with a code-drawn texture (alpha
  cut-out): helix rim fold line, antihelix Y line, one soft shaded inner area, a darker concha crescent opening
  forward, ink only on the outer edge (no seam at the root), a plain back plate. Placement and size in `EAR`.
  Flare is a camera cheat (`updateEarForCamera`): 0.66 rad in the front view (master silhouette), easing to
  0.34 rad from 25 to 75 deg of yaw, so 3/4 and side views show no paddles; top tilted out 0.2 rad.
- Chin: pointed V with straight jaw diagonals (jawLine top [0.0863, -0.066], bottom [0.002, -0.127], k 0.008;
  small chin ellipsoid), matching the judge's apex and the master's mouth-level width; chin point brought
  forward for the profile (chin ellipsoid z 0.06, jaw floor line from z 0.072).
- Dark band along the jaw removed: on the face side of the jaw (above the jaw floor) the shading normal is kept
  from tilting down, so the jaw is lit to the outline.
- Neck cast shadow is a V under the chin (apex 19 mm below it) on the body's new neck section.

## Rounds 4b and 5
- Skull shell uses the shared ink (`inkScale`, `lineSkinOuter`) at LINE.head * 0.55: jaw 4 to 5 px in the match frame.
- Cheek to jaw: the jaw cut's smoothing varies with height (`kCheek` 0.026 at the cheek, `k` 0.005 at the chin), so
  one smooth curve runs into a crisp V. The chin point comes from the V cut; the chin ellipsoid is only mass.
- Jaw floor and ramus are two separate cuts (one shared smoothing rounded the chin).
- Under the ear: `ramus.floorSide` is at the lobe bottom, the area is kept lit, and its ink fades with yaw
  (`aRamus`, `uRamusFade`, 35 to 70 deg). It must stay inked from the front: there it is the cheek silhouette.
- Ears: thin rim line, one fold line, small comma bowl, 512 x 672 canvas. Spread kept on purpose (Sourabh said they
  stuck out too much), although the judge asks for more.

## Round 5b
- The skull ink shell now offsets along the TRUE surface normal (`aInkN`), not the edited shading normal; forward-bent
  shading normals at the jaw had made the line 2 px there. Any new shading-normal cheat no longer affects line width.
- `chinShadow` deleted: toon.js draws the head's shadow on the neck now (earlier notes on it are history).
- Face band: map 1 - u^14, soft edge (+-0.07), and with the key light near the front it only reaches 25% toward the
  shadow tone; a side or back light still gives the full shadow (not tested with a moving light).

## Round 6
- The lower jaw is deliberately ASYMMETRIC: separate left/right planes (`jawLine.top/bottom`, `topR/bottomR`), because
  the master's chin sits at x 555 in the match frame, about 6 mm right of the eye midline. Flat chin bottom `flatY`.
  First-dark scan against the master: 0 to 3 px at x 440 to 670.
- Jaw floor slope 0.5 (was 0.74): the jaw runs into the chin, no tab. `HEAD_SHAPE.profile` fills the lower face in
  profile (upper lip, lower lip, a dent of about 1 mm, chin). A real dent of 2 mm or more reads as a lumpy chin.
- Ears are layers on one plate: base, soft bowl (front), comma (3/4, side), lines. Bowl and comma crossfade from 14 to
  38 deg of yaw.

## Round 7 (last before animation)
- The jaw ink vanished because the jaw edge sat BEHIND the widened body neck, which hid the ink shell. `under.roof`
  lifts the jaw floor toward the sides so the edge stays in front of the neck. If the neck widens or moves forward
  again, or the floor is flattened, re-run a jaw ink scan: the line can vanish the same way.
- Also done: the floor is lit to the ink line, skull base rises behind the ear, cheek ink next to the ear is solid from
  the front and fades as the camera turns, nose ink only on the ridge, darker crisp fold in the ear bowl.

## Weak points
1. Far-side face shadow strip runs straight up the forehead (hidden by hair now; if the fringe opens it shows).
2. Happy = half-lowered lids (reads sleepy); a proper anime happy needs a curved closed-eye cell. Angry brows weak.
3. Ears are simple flattened ellipsoids with an inner shadow disc; fine at phone size, plain up close.
4. No yaw-driven corrective morphs yet (research 3e); faceq34 holds up without them, profile nose is a small bump.
5. Chin shadow strip belongs to the head; a big head tilt in Phase 2 can lift it off the neck.
