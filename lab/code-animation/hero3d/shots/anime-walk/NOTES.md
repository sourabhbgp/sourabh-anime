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

## Job 1 result: the reference walk (2026-11-10)

Files and licence text: `shots/anime-walk/refs/` (`LICENCES.md` first). No hero code was touched and nothing rendered.

**Motion for the final render: 100STYLE `Proud_FW.bvh`** (`refs/100style_Proud_FW.bvh`, unmodified, hash matched to
the Zenodo zip). CC BY 4.0: commercial video is fine, and any published video using it needs the credit line
`Walk motion adapted from The 100STYLE Dataset, Ian Mason (CC BY 4.0)`.

Why, from stick strips of one cycle in side and 3/4 view (`refs/pick-strip.png`) and numbers in leg lengths:

| Clip | Cycle | Stride | Hip bob | Knee bend at heel strike | Read |
|---|---|---|---|---|---|
| **100STYLE Proud** | 1.25 s | 1.62 | 6.3% | 1 to 12 degrees, mostly 4 | Tall, chest up (lean 0.5 degrees), long stride, straight front leg, arms swing 34 to 43% |
| 100STYLE Strutting | 1.35 s | 1.20 | 3.1% | 8 to 13 | Leans back 6 degrees, locked elbows, feet turned out 22 degrees, wide stance: reads comic |
| CMU 91_33 MachoWalk | 1.73 s | 1.36 | 11.1% | 29 to 40 | A stomping caricature, knees always bent, elbows out: rejected |
| CMU 91_23 CoolWalk | 1.40 s | 1.47 | 5.5% | 19 to 24 | Slouchy, bent contact knee |
| CMU 104_44 AttitudeWalk | 1.33 s | 1.49 | 5.5% | 10 to 15 | Plain, small arms (17 to 20%) |
| CMU 35_02 (current) | 1.13 s | 1.62 | 4.6% | 7 to 30 | Neutral |

- Proud fixes the fault this file names in "Walk rebake": the bent contact knee. Its front leg is straight at the
  strike in every stretch measured. The dataset's own text for the style: "Straight back arms move as if marching to
  a lesser degree".
- Watch in Job 2: the left forearm lifts to near level at the end of its forward swing (the "marching" part). If that
  reads stiff on the hero, lower the elbow bend on the forward swing; keep the legs and torso as captured.
- Straight stretches to bake from (60 fps, whole clip 109 s, forward walk is frames 497 to 6181 per
  `refs/100style_Frame_Cuts.csv`): **10.6 to 13.8 s** (frames 636 to 828, two full cycles, sideways drift 5% of a leg)
  and 88.1 to 91.3 s (frames 5286 to 5478, slower, stride 1.30). The performer circles a room, so take one cycle and
  remove the heading, as for the CMU clips.
- Retime: 1.25 s is 30 frames at 24 fps. For a 24 frame cycle on twos speed it up by 1.25, or keep 30 frames
  (15 per step, heel strikes cannot both land on even frames). Recommended: 24.
- Joint names differ from CMU: `Hips`, `Chest`..`Chest4`, `Neck`, `Head`, `LeftHip`/`Knee`/`Ankle`/`Toe`,
  `LeftCollar`/`Shoulder`/`Elbow`/`Wrist` (and Right). Y up, T-pose. `refs/refsurvey.mjs` has a working map and reads
  it with `tools/mocap/bvh.mjs`: `node shots/anime-walk/refs/refsurvey.mjs "$PWD" out.json <file.bvh>`, then
  `python3 shots/anime-walk/refs/strip.py out.json strip.png` (needs Pillow).
- Correction to the table above: MachoWalk measured 1.73 s per cycle in its straightest stretch (6.1 to 9.3 s), not
  1.03 s. Not chased further because the clip is rejected on looks. The 100STYLE clips are 109 s and 149 s long, not
  "about 3 cycles".

**Benchmark character for the side by side: Unity-chan** (already in `public/refwalk/unitychan/`). The full terms are
now read: the private compare page is allowed, with the sign `© Unity Technologies Japan/UCL` on the page. Study only:
her look never goes in a published render, and her walk data is not a motion source (it would fall under the Asset
Store EULA, unread). Use her to judge finish (line, cel shade, hair and cloth follow-through), not gait: her walk is a
light girl's walk. For gait attitude use the first TV clip below.

**TV anime timing (frames looked at, clips not kept):**

1. https://www.sakugabooru.com/post/show/308866 : Yomi no Tsugai episode 12. A strong man in a tee, hand in pocket,
   walks toward camera in 3/4 on a fixed camera: the closest match to our shot. Measured: **on threes** for the whole
   walk (36 drawings in 108 frames, every hold exactly 3 frames). **About 8 drawings per step**, so about 24 frames
   (1 s) per step: a slow stroll. Head bob about 2% of body height top to bottom (approximate: read from a rough
   silhouette). The weight shift is sideways instead: the head sways about 6% of body height across one cycle, and the
   front foot is held planted for 3 to 4 drawings. Shoulders stay level, arms barely swing.
2. https://www.sakugabooru.com/post/show/313440 : JoJo Vento Aureo opening 2 (Tetsuya Takeuchi), the gang walking away
   at foot level. Measured: **drawings on twos, camera move on ones**, the same grammar as our shot. Steps not counted
   (legs overlap). Long strides, heel shown to camera on every push off.

What this means for the rebake: confidence in TV anime reads as slow and level, not bouncy. Proud at a 24 frame
cycle gives 6 drawings per step on twos, faster than clip 1; keep the hip bob near or under its captured 6% of leg
length (about 3% of height), keep some side sway, and hold the planted foot. The working rule "12 frames per step on
twos, 6 drawings per step" stands as the fast end; 16 to 24 frames per step is the calm end.

## Job 2 result: the painted plate (2026-11-10)

- **Plate:** `public/shot/plate.jpg`, 2508 px square, JPG quality 92. Source `shots/anime-walk/work/plate-b.png`
  (1254 px, Codex image tool, guide as layout reference; jobs and prompt in `work/plate-jobs.json`, log in
  `work/codex-images.jsonl`). `plate-a.png` is the other try: also usable, harder light, pillars further from the guide.
  Only two tries were made: the weekly Codex limit read 98% used after them.
- **Upscale:** `scripts/upscale_art.sh` was not used as is, because it always resizes to 1440 px wide (1.15x here).
  Same Real-ESRGAN binary and model (`realesr-animevideov3`, 4x), then down to 2508 px (2x).
- **Picture:** Bengaluru lane, cream, yellow, terracotta and green compound walls, two gates, kolam at the left gate,
  gulmohar, coconut palm, bougainvillea, cable pole, tiled porch. No text, people or vehicles. Light from upper left,
  painted shadows fall right and down.
- **Lines up** (blend with the guide: `work/plate-b-blend.png`; live frames `work/plateb-f000.png`, `-f036`, `-f070`):
  wall top and both gate pillars sit on the guide; the road edge matches on the right and is about 20 px high on the
  left (of 1254, about 7 cm at wall depth); his feet stand on the asphalt in all three frames; the gates are about
  1.85 m, so the gate top is just over his head. No plate edge shows at either end of the camera turn.
  `shotSpec.js` plate numbers were left unchanged.
- **Does not line up / open:** the houses above the wall are a little tall for the lens (balcony reads near), fine at
  phone size. The hero's cast shadow is still wrong (barely visible, not a shape under the feet like the plate's tree
  shadows): not touched, `SHOT.light` also lights the hero, so it belongs to the finish job. When fixing, match the
  plate: shadows fall to picture right and toward the camera, cool violet, soft edged.
- The hero looks flatter and harder edged than the plate (no warm light on him yet): finish job.
- Checked after the first commit: f036 also has his feet on the asphalt, beside the kolam, not on it. Horizon: judged
  from the wall top and wall base both sitting on the guide lines. The right gate is narrow (about 0.7 m, a single
  leaf, narrower than its pillars); the left gate is a normal double gate. The cast-shadow streak is the same code
  as before, but on the darker shaded asphalt it no longer reads at all, and there is no visible contact patch under
  either foot: both for the finish job. At `fovEnd` the frame uses about 1780 px of plate height, a 7% upsample.
