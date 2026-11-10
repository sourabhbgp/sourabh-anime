# Anime-walk shot: handoff (2026-11-10)

Stopped early on request: the work is being split into small jobs. This file says what exists, what is placeholder and what
was learned. Nothing here is a finished result; there is no MP4 and no honest score yet.

Branch `lab/hero-anime-walk` (from `lab/code-animation`). Live page: `http://127.0.0.1:5181/?shot=anime-walk`
(also `?view=animewalk`). Links on the page: `&raw=1` no finish, `&layout=1` grey plate guide.

## What exists

| File | What it does |
|---|---|
| `src/shot/shotSpec.js` | Every number of the shot: frames, camera, plate, light, acting offsets, finish amounts, close-up crop |
| `src/shot/animeWalk.js` | The shot: pose on twos, hero moved through the world, camera on ones, plate, shadows, close-up, live controls, `window.__seek`, `window.__clip`, `window.__shot` |
| `src/shot/post.js` | Photography pass: plate, shadow multiply, hero, rim, grade, diffusion, grain, vignette |
| `src/shot/hairKeys.js` | Keyed overlap (no simulation): hair clumps and tee hem answer the hips one drawing late |
| `src/walk/walkAnime.json` | PLACEHOLDER: a plain copy of `walk.json` (CMU 35_02, 28 frame cycle). The rebake goes here |
| `src/main.js` | `?shot=anime-walk*` maps to view `animewalk`; that view calls `setupAnimeWalk` instead of `setupAnim` |
| `tools/shot-snap.mjs` | `node tools/shot-snap.mjs <prefix> 0,36,80 ["&raw=1"]` writes `shots/anime-walk/work/<prefix>-fNNN.png` |
| `tools/shot-guide.mjs` | Writes `shots/anime-walk/work/plate-guide.png`: the grey layout as the plate sees it (square) |
| `public/shot/plate.jpg` | PLACEHOLDER: flat beige |
| `public/shot/closeup.png` | PLACEHOLDER: `brand/characters/lead/angles/B1-threequarter-right.png` (621 px, too small and too tight) |

## How the shot is wired

- 108 frames at 24 fps: 72 walk, then a hard cut to 36 of close-up.
- **Planted feet by construction.** The drawing frame is `f - f % 2`. Pose AND the hero's world position come from that
  snapped time, so a held drawing stays on its ground spot. The camera never translates: it stands 15 m back on a long lens
  (fov 11.5 to 9.8), 35 degrees off his path, and only turns and zooms, on ones. The plate is a plane 100 m away, square on
  the camera's rest direction, so under pure rotation and zoom it moves exactly as the world does.
- **Passes** (`post.js`): plate; hero flattened onto the ground along the light plus a contact patch per foot (half size,
  slight blur); hero with 4x MSAA on a float target; composite in display values; two blurs for diffusion; final with grain.
- **Alpha:** the hero goes to its own target, so the canvas needs no alpha. Not yet done: transparent decals on the hero
  blend their alpha down. Fix by giving every transparent hero material `CustomBlending` with `blendSrcAlpha = OneFactor`,
  `blendDstAlpha = OneMinusSrcAlphaFactor`. Without it expect pinholes in the composite where fade shapes sit.
- **Render:** `CLIP=animewalk node tools/render.mjs smooth` should work as is (the page handles twos itself; never pass
  `twos`). Not run yet. It writes `shots/animewalk-frames/smooth/` and `shots/animewalk-smooth.mp4`.
- `shots/` is gitignored in this project: this file was added with `git add -f`.

## Seen so far (one look, placeholder data)

- The page loads and plays; old views still load (`q34` checked). The one 404 in the console is older than this branch.
- Hero reads small and clean on the long lens. First frame about 45% of frame height.
- **Cast shadow is wrong:** with light `[-0.42, 0.74, 0.52]` it lands as a thin streak far to picture right, detached from
  the feet. Raise the light or shorten the projection; check it against the plate's own shadows.
- Hair keys, hem keys, rim, grade and grain run but were never judged at full size.

## Not started, or half done

1. **Plate.** Guide rendered (`shots/anime-walk/work/plate-guide.png`). One Codex generation was started with the guide as
   reference and then stopped before it returned: no plate exists. The plate is square, vertical fov 13.8 degrees, so the
   frame uses about 85% of its height: it needs an upscale of about 2x (`scripts/upscale_art.sh`, Real-ESRGAN).
   At this lens the picture is a compound wall, gates and house ground floors with a road strip in the bottom third.
   Prompt points used: Bengaluru residential lane, late afternoon, light from upper left so shadows fall right, kolam at a
   gate, no text, no vehicles, no people, do not draw the red pole (it marks 1.75 m) or the grid.
2. **Walk rebake.** Not started. Plan agreed with the advisor:
   - Bent contact knee most likely comes from the pelvis height step in `tools/mocap/walk-bake.mjs`: the minimum of both
     legs' ceilings is low-passed and then the whole curve is shifted down. Set contact height from the front leg's reach
     and let the rear foot take it with more heel lift. Measure the knee after.
   - 24 frame cycle, phased so both heel strikes land on even frames, or twos skips the straight-knee drawing on one side.
   - Remove the `K` gains and the head cancel (full strength, some head bob). Raise or drop the low-pass cutoffs.
   - 35_02 was chosen for the least bob, the opposite of this brief: try a stronger clip (list below).
3. **Shader finish.** Only done: soft side shade off, cel edge hardened. Not done: line colour following the fill, max 3
   tones check, face kept flat. `toon.js` and `rig.js` have camera-gated and yaw-gated cheats (temple fill, neck V, nose
   crossfade, key light ease) that may shimmer as his angle drifts: make a face-crop strip of every drawing and pin them.
4. **Close-up.** Placeholder only. Needs an approved image with the ringer tee collar, gold eye on his right, facing and
   light matching the walk; `full/*.png` in `brand/characters/lead/` are 1254 px. Crop and push are in `shotSpec.js`.
5. **Compare page** (`?shot=anime-walk-compare`): only the query flag exists. Nothing is drawn for it.
6. **Checks not built:** planted feet measured on final frames in plate pixels (`window.__shot.sole(k)` and
   `.ground(x, z)` are there for it), contact strip of every drawing, face strip.
7. Sleeve cloth lag has no table in this view (`clothBake.js` only knows the old views), so sleeves follow the arm rigidly.

## Reference search (stopped early; nothing load-tested in the browser)

**Character for side by side: Unity-chan**, in `public/refwalk/unitychan/` (gitignored, about 28 MB, from
github.com/hecomi/uLipSync): `unitychan.fbx`, `unitychan_WALK00_F.fbx` (one cycle, 1.333 s at 30 fps, in place),
`unitychan_RUN00_F.fbx`, TGA textures (need TGALoader), licence PDFs. Parses with FBXLoader 0.181 in Node.
Licence: Unity-chan Licence 2.0. The summary PDF asks for the UCL logo or sign on the derivative work or its release page
("© Unity Technologies Japan/UCL"). Comparison on our own page is fine. The commercial clause in the full terms was NOT
read, so treat her model and her walk data as study only: do not put either in a published render.

**Motion candidates**, in `data/refmotion/` (gitignored):

| File | Style | Notes |
|---|---|---|
| `cmu_91_33.bvh` | MachoWalk | 7 cycles of 1.03 s: closest to a 24 frame cycle and to "strong" |
| `cmu_91_23.bvh` | CoolWalk | 5 cycles of 1.40 s |
| `cmu_104_44.bvh` | AttitudeWalk | 4 cycles of 1.33 s |
| `100style_Strutting_FW.bvh` | swagger, leant back, arms free | about 3 cycles, path curves |
| `100style_Proud_FW.bvh` | proud | about 3 cycles, path curves |

- CMU: 120 fps, standard CMU joint names, T-pose, fits `bvh.mjs` as is. Each clip is a circuit, so pick the straight run.
  Licence as in `notes/mocap.md`: free in commercial products, data never resold or handed out, even converted.
- 100STYLE: 60 fps, T-pose, needs a joint name map (`Chest`..`Chest4`, `LeftHip`/`Knee`/`Ankle`/`Toe`,
  `LeftShoulder`/`Elbow`/`Wrist`). Licence CC BY 4.0 per the Zenodo record metadata (zenodo.org/api/records/8127870):
  commercial video is fine with attribution. The licence page itself was not opened.
- Excluded: Bandai Namco (CC BY-NC), LAFAN1 (NC-ND), VRoid VRMA pack (no walk).

**TV anime timing clip:** none verified (video cannot be watched from here). Tag page: sakugabooru.com/post?tags=walk_cycle.
Working rule until someone watches one: 12 frames per step on twos, 6 drawings per step, through contact, down, passing, up.
