# Hair (Phase 1)

## What it is
- `src/parts/hair.js` `buildHair()`: group `hair`, origin at `ANCHORS.headCenter`. Children: `hair_cap` (black
  scalp, sinks 4 mm under the skin below the hairline) and 35 clump pivots (Groups named `fringe_*`,
  `spike_*`, `side_*_L/_R`, `back_*`). Each pivot's origin is the clump root on the scalp;
  `pivot.userData.tip` is the tip in pivot space. Mesh `<name>:mesh` (toon), ink shell child, and shine
  pieces `<name>:shineN` parented to the clump they lie on.
- `src/parts/hair/clump.js`: `Shell` (surface the clumps walk on) and `clumpGeometry()`: walks a path
  over the shell (flow direction, curl, gravity), lifts it off toward the tip, sweeps an arched lens
  cross-section that tapers to a point (width and thickness). One indexed mesh, smooth normals.
- `src/parts/hair/layout.js`: all clump numbers, hair volume offset, hairline curve, shine settings.
- `src/parts/hair/shine.js`: the angel-ring band (smooth top edge, toothed lower edge) raycast onto the
  clumps so it rides them and breaks at overlaps.
- `src/parts/hair/spring.js`: spring-bone sway, one joint per clump (tested, see below).

## Round 3 (match the master)
- New clump mode "aimed" (`clump.js` `aimedPath`): root on the scalp (az, el), tip at a WORLD point read
  off the master in the front `match` view (grid: 0.000662 m per master pixel, eyes aligned). The path is
  a quadratic that arcs outward (`bulge`), `bulgeUp < 0` makes side tips flick up (bursting spikes), and it
  is pushed back out wherever it would dip under the hair surface. All 30 clumps are aimed now.
- Master hair measured (world, front view): top about y 1.735+, outer half-width about 0.15 to 0.165 at
  y 1.58 to 1.66 with spikes bursting out to about 0.17; lower side tufts end about y 1.54 to 1.56 by the
  ears; fringe sweeps from the top-right DOWN toward the gold side (picture left), covering the gold-side
  forehead to the brow, one strand just right of the gold iris down to about y 1.54, the between-eyes strand
  ends about (-0.01, 1.54); the brown-side forehead is open skin below about y 1.645.
- Hair volume offset raised (dome and side mass), fringe direction reversed to match the master (it now
  sweeps TOWARD the gold side but its tips stay outside the iris).
- Shine reduced to a short, subtle crown band (the master has only soft grey sheen).
- Checking tool: scratchpad `diff.py` masks dark hair in the master and in `hair3-match.png` and prints
  IoU over the top 380 rows (red = master only, blue = ours only). Round 2: 0.57. Round 3: 0.76.
- Round 3 weak points: in perspective and side views the side spikes read as stacked flat blades (fins);
  the back is one dark mass with a long V to the nape; the master has many more, thinner spikes than our
  30 chunky clumps; the master's left-forehead fringe mass is still only partly covered.

## Round 2 (orchestrator review)
- 23 broad clumps instead of 35 thin ones: 6 fringe (incl. gold-temple and between-eyes), 8 crown,
  4 sides, 5 back. Wider (w 0.04 to 0.056), thicker, triangular taper (wPow 1.4) with bold pointed tips.
- Crown dome: volume offset on top raised to 3 cm; crown clumps lift up and back (two short spikes poke
  out of the dome) instead of fanning sideways, so the head silhouette is narrower (no wings).
- Fringe falls down over the forehead (less sideways sweep), four pointed wedges with skin between;
  front hairline raised to y 1.668 so the gaps show skin, not the cap. Between-eyes strand len 0.175 so
  its tip lands at eye level (y 1.547) on the deeper hair surface.
- Uses the new spec hair colours [0x2a2c33, 0x121216]: clump overlaps and the cel shadow now read.
- Shots: shots/hair2-face, -faceq34, -faceside, -front, -q34, -side, -back.

## Look decisions
- Fringe sweeps toward +X (character's left, brown eye side); the part and one clump fall out over the
  gold temple, so the gold eye (picture left) stays fully clear. One thin strand falls between the eyes
  (`fringe_betweenEyes`, tip at about y 1.537, x 0).
- A ring of short cone spikes round the top plus four diverging crest spikes break the outline from every
  view (no helmet line, no single tuft from the back). Sides stop above the ears (ear top about y 1.558).
- Clean cel shadow: clump normals are blended 65% toward a centre-out (sphere-like) proxy normal, so the
  shadow is one shape over the head instead of a blotch per clump. The ink shell uses the TRUE normals so
  thin edges keep an even line.

## Shared-change flags (for the orchestrator)
1. **Hair imports the head agent's SDF**: `hair.js` and `hair/clump.js` import `sdfHead`, `gradient`,
   `projectFromCentre` from `src/parts/head/sdf.js`. The hair surface is the real skull pushed out by a
   volume offset, so the hair refits automatically when the head changes. If those three exports are
   renamed, `buildHair` throws and main.js drops the hair. Please bless this import or ask the head agent
   to keep those names stable.
2. (Done in round 2 by the orchestrator) **Hair colour vs ink colour**: `COLORS.hair` lit 0x1c1c1a and `COLORS.line` 0x1a1210 are almost equal,
   and the hair shadow 0x0b0b0a is close too, so clump overlaps and the cel shadow barely read inside the
   hair; only the silhouette and the shine carry it. A slightly lighter, cooler lit tone (e.g. 0x2a2c33,
   shadow 0x121216) would let the clump structure show like the reference. Spec owner's call; not changed.
3. Hair should be parented under the head's `headLocal` group in Phase 2 (positions are world now, the
   group origin already equals headCenter, so re-parenting needs only `hair.position.set(0,0,0)`).

## Phase 2
- Sway: `hair.userData.springs.update(dt)` after the head moves each frame. `springs.settings`
  (stiffness 3, drag 0.45, gravity 0, `wind` Vector3 or null), `springs.colliders.push({center, radius})`
  in world space (skull: centre about (0, 1.555, -0.01), radius 0.075), `springs.reset()`.
- Smoke test (node, scratchpad): 35 joints, no NaN, zero drift at rest, about 4 degrees sway on a 3 cm
  head shake at 60 fps, settles back to 0 mm.
- One joint per clump: the clump bends as a rigid blade. For softer fringe motion later, split long fringe
  clumps into 2 segments (the clump path is available in `clumpGeometry().path`).

## Weak points
- Back view is one big dark mass (it faces away from the key light) with a small crest peak at the top.
- Hair is a bit compact compared to the reference; the reference has more, longer spikes at the sides.
- Spring sway is one rigid joint per clump.
- Shine band turns into a soft grey bar at full-body phone size (fine at face size).

## Research and reuse (focused pass, 2026-11-04)
Adapted code:
- **three-vrm spring bone** (`hair/spring.js`): verlet update and collision adapted from
  `@pixiv/three-vrm`, `packages/three-vrm-springbone/src/VRMSpringBoneJoint.ts`,
  https://github.com/pixiv/three-vrm , licence MIT (Copyright pixiv Inc.). Simplified: no center space,
  sphere colliders only.

Techniques used (no code copied):
- Proxy / spherized normals for clean anime cel shadows: Guilty Gear Xrd GDC 2015 talk (Junya C. Motomura,
  transcript https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf ), BNPR "Abnormal" normal sphering
  https://bnpr.gitbook.io/bnpr/shaders/toon-shading-nbpr-abnormal-normal-sphering .
- Angel-ring highlight: Unity Toon Shader docs
  https://docs.unity3d.com/Packages/com.unity.toonshader@0.13/manual/AngelRing.html and the hair ring in
  JSandusky's toon shader gist https://gist.github.com/JSandusky/4f9a4f00110691eb45104f69abd32f75 (both
  texture/UV based; ours is geometry raycast onto the clumps, so no UVs and it sways with the clumps).
- MToon shading-shift / toony mapping (three-vrm `mtoon.frag`, MIT) read for reference; our shared
  `toon.js` threshold already does the same job, so nothing taken.
- Inverted-hull ink and MeshToonMaterial: three.js forum https://discourse.threejs.org/t/rendering-style/12593 .

Looked at, not used:
- AEspinosaDev/three-hair (MIT, https://github.com/AEspinosaDev/three-hair ): realistic hair-card/strand
  demo on a modified private three.js; not toon, not reusable here.
- Mateusz-Dera/Anime-Hair-Generator: Blender add-on, not browser code.
- No open-licensed ready-made anime hair asset worth proposing was found (and assets are not allowed).
