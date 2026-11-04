# Review of arjun988/blender-skills (2026-11-04)

Question (Sourabh): we tried Blender for an anime character and did not reach production quality. Does this repo give
us more real knowledge of Blender, across all kinds of Blender work?

**Verdict: no. Do not install it.** It is a well organised table of contents for game art, written at the level of a
short checklist. It holds almost no steps a person or an agent could actually run, it shows no output anywhere, and on
anime toon shading (the part we care about most) it is thin and partly wrong. Our own notes go much deeper on nearly
every topic. Six small passages are worth copying (section 4). The knowledge we are really missing is the
Blender-to-Three.js handoff, and the repo has none of it (section 5).

What was read: all 269 markdown files in `.claude/skills` (`.cursor/skills` is a byte-identical copy), README,
SKILLS_GUIDE, CHANGELOG, ROADMAP, QUICKSTART, CONTRIBUTING, both `docs/` files, the live website home page, the site
source for images, the two open GitHub items. Nothing from the repo was run or installed. No claim here was tested
inside Blender; "verified" means the page was fetched today and the text was seen. On our side: `fluidity-tools.md`,
`anime-motion` SKILL and two references, `PLAYBOOK.md`, `SESSIONS.md`, `lab/blender-anime/README.md` and `judge-w6.md`
in full; `hero3d/notes` body, hair, anim and lineart in part; the 15 skills in `~/Desktop/blender-experiments` by
headings and keyword search, not line by line; `lab/blender-walk` and `lab/draw-test` NOTES through the skill summaries
plus search.

## 1. What the repo really is

| Measure | Number |
|---|---|
| Skills / reference files | 94 / 175 (166 in skills, 9 shared) |
| Words in all 94 skills | about 33,800 (3,100 of them are `blender-director`, mostly a routing table) |
| Stubs: 60 words or fewer | **30 skills** (`brutalist-mood` 23 words, `genre-stealth` 28, `vector-style` 29) |
| Thin: 61 to 200 words | 18 skills. So 48 of 94 (51%) are under 200 words |
| Medium 201 to 600 / full over 600 | 23 / 23 |
| Skill reference files of 30 words or fewer | 88 of 166. Only 8 reach 200 words |
| Fenced blocks | 176: 6 Python, 8 markdown templates, 162 plain text (arrows and setting lists) |
| Python | **6 blocks, 25 lines in the whole repo.** Five are in `references/mcp-tools.md`: new collection, rename, apply transforms, merge by distance, FBX export. The sixth, in `rigging/references/mechanical-rig.md`, is two comment lines |
| `bpy` in any SKILL.md | **zero.** 11 mentions total, all in shared references |
| Terms never used | three.js, WebGL, `export_scene.gltf`, Rigify, Line Art, Surface Deform, Corrective Smooth, Data Transfer, Lattice, Blender 5, bmesh, `modifiers.new`, `vertex_groups` |
| History | 15 commits, 2026-07-05 to 07-10. Skill count went 23 to 46 to 94 on one day (07-10, versions 1.2.0 and 1.3.0) |
| Popularity | 1,733 stars, 143 forks |

**How much is actionable.** The fair split:

- **Concrete numbers, useful as starting points:** about 15 tables. Bevel widths (`hard-surface`), PBR values
  (`realistic-style/references/pbr-values.md`), bake cage and margin (`texture-workflow`), cloth presets, light rigs
  with watts and Kelvin (`lighting/references/cinematic-light-rigs.md`), polycount and LOD budgets.
- **Node setups:** written as arrows, never as real nodes and sockets. Example, `geometry-nodes`: "Mesh Surface ->
  Distribute Points on Faces -> Instance on Points". That names the idea, not the wiring.
- **MCP call sequences:** none real. Every "MCP Integration" section is five generic lines such as "Create armature via
  MCP", "Query bone count and hierarchy". The table in `references/mcp-integration.md` says "Use MCP mesh/edit tools"
  and "Use MCP UV tools if supported". Those tools do not exist: the current server has nine tools and does all the work
  through `execute_blender_code`.
- **Everything else:** generic advice and art direction word lists. Whole contents of
  `genre-stealth/references/stealth-layout.md`: "Dark lanes vs lit killzones, vents/ledges, distractible props,
  camera/guard sight cones considered in geo."

The changelog calls these "Deep `references/` docs". The whole cel shader reference in `anime-style` is 4 bullets and
the proportion reference is a 5-row table.

**Evidence of real output: none.** No render, no `.blend`, no before and after, in the repo or on the site. The only
image on the site and in the repo is the banner. Issue #2 asks exactly this, "is there a with/without these skills
preview?", and is still open with no answer. `blender-director` opens with "A 15-year veteran Technical Art Director who
has shipped AAA games": that is a prompt persona, not a credential.

**The one trace of real use** is a single spaceship job. `references/reference-image-match.md` is the only document that
reads like experience, and it never got generalised: palette roles are "Hull light / Hull dark / Recess", the first
failure is "Entire ship white when animating", the sample feature is "QUADRILLION decal", and "hull" appears even in the
general render checklist. The API table in `docs/local_skill_development.md` comes from the same work and is real but
small and partly garbled.

## 2. Value for us, ranked

Baseline: `~/Desktop/blender-experiments/.claude/skills` is 15 skills, about 6,800 lines with references, built from
timestamped tutorials and tested on two heads with pixel gates. `anime-motion` and `lab/blender-walk` hold the motion
rules. `hero3d/notes` hold the Three.js character.

| # | Area | What it gives | Beyond what we know |
|---|---|---|---|
| 1 | **Cloth** | `cloth-sim`: presets table, pin groups, "Paint soft falloff: hard binary pins crease badly", "Disable self-collision first", "Pre-roll 20 to 60 frames", collide against a simplified body | **Small but real.** Our cloth notes are about curtains and a settle drape (`blender` skill, `05-07_clothes_hair_props.md`). No word on a garment on a moving rig, though `bake-targets.md` does list shape keys as a target |
| 2 | **Rigging and weights** | `rigging`: limit 4 influences, gradient weights at joints, test poses list; `humanoid-rig.md`: split the limb with a twist bone, "33% weight from upper, 66% from lower" | **Small.** The twist bone is one starting number for our open forearm twist (`body.md`). The rest we have, and there are no steps for painting or fixing weights |
| 3 | **Scene building** | `set-dressing` cluster method: pick a story beat, "3 to 7 props", 1 or 2 wear cues, stop. `environment-artist`: real room sizes (door 2.1 m, sill 0.9 m). `scene-assembly`: link vs instance vs append | **Small.** The cluster method is a nice rule for room plates. Rest is general game level art |
| 4 | **Camera** | Lens table, move table with emotion, name cameras and target empties | **Nothing new.** `reel-direction` is deeper |
| 5 | **Lighting** | Three point, Kelvin table, HDRI steps, rigs with watts. All for lit or PBR scenes | **Nothing new for toon.** The hero's light is a shader threshold. A fair starter if we ever render a lit 3D room, and `face-shading` already goes further |
| 6 | **Compositing** | Pass list, "Combined -> Exposure -> Balance -> Glare -> Vignette", grade rules | **Nothing new**, and it says MUST grade on AgX, which is wrong for us (section 3) |
| 7 | **Rendering** | Cycles sample table, pass table, EEVEE table | **Nothing new**, and the EEVEE table is out of date (section 3) |
| 8 | **Character modelling** | Head unit tables, edge loop minimums, "duplicate body faces for clothing base" | **Nothing new.** `mesh-topology`, `face-structure` and `blender-character` have counted loops and bpy recipes. Everything is realistic or game proportions; `anime-proportion.md` is 5 rows ("Eyes: Larger, simplified lids") |
| 9 | **Facial rigs** | 3-row table (bone, shape keys, hybrid), "Minimum game facial: jaw open, blink L/R, brow up/down" | **Nothing new.** `face-rig` has a 40-plus key set, drivers, correctives, lid arcs. The repo's ROADMAP lists "shape key + driver reference for facial rigs" as a future item, so by its own plan this is missing |
| 10 | **Hair** | Cards vs curves choice, card counts, atlas layout. Aimed at alpha cards for games | **Nothing new.** Names curves and geometry nodes but gives no steps for either; no Hair Nodes, no anime solid-clump hair. `face-hair` is 393 lines, `hair.md` runs real clumps and springs |
| 11 | **Animation** | Contact, down, pass, up; frame counts; five principles in one line each; combat timing | **Nothing new.** `leg-spec.md` is far ahead. No on-twos, no limited animation, no stepped timing, no smears, the things that make it read as anime. The combat frame table is a tidy starter if a fight ever comes |
| 12 | **Anime and toon shading** | `anime-style` 354 words: "2 to 4 value steps", "Shader Toon / ColorRamp on diffuse", four outline options by name | **Nothing new, and partly wrong** (section 3). No face normals, no face shadow map, no Line Art, no eye or hair shine. Our `toon.js`, `faceShadow.js`, `lineart.md` are far ahead of it |
| 13 | **Blender to Three.js (glTF)** | `export-pipeline` GLTF block, in full: "Format: GLB", "Include: Selected Objects", "Transform: +Y Up", "Compression: Draco". Plus the 4 influences line in `rigging` | **Effectively nothing.** No shape keys, normals, skin, action or material mapping. Three.js is never named. This is the part we need most |

**Other kinds of Blender work.** He asked what it holds across the board. If we ever do this work, these are the useful
parts, as a first checklist only:

- **Hard surface and props** (best part of the repo): `hard-surface`, `references/boolean-workflow.md`, `prop-artist`.
  Bevel tiers, cutter rules, "Bevel -> Boolean (bevel will be destroyed)", pivots, tris by camera distance.
- **Materials and baking:** PBR value tables, `texture-workflow` bake settings, `bake-troubleshooting.md` (a cause and
  fix table), ORM packing.
- **UVs:** seam rules, texel density formula, trim sheets.
- **Geometry Nodes:** pattern names and scatter densities only, nothing you can build from directly.
- **Vehicles, vegetation, retopology, sculpting:** reasonable checklists, `brush-guide.md` has strength values.
- **VFX and physics:** rule lists: keep the domain tight, approve motion at low resolution, bake before render.
- **Unity, Unreal, Godot, LOD, collision:** naming and import checklists. Of no use to us.
- **Horror, worlds, moods, genres, eras (about 48 skills):** one or two lines of art direction words each. A person
  could write these from memory. `horror-style` is the exception (corridor widths, lighting setups), but our horror rules
  are about sound and story.

## 3. Wrong or misleading

All checked against Blender 5.2 docs today unless marked. Sourabh runs 5.2.2. The repo says "Blender 3.0+" and never
mentions Blender 5.

**Toon, the part that matters:**
- `anime-style/references/cel-shader-setup.md`: "Diffuse -> ColorRamp (constant) 2 to 4 stops". A shader output cannot
  feed a ramp directly. It needs Shader to RGB, which the `anime-style` skill never mentions. Shader to RGB is
  **EEVEE only** (manual). Toon BSDF is **Cycles only** (manual). `anime-style` lists "Shader Toon / ColorRamp on
  diffuse" as "Fast Eevee/Cycles toon" and `stylized-style` says "Toon BSDF or Shader to RGB setups" without saying
  neither works in both engines.
- `stylized-style/references/npr-shaders.md`, "Cel Shader (Eevee/Cycles)": "Layer Weight or Fresnel -> ColorRamp". That
  depends on the view, not on the light, so it is a rim mask, not cel shading. Shadows would not move with the light.
- Same file, inverted hull: "backface culling off". The method needs it **on**: "a second material with backface culling
  turned on" (BNPR wiki). With it off the black shell covers the character. "Render as separate pass; composite over
  beauty" is also not how a hull works.
- `rendering/references/npr-rendering.md`: "Shadow mode: Half/Li-Sun for hard shadows". I could not find this setting in
  Blender. "Screen Space Reflections OFF" points at a setting that no longer exists (next section).
- AgX as the default: `compositing` MUST DO "Grade on view transform aware pipeline (AgX)" and `rendering` "AgX (Blender
  4+) or Filmic". Nothing says flat toon colours want Standard, which the manual describes as "Often used for
  non-photorealistic results". Our own test used "Standard view transform (colours match the art)"
  (`lab/blender-anime/README.md`).
- Toon results do not leave Blender. The glTF exporter reads Principled BSDF or Unlit (manual). `npr-shaders.md` only says
  "Bake NPR result to texture set", which does not give a light-reactive toon.

**Out of date:**
- `rendering` EEVEE table: "Screen Space Reflections", "Ambient Occlusion", "Bloom", "Shadow resolution", "Contact
  Shadows". `use_bloom`, `use_ssr`, `use_gtao`, `shadow_cube_size` are all gone from the current `SceneEEVEE` API, and
  the 4.2 notes say "Contact shadows have been removed". "Eevee Next (Blender 4+)" is listed as a third engine.
- `blender-modeler`: "Enable Auto Smooth with appropriate angle", also in `hard-surface` and `lowpoly-style`. Replaced by a
  modifier in 4.1. `docs/local_skill_development.md` admits it is removed, then says to use "`ShadeSmooth` with
  `use_auto_smooth=False`", which is garbled.
- `get_viewport_screenshot` is the core of every review loop. The current server's tool is `look`, and the repo
  `ahujasid/blender-mcp` now redirects to `mcp-for-blender`. The repo's own warning that names may differ is fair, but
  all its "MCP sequences" are stale.

**Misleading claims:**
- "Every skill executes directly in Blender via MCP": skills contain no code. The agent writes all of it from its own
  knowledge, so all the pack adds is the checklist.
- "AAA", "production pipeline", "not tutorials": no evidence, see section 1.
- `animation` MUST NOT "Export without action assigned to NLA": not true for glTF, where the default mode exports the
  active action as well as stashed ones (manual).
- `blender-modeler`: stack order is labelled "bottom to top" with Mirror first. In Blender the stack runs top to bottom
  and the first modifier is the top one. The order itself is fine; the label reverses it.

**Sloppy:**
- `isometric-style` says "54.736 / 30" and its own reference says "54.736 / 45". True isometric is camera X rotation 54.736, Z rotation 45.
- `blender-director` frontmatter has two `role:` keys. `dream-weirdcore-style` links a skill that does not exist
  (`surreal-mood`). The contributing rules require a Role Definition, Knowledge Reference and a "Use when" description;
  only 1 of 94 skills (`blender-director`) has them.
- `.mcp.json` runs `cmd /c uvx`, Windows only, so it fails on his Mac. Setup docs are PowerShell. QUICKSTART still says
  "Replace `arjun988` with your GitHub username".
- `references/mcp-tools.md` export sample hardcodes `C:/export/`.

**A real risk if installed.** `reference-analysis-template.md`: "Do not skip: even if the user says 'just fix it quickly'".
`blender-director`: MUST "Output production brief before modeling", set polycount budgets, name everything `SM_`, `COL_`.
All of it pushes game-asset habits and paperwork into our sessions. Triggers such as "camera", "hair", "cloth", "anime",
"character", "render" would also compete with `reel-direction`, `hair-wind`, `anime-motion`, `reel-art` and our Blender
skills. Open PR #1 says the same about installing 94 flat skills: it "floods" the client.

## 4. Recommendation: skip the install, copy six passages

MIT licence, so copying is fine. Copy these, and only these:

| Passage | From | Goes to |
|---|---|---|
| Pins: soft falloff, never hard binary; pin at collar, waistband, shoulder seam | `cloth-sim/references/pin-and-collide.md` | new notes for the tee test |
| Pre-roll 20 to 60 frames; simplified collider; self-collision off first; apply scale | `cloth-sim` | same |
| Presets table (quality, bending, mass) as starting values only | `cloth-sim/references/cloth-settings-presets.md` | same |
| Twist bone idea, 33/66 as a first guess | `rigging/references/humanoid-rig.md` | forearm twist item in `body.md` |
| "Each pass: change one major variable (material OR light OR camera), then screenshot" | `lookdev` | hero judge rounds. It fits our w5 and w6 reverts, where many changes at once caused damage |
| Story cluster: beat, 3 to 7 props, 1 or 2 wear cues, stop | `set-dressing` | `reel-direction` or room plate notes |

Keep the repo in mind as a first checklist if we ever build hard-surface props or bake textures. Nothing else.

### Using this on our hero

The plan in the brief was that Blender builds the bendable tee, hair and rig. **I would narrow that to the tee only, as a
test.** Reasons:

- The hair already works in code: 35 clumps with spring sway. glTF carries bones and morph targets, not springs, so the
  sway stays in JS whichever tool built the mesh.
- The rig exists: every joint in `body.md`, plus `shoulderHelper`, `teeLift` and `shoulderLift` bones, and the mesh is
  skinned in `body.js` with `addSkin`. Rebuilding it risks everything that scores 8 now, to fix two spots.
- What is open in `judge-w6.md`: "Arms 7" (the bent elbow is a round end), "Body in pose 7.5" (the `across` shoulder
  flap), and tee folds 7.5. Those are mesh quality and corrective shape problems, which is what Blender is good at.

**The key fact, which the repo does not mention:** Surface Deform, Cloth and other modifiers do not survive export. glTF
carries only bone skinning and morph targets. So Blender is the authoring tool, and everything has to end as weights plus
shape keys.

Test, one mesh, tee and sleeves only:

1. Build an armature by script with the same joint names and positions as `body.md`. Build the tee as a clean quad mesh
   with loops planned at the shoulder and armpit.
2. Weights: Transfer Weights from a body proxy, then smooth, Normalize All, Limit Total at 4. Three.js adds up 4 bones
   per vertex, confirmed in its `skinning_vertex` shader.
3. Leave Preserve Volume **off** while judging in Blender. It is quaternion skinning and Three.js is plain linear, so a
   good result in Blender would not match in the browser.
4. For each bad pose (`wave`, `across`, `armup`): pose the rig, get the shape by sculpting, or by a short cloth run using
   the pin, pre-roll and collider notes from the table above, then "Save as Shape Key".
5. Export GLB: `export_skins`, `export_influence_nb=4`, `export_morph=True`, `export_morph_normal=True`,
   `export_def_bones=True`. Shape keys and "Apply Modifiers" together need a check, since Blender refuses to apply
   modifiers on keyed meshes (`face-mouth` research notes).
6. Three.js: GLTFLoader, swap the material for our `toon()`, re-add the ink shell with the same skeleton. Drive morph
   weights from joint angles in JS: drivers do not export as drivers, only as sampled animation.
7. Gate: the same judge shots. Pass only if `wave` and `across` reach 8 with the current look unchanged. If not, stop and
   stay in code.

Known risks: the hard tapered fold shapes (`teeShapes`) and ink lines must be rebuilt or carried by morphs; the ink shell
needs the skinned normal (`body.md`, Phase 2 notes); this is a new handoff to maintain. Keep forearms and shins as rigid
pieces with caps. Rule 2 of `anime-motion` came from 2D cutouts, but plain linear skinning has the same habit at twisting
joints.

## 5. What we are still missing, and where it lives

**First, an honest point.** Our Blender runs did not stall on menu knowledge. The boards ended at "about 70-80 % matched"
(`SESSIONS.md`). The walk "felt like anime" and then stalled on scene fit (`fluidity-tools.md`). The face route stalled on
matching the master. No Blender how-to fixes that, this repo or any other. Production anime 3D looks right because of
per-shot hand work: edited normals, poses cheated to camera, timing on twos. That is why the two talks below matter more
than any manual page.

All links returned the page and matching content on 2026-11-04.

| Gap | Where it lives |
|---|---|
| **glTF handoff** (top gap). Shape key normals, influences, deformation bones only, rest pose, sampling, stashed actions. Note there: drivers on shape keys sample only if the mesh is a direct child of the armature | [glTF 2.0 manual](https://docs.blender.org/manual/en/latest/addons/scene_gltf2.html), [exporter API with exact option names](https://docs.blender.org/api/current/bpy.ops.export_scene.html), [glTF-Blender-IO](https://github.com/KhronosGroup/glTF-Blender-IO), [glTF spec](https://raw.githubusercontent.com/KhronosGroup/glTF/main/specification/2.0/Specification.adoc) |
| **Three.js side** | [SkinnedMesh](https://threejs.org/docs/pages/SkinnedMesh.html), [GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html), [OutlineEffect source](https://github.com/mrdoob/three.js/blob/dev/examples/jsm/effects/OutlineEffect.js) |
| **Anime characters on the web, solved as an open format:** toon material, spring bones, expressions on glTF. Worth reading even if we never use the format | [three-vrm](https://github.com/pixiv/three-vrm), [spring bone package](https://github.com/pixiv/three-vrm/blob/dev/packages/three-vrm-springbone/README.md), [VRM add-on for Blender](https://github.com/saturday06/VRM-Addon-for-Blender), [what VRM is](https://vrm.dev/en/vrm/vrm_about/) |
| **Clothes that bend on a rig.** Weights, then corrective shapes | [Transfer Weights, Limit Total, Normalize All](https://docs.blender.org/manual/en/latest/sculpt_paint/weight_paint/editing.html), [Save as Shape Key](https://docs.blender.org/manual/en/latest/modeling/modifiers/introduction.html), [Shape Keys](https://docs.blender.org/manual/en/latest/animation/shape_keys/index.html), [Surface Deform](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/surface_deform.html), [Smooth Corrective](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/corrective_smooth.html), [Armature modifier (Preserve Volume)](https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/armature.html), [Cloth](https://docs.blender.org/manual/en/latest/physics/cloth/index.html) |
| **New simulation nodes in the 5.2 manual.** Not in our skills or this repo, untested. Results would still need baking to shape keys | [Cloth Dynamics](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/simulation/cloth_dynamics.html), [Hair Dynamics](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/simulation/hair_dynamics.html), [Hair Nodes](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/hair/index.html) |
| **How production anime 3D gets its look.** Start here | [Guilty Gear Xrd GDC talk (YouTube)](https://www.youtube.com/watch?v=yhGjCzxJV3E), [same on GDC Vault](https://www.gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The), [B-water, Blender pipeline for an anime TV series](https://conference.blender.org/2024/presentations/1979/) |
| **Toon normals and outlines.** Normals edited in Blender travel as plain vertex normals | [BNPR wiki](https://bnpr.gitbook.io/bnpr), [inverse hull](https://bnpr.gitbook.io/bnpr/outline/inverse-hull-method), [normal spherizing](https://bnpr.gitbook.io/bnpr/shaders/toon-shading-nbpr-abnormal-normal-sphering), [Data Transfer (custom normals)](https://docs.blender.org/manual/en/latest/modeling/modifiers/modify/data_transfer.html) |
| **Blender-only toon, for renders** | [Shader to RGB](https://docs.blender.org/manual/en/latest/render/shader_nodes/color/shader_to_rgb.html), [Toon BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/toon.html), [Line Art](https://docs.blender.org/manual/en/latest/grease_pencil/modifiers/generate/line_art.html), [Displays and Views (Standard vs AgX)](https://docs.blender.org/manual/en/latest/render/color_management/displays_views.html) |
| **Real rigs to learn from** | [Rigify manual](https://docs.blender.org/manual/en/latest/addons/rigify/index.html), [automatic weights and bone heat](https://docs.blender.org/manual/en/latest/animation/armatures/skinning/parenting.html), [Advanced Facial Rigging course](https://studio.blender.org/training/facial-rigging/), [Sprite Fright characters](https://studio.blender.org/projects/sprite-fright/characters/). Blender Studio material is largely behind a subscription: spending, so his call. CloudRig would be worth a look but its link did not load, so it is unverified |
| **Rigged base body** (already in `body.md`) | [Quaternius Universal Base Characters](https://quaternius.com/packs/universalbasecharacters.html) |
| **Current MCP tools** | [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) |

Next step, if he agrees: run the tee test in section 4, reading the glTF manual page and the Guilty Gear talk first. Our
own `blender-experiments` skills remain the Blender reference; add a `gltf-handoff` note there once the test gives real
results.

Repo: github.com/arjun988/blender-skills, commit 8f778d2 (v1.3.0, 2026-07-10). Open items: issue #2, PR #1.
