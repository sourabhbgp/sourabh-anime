# Brief for part agents (Phase 1: the hero standing still)

Goal of Phase 1: a code-only 3D anime hero, standing in a relaxed A-pose, that reads as a good anime character at
phone size from the front, three-quarter, side and back. Nothing moves yet (Phase 2 rigs him). Success = it looks
like a cel-shaded anime character (think the toon look of modern anime-style 3D games and TV anime 3DCG), not a
game mannequin, not a toy.

## Who he is (inspired by our hero, NOT a copy)
- Reference for the feel only: `brand/characters/lead/master-face-phase2.png` (repo root =
  /Users/sourabh/Desktop/sourabh-anime-code-anim). Do not try to trace it; make our own 3D anime version.
- 19, slim (not muscular), Indian, warm brown skin, from Bengaluru. Friendly, strong and honest; calm closed half
  smile. Never cocky.
- Signature: his RIGHT eye (picture LEFT in the front view) is honey gold, his LEFT eye dark brown. Both always
  visible; hair never covers the gold eye.
- Hair: short, messy, lifted anime hair, black; side-swept fringe across the forehead with one strand between the
  eyes; short at back and sides; slightly spiky tips.
- Face: slim, soft pointed chin, thick straight black brows, small nose, ears stick out a little.
- Outfit: navy oversized ringer tee, mustard ribbed collar and sleeve cuffs, drop shoulder, sleeves end just above
  the elbow, hem at the hips just covering the shorts' waistband; black knee-length shorts ending just above the
  knee; plain white canvas shoes (our call).

## Hard rules
- CODE ONLY: geometry built in code (Three.js primitives, Lathe, Extrude, Tube, custom BufferGeometry, SDF/marching
  if you want). No downloaded models, no image files, no textures from disk. Procedural CanvasTexture drawn in code
  is allowed (good for eyes).
- Use the shared look: `src/toon.js` (toon() two-tone cel with exact colours, flat(), outline()/inked() ink lines)
  and `src/spec.js` (ANCHORS, FACE, COLORS, LINE). Build in WORLD coordinates around the anchors so parts meet.
- You own ONLY your file(s) listed in your task (you may add helper files under `src/parts/<yourpart>/`). Never
  edit spec.js, toon.js, main.js, index.html or another agent's part. If you need a shared change, write it in your
  notes file and say so in your final report.
- Build in joint-friendly pieces with clear names (Phase 2 will rotate them): give each rigid piece its own
  Group whose origin sits at its joint anchor.
- Outlines need smooth normals: merge vertices / use geometries with shared normals, or the ink shell cracks.
- No git commands.

## How to see your work
- Dev server is already running: http://127.0.0.1:5181 (live reload). Do not start another.
- Screenshots: `cd /Users/sourabh/Desktop/sourabh-anime-code-anim/lab/code-animation/hero3d && node tools/snap.mjs
  <views>`; views: front q34 side back face faceq34 faceside bust. Writes `shots/<view>.png` (1080x1920). Other
  agents run at the same time, so ALWAYS set your own prefix: `SNAP_PREFIX=hair- node tools/snap.mjs face`
  writes `shots/hair-face.png`. The shot shows everyone's current parts together (that is useful: check the fit). Look at them with the Read tool. Crop and zoom details (hands, eyes, joints) to 2x with
  `sips`/python PIL before judging, and also judge at phone size (shrink to 360x640).
- Page errors are printed by snap.mjs; fix them.
- Iterate until it genuinely looks good, then stop. Write what you did, what is weak, and what Phase 2 needs to
  know in `notes/<yourpart>.md` (no em-dashes).

## Final report (to the orchestrator)
Short: files changed, the shots that show your part best, honest self-score out of 10 for "reads as anime at
phone size", top 3 weaknesses.
