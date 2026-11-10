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

## Job 3 result: the walk on the hero, and the compare page (2026-11-11)

Two changes of brief arrived mid-job, both done: **the close-up cut is gone** (the shot is the walk only, 72 frames, 3 s;
`closeup` numbers, the cut code and `public/shot/closeup.png` are deleted) and **the shot is landscape 16:9, 1920x1080**
(YouTube long-form film). Sections above that say 108 frames, 1080x1920, close-up or `&raw=1` are out of date.

Live: `http://127.0.0.1:5181/?shot=anime-walk` (links: threes, twos, threes slow, twos fast, plain ground, no finish).
Compare: `http://127.0.0.1:5181/?shot=anime-walk-compare` (redirects to `/compare.html`).
Contact strip of every drawing of the shot: `shots/anime-walk/work/j3-final-body.png` (zooms: `j3-final-feet.png`,
`j3-final-hands.png`; twos: `j3-final-twos-*.png`; plain ground: `j3-threes-*.png`, `j3-twos-*.png`; old walk: `j3-old-*.png`).

### What was done

- **Rebake:** `node tools/mocap/walk-bake-anime.mjs` writes `src/walk/walkAnime.json` from `refs/100style_Proud_FW.bvh`,
  frames 663 to 738 (one cycle, 1.25 s, stride 1.39 m, 1.11 m/s). Adapted material, CC BY 4.0: any published video needs
  `Walk motion adapted from The 100STYLE Dataset, Ian Mason (CC BY 4.0)`. The credit is also inside the JSON.
- **Full strength:** no gains and no low-pass on pelvis, spine, head or arms. Stride is not cut. Head is not cancelled
  against the pelvis any more, so it bobs (4.1 cm, 2.4% of his height) and sways (3.3 cm). One exception, the one Job 1
  flagged: elbow bend past 40 degrees keeps 45% of the rest (left elbow peak 81 to 58 degrees), because the performer's
  marching forearm lay level across the belly. Constants `ELBOW_KNEE`, `ELBOW_KEEP`.
- **Bug found in the old bake's method:** it centred the feet under the hips by the mean of all foot positions. Feet swing
  forward fast and travel back slowly, so that mean is not under the hips: the foot landed 7 cm too far ahead and the
  pelvis had to drop 3 cm, bending every knee. The new bake keeps feet and pelvis in the capture's own common frame.
- **Straight contact knee:** pelvis height is the capture's plus a small solved shift: one base per stance side (as high
  as the leg allows through mid stance; the performer dipped 2 cm deeper on right steps, which read as a limp) and a rise
  of up to 1.1 cm at each strike, so the front leg is at 0.9992 of its length on the first planted sample. A rear foot
  that cannot reach lifts its heel more; a swing foot is pulled in.
- **Drawings, not frames:** the table has 120 samples a cycle. `SHOT.timings` in `shotSpec.js` says how many drawings
  each step gets and how long each is held; `animeWalk.js` turns that into a list of samples. The contact is always a
  drawing; the nearest drawing snaps to the down and passing poses when it is close. Pose AND his place in the world come
  from the drawing's sample, so the planted foot stays on its spot for any choice. Camera on ones, at his average pace.
- **Acting numbers** (`shotSpec.js`): chest up (`lean` -2.5, was 1.5 forward), head level, hands a loose fist
  (`hand: { fist: 0.6 }`, was limp relaxed).
- **Compare page** `compare.html`: each panel is the real shot page in a frame (same camera, plate, finish), all driven by
  one clock: play, pause, step, scrub. Panels: our hero new walk, Unity-chan with her own walk (`?actor=unitychan`,
  `src/shot/refActor.js`, flat unlit textures, moved at her own measured pace 0.68 m/s so her feet do not slide), our
  hero old walk (`?old=1`). Notice on the page: study only, `© Unity Technologies Japan/UCL`. Links: timing, plain
  ground, her on ones, old walk off.
- **Tools:** `node tools/shot-strip.mjs <name> ["&timing=twos"]` (contact strips of every drawing),
  `node tools/shot-feet.mjs ["&timing=twos"]` (planted feet and contact knee on the real rig),
  `tools/shot-snap.mjs` now 1920x1080.
- **`&raw=1` never worked:** Vite answers 403 to any page URL with `raw` in the query. The flag is now `&nofinish=1`.

### Twos or threes: threes (default), not yet judged at speed

| Name | Hold | Drawings a step | Cycle | Pace |
|---|---|---|---|---|
| **threes** (default) | 3 | 5 | 30 frames, the performed tempo | 1.11 m/s |
| twos | 2 | 7 and 8 | 30 frames | 1.11 m/s |
| threes slow (`threes6`) | 3 | 6 | 36 frames | 0.93 m/s |
| twos fast (`twos6`) | 2 | 6 | 24 frames | 1.39 m/s |

Picked threes from the strips: five drawings a step are five different, readable poses (contact with toe up, down,
rising, passing, reach), which is the reference's grammar (308866 is on threes). On twos the neighbours are near copies
and it reads as slowed 3D. **This pick was made from still strips, not from watching it play:** nobody has judged it at
speed. Open both links and decide by eye. The reference is also much slower (24 frames a step, ours 15).

### Measured (`tools/shot-feet.mjs`, real rig, all 72 frames, every timing)

- Foot slide of the weight-carrying point (heel, then ball) over every stance run: **0.006 cm in the world, 0.01 px on
  screen** against its ground spot with the camera turning. Lowest pivot 0.00 cm (never under the floor).
- Front knee on the contact drawing: **5.1 degrees, both legs**, every step (was 18 to 21).
- Knee at the down pose 15 (left) and 28 (right) degrees, at passing 7.5 and 10. Stance 60 to 62% of the cycle.

### Landscape: the plate this shot now needs

Camera: `fov` is vertical, 13.4 to 12.4 degrees, 15 m away, 35 degrees off his path; he is 45% of frame height at the
start and 57% at the end. Over the shot the frame reaches, from the plate's centre line (camera looking at
`(0, 1.0, 0)`): 14.6 degrees left, 14.3 right, 7.1 down, 6.5 up, at up to 87 px per degree.

**Paint the new plate at horizontal fov 32 degrees, vertical fov 16 degrees (2:1), at least 2880 x 1440 px**
(for example 1440 x 720 generated, then 2x Real-ESRGAN), same camera place and aim. Then set `plateAspect: 2`,
`plateFov: 16` and delete the padding block in `animeWalk.js`. Guide: `__shot.plateGuide(1440, 16, 2)` with
`&layout=1` (`tools/shot-guide.mjs` still calls it with the old square defaults).
Until then the square portrait plate (13.8 degrees) sits in the middle and is padded on all sides with a mirrored,
darkened copy, labelled `PLACEHOLDER: mirrored plate edge` in the picture. No new plate was generated.

### What still looks off

1. **Left arm (camera side):** at the end of its forward swing the hand still crosses in front of the belly for two
   drawings (frames 9 to 14). Softer than captured, but it is the least "strong lead" pose in the cycle.
2. **Right arm:** on its forward swing the elbow stands away from the body (frames 21 to 29). It is the performer's
   proud carriage; on our slim hero it can read as puffed up.
3. **Left contact** (frames 15, 45): from this camera both legs line up, so the stride looks narrow there while the
   right contact looks wide. Geometry of the 3/4 view, not the motion; a camera a little more side-on would even it.
4. Right step dips more than the left (knee 28 against 15 degrees at the down pose): the performer's own asymmetry,
   reduced but not removed.
5. One cycle repeated: every left step is the same drawing set. The clip has more cycles to bake from if it shows.
6. Hem and hair overlap still read the hips one drawing late, unchanged in strength; never tuned for threes.
   Sleeves follow the arm rigidly (no cloth table). The cast shadow is still the thin streak (finish job).
7. Not done: `tools/render.mjs` was not run for this shot (no MP4), and it likely still assumes 1080x1920.
8. `public/shot/plate-fantasy.jpg` is an untracked file from another job; left alone.

## Job 5 result: fantasy plate wired in, hero matched to it (2026-11-11)

Live: `?shot=anime-walk` (new link-free flag `&shadowview=1` shows the shadow matte: red cast, green contact).
Pictures in `shots/anime-walk/work/` (gitignored): `j5-before-after.png` (frame 36, old on top), `j5-before-f000/036/069.png`, `j5-after-f000/036/069.png`,
`j5-side-by-cottage.png` (him beside the red cottage, full size), `j5-after-zoom.png` (2x), `j5-before-crop.png` (old
hero, 2x), `j5-after-unitychan-f036.png`. The after frames were shot on the working-tree walk of the job running in
parallel (`walkAnime.json` was dirty and is not in this commit).

### Plate and camera

- `plate-fantasy.jpg` replaces the square plate; the mirrored padding and its label are deleted.
- **The camera is derived from the plate, not eyeballed.** The path's far and near edges (JOB4 numbers) meet at plate
  x 5960, y 1123: on the horizon, so the path is a true straight ground strip and that point is the vanishing point of
  his walk line. With the plate read as 60 degrees wide (focal 3547 px): plate axis 47.8 degrees off his path, camera
  7.46 m to his side (eye height 1.4 m times cos / centre-line slope 0.126), 9.2 m down his line. The plate is shifted
  (horizon row 1122 at eye height), never pitched. All in `shotSpec.js`; free numbers are `plateFocal`, `camH`, `camZ`.
- Lens 17.3 to 16.7 degrees vertical: the plate is shown about 1:1. He is 44% of the frame height at the start, 53% at
  the end (he comes toward the camera), camera pans with him on ones.
- **Check** `node tools/shot-path.mjs`: 57 planted sole points on 24 drawings, 0 off the path, nearest 165 plate px from
  an edge. Frame reaches plate x 1355 to 3881, y 653 to 1826: inside the plate, the sun glow (x under 200) never shows.
- **Scale, honest:** he is 476 to 575 plate px tall, a cottage door is about 140 px. That fits him standing about 4 times
  nearer than the cottages. The plate's own cottages disagree with its path (their feet sit 28 px under the horizon,
  which would need an eye height near 0.4 m), so doors cannot be matched exactly; feet on the path and half the frame won.

### Style match (all at shot level, `styleToPlate()` in `animeWalk.js`; the lab views keep the hero as built)

Measured on the plate: darkest values about (85, 85, 110), no near-black; lines mid brown or violet (105, 85, 85);
shadow on grass (200, 210, 127) to (141, 147, 177), a violet mix, not a multiply.

- **Lines removed:** tee fold ink, hem stitch, cuff ribs, sleeve fold, elbow tick, armpit folds, 7 of the 11 painted tee
  folds (kept: the long fall from each shoulder, front and back), calf, tendon and Achilles lines on the legs (kept: knee
  arc, ankle bones), all thin ink on the shorts (stitch, pockets, fly, seams; the fold shapes stay as the shadow tone).
- **Ink:** measured on the plate: lines about 2 px wide, the fill's own colour at about 0.74. So his ink keeps the lab
  weight (about 1.5 px here; a first try at 0.62 was thinner AND darker than the plate, the wrong way) and its colour is
  the part's shadow tone times 0.8: pale brown on skin, navy on the tee, blue-grey on hair, never black. Face ink is
  untouched (master face locked).
- **Edges:** his layer is softened 0.8 px in the comp (`charSoft`), to the plate's edge width.
- **Tones:** two per part. Shadow tone = lit tone times the plate's violet shade (0.80, 0.72, 0.92), 80% mixed in. The tee
  now takes a form shadow on the side away from the key (it was always lit with painted folds).
- **Light:** two directions, on purpose. The plate's sun is upper left and a little behind; used as the cel key it would
  put his face in shadow. Cel key = the same sun cheated to his front-left (`light`). Cast shadow follows the plate.
- **Grade:** warm tint on his lit tones, his darks lifted 28% toward the plate's violet air, warm rim on the sun side;
  diffusion, grain and vignette lowered and shared by both layers.

### Shadows

- **Old detached streak, cause found:** the flattening matrix had a zero y row, so it could not be inverted; skinned
  meshes (tee, arms, legs) collapsed and only the head and hair cast a shadow, far from the feet.
- A true ground projection from 1.4 m eye height is a hairline, while the plate paints shadows with body. So the cast
  shadow is now laid in as a compositor does (`post.js`): his own silhouette sheared right and down from the ground line
  through both feet (`castShear`), in the plate's violet. A lifted foot's shadow leaves the foot, a planted one touches.
- Contact patch under each planted foot, own strength (`contactAmt`).

### What still does not match (score 7 / 10)

1. Value and saturation: his navy, black shorts and hair are still the darkest, most saturated things in the frame. More
   lift would start to change the locked outfit colours; that is Sourabh's call.
2. Line character: the plate's lines wobble like a brush; his are even machine lines. Close in width and colour now, not in hand.
3. Hair is close to one flat dark shape (its two tones are near each other); the plate gives every mass two clear tones.
4. Small ticks left on knee, ankle and neck; fine at this size, a key animator might drop the neck lines too.
5. Shadow is a sheared silhouette, not geometry: right for this flat path, wrong if he ever passes a wall or step.
6. Not done: no MP4 (`tools/render.mjs` not run), hair and hem keys untouched (next job), `?layout=1` guide still draws
   the old Bengaluru wall.

## Job 3b result: same-side arms, the vibration, two walks to pick from (2026-11-11)

Compare page `http://127.0.0.1:5181/compare.html`: **Old walk cleaned** against **Proud walk fixed**, plus Unity-chan and the
old walk as it was. New link `camera on ones` puts the old camera back. Strips of every drawing in `shots/anime-walk/work/`:
`j3b-proud-body.png`, `j3b-clean-body.png` (plain ground; `-feet`, `-hands` zooms; `j3b-*-final-*` with plate and finish),
page picture `j3b-compare-page.png`.

### 1. Same-side arms: Sourabh was right, and the cause was the capture, not a code bug

Measured on every step (`node tools/walk-phase.mjs`: forward position of both ankles and both wrists from the hip centre):

| | foot-hand correlation (-1 opposite, +1 same side) | at the heel strike |
|---|---|---|
| 100STYLE Proud, the BVH itself (frames 636 to 840) | **+0.22** | the SAME-side hand is forward by 7 to 13 cm, on all 5 whole steps |
| Hero, Job 3 bake (all four timings) | +0.16 to +0.21 | same-side hand forward by 11 to 15 cm, every step |
| CMU 35_02, the BVH, and the old walk on the hero | -0.99 | opposite hand forward by 14 to 19 cm |
| Hero now, Proud fixed (all four timings) | **-1.00** | opposite hand forward by 27 to 29 cm, 0 same-side drawings |

- The performer's whole arm (upper arm, forearm and elbow bend alike) runs about 21 of 75 frames (0.28 cycle) late against
  his legs, in both straight stretches of the clip. It is a quarter cycle, not a swap, which is why it "comes and goes":
  about half the drawings of each step were same-side. No L/R mapping, mirror or offset was wrong in `bvh.mjs`,
  `retarget.mjs` or the bake: the hero copied the capture faithfully. "Match the source" was the wrong target.
- **Fix** (`tools/mocap/walk-bake-anime.mjs`, `ARM_SHIFT = 32` of 120 samples): the arm table is played early as one
  piece. The value was swept on the real rig (0: +0.17, 26: -0.94, 30 and 34: -0.99, 38: -0.94, 42: -0.84).
  This is a deliberate departure from the capture.
- **Why Job 3 missed it:** its checks measured feet and knees only (slide, contact knee, stance share) and the arms were
  judged by eye on a 3/4 strip, where a quarter-cycle error looks plausible on half the drawings. Job 1 picked the clip from
  stick strips and numbers for stride, bob and knee; nobody measured arm against leg. Job 1 even quoted the dataset's
  "arms move as if marching" and read it as elbow bend only.
- **Permanent check:** `node tools/walk-phase.mjs` (needs Vite on 5181). Exits 1 if any whole step of any walk shown
  (four Proud timings, clean, old) has the same-side hand forward at the strike or on more than a quarter of its
  drawings, or if the page plays a different walk than asked. The captures are printed for reference, not gated.
  Run it after every bake and before any walk is shown.

### 2. The vibration: most likely playback, not the walk data (inferred from numbers, not yet confirmed by his eye)

`node tools/walk-calm.mjs` measures, per body part, how far it travels in a cycle and how much of that is shake (what is
left after the part's own smooth path, its first 3 harmonics), and how the figure moves against the frame.

| | figure against the frame, px RMS (saw, peak to peak) | head shake | chest shake |
|---|---|---|---|
| Old walk as it was (twos, camera on ones) | **8.3 (26 px)** | 0.35 cm | 0.35 cm |
| Old walk cleaned (twos, camera on the drawings) | **1.9 (9 px)** | 0.09 cm | 0.10 cm |
| Proud, Job 3 (threes, camera on ones) | 12.8 (38 px) | 0.26 cm | 0.19 cm |
| Proud fixed (threes, camera on the drawings) | 3.1 (12 px) | 0.19 cm | 0.21 cm |

- **Most likely cause:** the drawing is held 2 (or 3) frames while the camera pans on ones, so the whole figure slips back in the
  frame on every held frame and jumps forward on every new drawing: a 26 px saw at 12 Hz. On the lab's walk view the
  ground moved on twos with him, which is why the same walk looked calm there. The table itself is clean (already
  low-passed at 3 to 5 Hz; nothing above the 5th harmonic over 0.06 cm or 0.07 degrees), so filtering it would only have
  cost character. No IK popping, no foot-lock fight (slide 0.004 cm).
  Caveat: Proud on threes has the larger saw (38 px, but at 8 Hz) and he named the old walk (26 px at 12 Hz, every
  other frame). Hair and hem keys were not measured. If the cleaned panel still vibrates for him, look there next.
- **Fix:** `?cam=held` moves the camera on the drawings, so the whole picture holds with him. What is left (1.9 px) is
  the walk's own stepping. The background now moves on twos or threes too; that is the trade, and normal for a follow pan.
  **`?cam=held` is NOT the shot's default yet** (`?shot=anime-walk` alone still pans on ones): the compare page uses it
  for both new panels. Sourabh or main decides; to make it the default flip `camHeld` in `animeWalk.js`.
- **Old walk cleaned** (`node tools/mocap/walk-clean.mjs` -> `src/walk/walkClean.json`, `?walk=clean`; `walk.json` and
  the lab views are untouched): (a) the hip drop at each heel strike (4.7 cm inside 4 frames, which the head and
  shoulders rode) keeps only its smooth bob, lowered 0.5 cm so no leg reaches further; (b) 20 stance frames where the
  foot roll rang 0.8 degrees around flat are truly flat. Posture and hands are the old walk's own (lean 1.5 forward,
  relaxed hands), so his pick is about motion only; the shot's chest-up, loose-fist acting is one argument away in
  `animeWalk.js` (`oldWalk(cleanData, 'clean', S.hand, {...})`). Timing (28 frame cycle, 14 drawings on twos) and arms are the capture's.
  Twos only: a threes version needs the 28 frame table resampled, not done.
- Not looked at (next job, walk physics): hair and hem keys, sleeves. If any shake remains on the cleaned walk it is there.

### 3. Calm body, per part (travel over one cycle, every sample of the table)

| Part | Old cleaned: side / up / forward | Proud fixed: side / up / forward | Proud Job 3 |
|---|---|---|---|
| Head, cm | 2.5 / 4.6 / 2.6 | 4.2 / 4.2 / 4.3 | 6.4 / 4.3 / 4.0 |
| Chest, cm | 1.7 / 4.6 / 3.1 | 3.8 / 4.1 / 4.8 | 5.4 / 4.2 / 3.6 |
| Hands, cm (left, right forward swing) | 17.7, 17.4 | 35.4, 26.9 | 33.2, 27.4 |
| Feet, cm forward | 59.0, 60.1 | 71.1, 68.1 | same |
| Head turn, degrees: yaw / pitch / roll | 1.8 / 1.1 / 1.3 | 3.1 / 1.7 / 1.4 | 3.4 / 3.4 / 2.7 |
| Chest, degrees | 7.2 / 1.6 / 2.7 | 6.3 / 3.4 / 2.0 | 6.2 / 8.5 / 4.9 |
| Hips, degrees | 4.8 / 1.3 / 6.5 | 10.2 / 2.5 / 4.0 | 10.2 / 6.2 / 4.0 |

Proud changes in the bake (`CALM`, `SHOULDER_SWING`, `ELBOW_KNEE`, `ELBOW_KEEP`): fore-aft rocking of hips and chest and
the tilt passed up to the head are turned down (chest pitch 8.5 to 3.4 degrees), side sway to 70%; the arm swings more
from the shoulder (upper arm fore-aft times 1.8) and pumps less at the elbow (peak bend 58 to 40 degrees, corner rounded).
**A Job 3 bug fixed on the way:** the arm solver's smoothing widths are in 24 fps frames but the Proud track has 96
samples a second, so they were 4 times too narrow and the elbow axis popped where the arm is straight (16 degrees in one
sample on the left arm, now 1.3). `solveSide` takes `rate`. Hands: shake 0.75 and 0.53 cm, 2% of their travel, no
single-sample spike (the old walk's hands: 0.11 cm, 0.6%); gated at 3% in `walk-calm.mjs`.
Still true: the old walk is the calmer one everywhere above the hips, and its left and right hands swing evenly;
Proud's left hand travels a third further than its right.

### 4. The two weak points from Job 3

Measured in chest space: the left hand never crosses the body (wrist stays 20 cm or more out from the centre line, torso
half width 21.5) and the right elbow sits 21 to 23 cm out, at rest width. Both were the 3/4 view: a forearm lifted in
front of the hip draws over the belly, an arm swung back draws away from the body. So they are NOT fixed as
poses; a sideways limit was tried, hardly bit and was removed. What helped a little is the lower elbow bend: the forearm
no longer lies level. A camera more side-on, or the old walk's quieter arms, is the real answer.

### Checks after the change

Planted feet (`tools/shot-feet.mjs`): Proud 0.006 cm, clean 0.004 cm, 0.01 px on screen. Contact knee Proud 5.1 degrees
both legs. `walk-phase` PASS, `walk-calm` PASS. `shot-feet.mjs` no longer crashes on the old tables.
