# Open-source building blocks for the 3D anime hero (2026-11-04)

Question (Sourabh): build the hero3d character (`lab/code-animation/hero3d`) on top of existing free and open-source
projects, then animate him (speak, blink, walk, wave, handshake) and render to MP4 through HyperFrames.
Earlier tool notes: `docs/research/code-animation-threejs.md` (not repeated here).

## Two constraints that decide the ranking

1. **Code-only rule.** `hero3d/AGENTS-BRIEF.md` forbids downloaded models and image files. So every layer below is
   split into **(A) code libraries we can adopt now** without breaking the rule, and **(B) asset bases** (models,
   motion files) that only become usable if Sourabh relaxes the rule. Layer 1 (whole characters) is almost all (B).
2. **Seekable by time vs stateful.** HyperFrames seeks with `hf-seek` and samples frames in parallel, so anything that
   depends on the previous frame (verlet springs, delta-driven loops, live audio analysers, iterative IK seeded from
   the last pose) gives wrong or non-repeatable frames. Rule: **stateful things are baked once at load** (simulate
   0..T at a fixed dt in order, record bone quaternions and morph influences into an `AnimationClip`), then every
   frame is `mixer.setTime(t)`. Every row below is marked **stateless**, **bake first**, or **unusable headless**.

## Recommended stack (ranked)

1. **Keep our own code-built body, put pixiv three-vrm's parts on it (MIT, 2.3k stars, pushed 2026-10-22).**
   - `@pixiv/three-vrm-materials-mtoon`: `new MToonMaterial(params)` works on any mesh with no VRM file (confirmed in
     its `feature-test.html`). Gives anime two-tone shade with shade colour, shading shift/toony, rim, matcap, and
     inverted-hull outlines (clone material, `isOutline = true`, `BackSide`, two geometry groups over one buffer).
     This is the single biggest code-only reuse: it can replace or back our `src/toon.js`. Stateless.
   - `@pixiv/three-vrm-springbone`: `new VRMSpringBoneJoint(boneA, boneB, {hitRadius})` on plain Object3D bones, no
     VRM needed (confirmed in its `single.html`). Use it for hair spikes, fringe strand, tee hem, sleeve cuffs.
     Verlet (`_prevTail`/`_currentTail`), so **bake first**.
   - `@pixiv/three-vrm-core` expression/lookAt ideas: name our morph targets after VRM presets (aa, ih, ou, ee, oh,
     blink, blinkLeft, blinkRight, happy, angry, sad, relaxed, surprised) so any later VRM tooling fits.
2. **Face: our own procedural morph targets** (vertex displacement functions on our head geometry, written into
   `geometry.morphAttributes.position`). No library generates anime morph targets; this is our work. Eyes stay
   CanvasTexture or flat geometry with an iris/pupil UV offset (lookAt by texture, as VRM "expression lookAt" does).
3. **Lip sync for Hindi: phone alignment, not letter rules.** Montreal Forced Aligner (MIT) with the `hindi_cv`
   dictionary aligns our final ElevenLabs take into timed phones; a small table maps phones to our 5 vowel mouths
   + closed (M/B/P) + F/V. Fallback: Rhubarb Lip Sync `-r phonetic` (MIT, language independent, less precise).
   For a text-only route, write `lipsync-hi.mjs` using TalkingHead's `lipsync-bn.mjs` (Bengali, Brahmic script, about
   350 lines: matras, virama, inherent vowel with word-final drop) as the template. All three produce a timed list,
   which becomes a morph-target `AnimationClip`: stateless.
4. **Ink lines:** MToon outline (inverted hull) for silhouettes, plus a depth+normal edge pass for inner creases
   (three.js `SobelOperatorShader` / `tsl/display/OutlineNode.js`, or Omar Shehata's `webgl-outlines`, MIT, 415 stars).
   Anti-alias with `SSAARenderPass` (stateless), never `TAARenderPass` (frame history).
5. **Body motion:** three.js `AnimationMixer` + `SkeletonUtils.retargetClip` + `CCDIKSolver` (all in our installed
   three 0.181.2). Hand-key wave, blink, handshake, idle breathing as code clips (stateless). For a walk, either a
   procedural cycle in code or (if the rule is relaxed for motion data only) **Quaternius Universal Animation
   Library, CC0, 120+ clips, GLB**, retargeted onto our skeleton. IK solved once per frame from the clip pose (not
   from last frame's result) is stateless; otherwise bake.
6. **Render:** everything ends as clips seeked by `mixer.setTime(t)` in the `hf-seek` handler (HyperFrames three
   adapter contract). Springs and any sim pre-baked at load.

Why this stack: it keeps the hero ours (code-only, no imported face that looks like everyone's VRoid), but the hard
parts that already exist in mature MIT code (toon shader, outlines, spring physics, mixer, retarget, IK) are reused,
and the Hindi mouth problem is solved from audio phones instead of English spelling rules.

**If Sourabh relaxes the code-only rule** (option worth a test, his call): the fastest path to a full rigged anime
body with face blendshapes is a VRM made in VRoid Studio (free, not open source; pixiv's own preset parts are not CC0,
guidelines say check terms) or a CC0 VRM from ToxSam's Open Source Avatars registry (100Avatars series CC0; style not
verified, browse opensourceavatars.com before counting on an anime look). Either loads with `three-vrm` and gets MToon, springs, expressions and
VRMA animation for free. Risk: generic VRoid face, and it is no longer "built in code".

## Layer tables

Mature = stars and last push from the API (2026-11-04). Determinism column per constraint 2.

### 1. Whole character bases (all are assets: type B)

| Project | Licence | Maturity | What we would reuse | Determinism | Verdict |
|---|---|---|---|---|---|
| [ToxSam Open Source Avatars](https://github.com/ToxSam/open-source-avatars) registry of VRMs | Per collection: 100Avatars CC0, most CC0, VIPE Heroes CC-BY; registry CC0 | 108 stars, 2026-02 | A CC0 VRM as a rig/expression reference or test body | n/a | Best CC0 VRM pool; style not verified |
| [Quaternius Universal Base Characters](https://quaternius.com/packs/universalbasecharacters.html) | CC0 | active; free tier is 60 to 70% of pack | 6 bodies (incl. Teen male), humanoid rig, 20 hairstyles, glTF | n/a | Good rig/proportion reference; no face shape keys stated |
| VRoid Studio (pixiv) | Free, closed source; output is yours, pixiv presets not CC0 | mature | Make a VRM anime body with visemes A/I/U/E/O, blink, springs | n/a | Fastest full rig; breaks code-only and "free and open" rule |
| pixiv VRoid AvatarSample A to C | Own conditions of use (not CC0) | n/a | none | n/a | Avoid for our brand |
| [Seed-san](https://github.com/vrm-c/vrm-specification/tree/master/samples) (vrm-c VRM 1.0 sample) | VRM Public License 1.0 per secondary source; terms inside the file | spec repo 345 stars, 2026-10 | Test file for MToon/springs/expressions | n/a | Test only |
| `VRM1_Constraint_Twist_Sample.vrm` (three-vrm examples) | not stated | in three-vrm repo | Test file | n/a | Test only |
| [MPFB2](https://github.com/makehumancommunity/mpfb2) (MakeHuman for Blender) | Code GPL-3.0, assets CC0 | 682 stars, 2026-10-24 | Realistic human base, game rigs | n/a | Realistic, Blender-side; low |
| [Google GNM Head](https://github.com/google/GNM) | Apache-2.0 | released 2026-07 | 253 identity + 383 expression components as morph targets | n/a | Realistic head; pattern reference only |
| [M3-org CharacterStudio](https://github.com/M3-org/CharacterStudio) | Code MIT; asset packs separate, licence not stated | 370 stars, 2026-08 | Part-swap VRM assembler UI | n/a | Low |
| Procedural anime character generator in JS | none found | n/a | n/a | n/a | Gap: nothing mature exists; our hero3d is that project |

### 2. Toon rendering (code: type A)

| Project | Licence | Maturity | What we would reuse | Determinism | Verdict |
|---|---|---|---|---|---|
| [`@pixiv/three-vrm-materials-mtoon`](https://github.com/pixiv/three-vrm/tree/dev/packages/three-vrm-materials-mtoon) | MIT | 2.3k stars (monorepo), 2026-10-22; WebGPU `MToonNodeMaterial` (r167+) | `MToonMaterial` on our meshes: shade colour, toony, rim, matcap, hull outline | stateless | **Adopt** |
| three.js `MeshToonMaterial` + gradientMap | MIT | core | Simple 2 to 3 step cel | stateless | What `toon.js` can stay as |
| three.js `effects/OutlineEffect.js` | MIT | core | Inverted-hull outline for every mesh in one call | stateless | Alternative to MToon outline |
| three.js `SobelOperatorShader`, `tsl/display/OutlineNode.js`, `postprocessing/OutlinePass.js` | MIT | core | Edge pass for inner lines (Sobel); OutlinePass is a selection glow, not ink | stateless | Sobel/OutlineNode yes, OutlinePass no |
| [OmarShehata/webgl-outlines](https://github.com/OmarShehata/webgl-outlines) | MIT | 415 stars | Depth + normal edge detection post pass, three.js version | stateless | **Adopt** for crease lines |
| [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) | Zlib | 2.9k stars, 2026-11-01 | EffectComposer, SMAA, its OutlineEffect (selection style) | stateless except temporal effects | Optional |
| SDF face shadow (Genshin style): [Godot anime face shader](https://godotshaders.com/shader/anime-style-face-shader/), [URPSimpleGenshinShaders](https://github.com/NoiRC256/URPSimpleGenshinShaders) | per page (check) | references | Math: compare a face shadow map with light angle using head forward/right vectors | stateless | Port to a ShaderMaterial; no three.js repo exists. Code-only: we can draw the SDF map in a CanvasTexture |
| Normal editing for anime faces | technique | n/a | Override head normals toward a sphere/ellipsoid so cel shadow on the face is clean | stateless | Do it in code on our head geometry |

### 3. Face, expressions and lip sync

| Project | Licence | Maturity | What we would reuse | Determinism | Hindi | Verdict |
|---|---|---|---|---|---|---|
| Our procedural morph targets (VRM preset names) | ours | n/a | aa ih ou ee oh, blink L/R, happy, sad, surprised, brows | stateless (clip) | n/a | **Adopt** |
| [Montreal Forced Aligner](https://montreal-forced-aligner.readthedocs.io/) + [`hindi_cv` dictionary](https://mfa-models.readthedocs.io/en/latest/dictionary/Hindi/Hindi%20CV%20dictionary%20v2_0_0.html) | MIT | mature (MFA 3.x) | Phone-level timing of our final audio plus the script text; offline Python | stateless output | Yes: phones from a Hindi dictionary (Epitran phone set); acoustic model name to confirm at install | **Adopt** as primary |
| [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | MIT (LICENSE.md; API shows NOASSERTION only because of the third-party list: BSD/Boost/MIT) | 2.7k stars, 2026-06 | CLI: audio to mouth shapes A to F (+G, H, X), JSON/TSV output | stateless output | `-r phonetic` is language independent but less precise; the README does not say `-d` dialog text helps the phonetic recognizer | Fallback / quick test |
| [TalkingHead](https://github.com/met4citizen/TalkingHead) | MIT (test-app avatars and animations have own terms) | 1.7k stars, 2026-10-30 | Needs GLB with Mixamo rig + ARKit 52 + 15 Oculus visemes; no native VRM (Blender conversion guide). `speakAudio({audio, words, wtimes, wdurations})` or `visemes, vtimes, vdurations` | Own rAF loop; `avatarOnly` + `head.animate(dt)` is delta-driven: **bake first**, fixed-dt stepping untested | Modules en, de, fr, pt_br, fi, lt, bn; no Hindi. `lipsync-bn.mjs` (~350 lines, Brahmic script rules) is the template for a `lipsync-hi.mjs` | Borrow viseme set and the bn rule structure, not the runtime |
| [OliverA100/face-to-voice](https://github.com/OliverA100/face-to-voice) | Code MIT; head GNM Apache-2.0; hair 223 of 228 HairCS CC BY-NC (unusable), 4 CC BY-SA, 1 MIT | 3 stars | Pattern: statistical head exported as glTF morph targets in React Three Fiber; recorded-audio lip sync with forced alignment (tool not named) fixing ElevenLabs timestamps that drift about 0.2 s; closures and vowels snapped to audio | its own runtime | English letter rules only; README: other languages are "mouthed as if it were English" | Reference only (realistic head, English) |
| [wawa-lipsync](https://github.com/wass08/wawa-lipsync) | MIT | 214 stars, 2025-11 | Live Web Audio AnalyserNode viseme guess | **unusable headless** (polls live playback each rAF) | language agnostic but crude | Skip |
| three-vrm expressions (`@pixiv/three-vrm-core`) | MIT | as above | Preset names and expression manager (override blink while talking) | stateless if driven by clip values | n/a | Copy the naming and override idea |
| ElevenLabs "with timestamps" character times | our plan | n/a | Character timings of our own take | stateless | Devanagari graphemes; about 0.2 s drift per face-to-voice | Use only to cross-check MFA |

Why not letter rules for Hindi: our scripts are romanized Hinglish for Sourabh and ElevenLabs reads Devanagari or
Latin; English letter-to-sound rules (TalkingHead en, face-to-voice) mis-mouth both. Aligning the actual audio to
Hindi phones is the only route that follows what the voice really said, including schwa deletion.

### 4. Body animation

| Project | Licence | Maturity | What we would reuse | Determinism | Verdict |
|---|---|---|---|---|---|
| three.js `AnimationMixer`, `AnimationClip`, `KeyframeTrack` | MIT | core | All our keyed motion (wave, nod, blink, handshake, breathing) | stateless with `setTime` | **Adopt** |
| three.js `SkeletonUtils.retarget / retargetClip` | MIT | core, in 0.181.2 | Map any humanoid clip onto our bone names | stateless after retarget | **Adopt** |
| three.js `CCDIKSolver` | MIT | core | Foot plant, hand to hand (handshake), reach | stateless if each frame starts from the clip pose; else bake | **Adopt** |
| [closed-chain-ik-js](https://github.com/gkjohnson/closed-chain-ik-js) | Apache-2.0 | 329 stars, 2026-10-22 | Stronger multi-goal IK (both feet + hands) | iterative: bake | Later, if CCD is not enough |
| [Quaternius Universal Animation Library](https://quaternius.com/packs/universalanimationlibrary.html) | CC0 | active; free tier 60 to 70% | 120+ humanoid clips (walks, idles, gestures), GLB/FBX | stateless (clip) | **Best motion data** (type B) |
| [CMU Graphics Lab mocap](http://mocap.cs.cmu.edu/) (BVH via [meshula/cmu-mocap](https://github.com/meshula/cmu-mocap)) | Free for all uses (CMU page not fetched, TLS error; wording via the UPenn mirror) | classic, 2,500+ takes | Realistic walks, handshakes | stateless (clip), needs cleanup | Good backup; avoid the 4TU FBX conversion (CC BY-NC) |
| Bandai Namco Research Motiondataset | CC BY-NC 4.0 (some reports say NC-ND) | n/a | n/a | n/a | **Excluded** (non-commercial) |
| VRoid official 7 VRMA motions (BOOTH) | terms not retrieved | n/a | greeting, peace sign, poses | stateless | Check BOOTH terms before use |
| `@pixiv/three-vrm-animation` | MIT | in three-vrm | Load .vrma clips onto VRM humanoids | stateless | Only if we go VRM |
| Mixamo | free with Adobe account, closed | mature | auto-rig + clips | stateless | Not open source and needs a login: Sourabh's call |
| [Kalidokit](https://github.com/yeemachine/kalidokit) | MIT | 5.7k stars, officially deprecated | MediaPipe landmarks to VRM rotations (video to motion) | offline possible | Skip (deprecated) |

### 5. Hair and cloth motion

| Project | Licence | What we would reuse | Determinism | Verdict |
|---|---|---|---|---|
| `@pixiv/three-vrm-springbone` | MIT | `VRMSpringBoneJoint` chains on code-built hair spikes, fringe strand, hem, cuffs; sphere/capsule/plane colliders (head, shoulders) | verlet: **bake first** | **Adopt** |
| TalkingHead `dynamicbones.mjs` | MIT | Alternative spring bones | delta-driven: bake | Skip (springbone is better documented) |
| three.js examples `physics/` (Ammo, Jolt, Rapier) | MIT wrappers; engines MIT/Apache | Real cloth or rigid sims | stateful: bake | Overkill for a tee; skip unless a flag or scarf is needed |
| Hand-keyed secondary motion (sine lag on bone chains as a pure function of time) | ours | Hair sway, sleeve flutter with no sim | stateless | Cheapest; enough for most shots |

### 6. Rendering to MP4 (HyperFrames three adapter)

| Item | Status | What to do |
|---|---|---|
| `AnimationMixer.setTime(t)` | stateless | Call in the `hf-seek` handler for every mixer |
| Spring bones, TalkingHead loop, physics, iterative IK | stateful | At load: `reset()`, step 0..T at fixed dt (1/60 s or the render fps) in order, record into an `AnimationClip`; seek that |
| `THREE.Clock`, `requestAnimationFrame`, `setAnimationLoop`, `performance.now` | conflict | Never drive render motion; three-vrm examples use `clock.getDelta()`, replace with baked time |
| wawa-lipsync (live AnalyserNode) | conflict | Unusable headless |
| `TAARenderPass`, motion blur with history, any temporal post effect | conflict | Use `SSAARenderPass` or MSAA |
| Asset loading | rule | Load and bake before the first seek; `data-duration` on the root |

## The three.js morph-target face example, how it is made

[webgl_morphtargets_face.html](https://threejs.org/examples/webgl_morphtargets_face.html) is **loaded from a model
file, not generated by code**. It loads `examples/models/gltf/facecap.glb` with `GLTFLoader`, configured with
`KTX2Loader` (compressed textures) and `MeshoptDecoder` (compressed geometry). The morph targets live on the child mesh
`mesh_2` (`morphTargetDictionary`, `morphTargetInfluences`), with names prefixed `blendShape1.` (an ARKit-style
blendshape set; exact count not verified). An `AnimationMixer` plays the one clip baked in the file (recorded face
capture), and a lil-gui panel adds one 0 to 1 slider per morph target bound to `morphTargetInfluences`. The page
credits the model to Face Cap (bannaflak.com/face-cap); no licence for the asset is stated in the repo folder or page.
So: reuse the technique (named morph targets + mixer clip + sliders for authoring), not the file.

## Open checks before building

- MFA: confirm the Hindi acoustic model name at install (`mfa model download acoustic --help`); test on one real take.
- Rhubarb phonetic on one Hindi line, compared with MFA, to see if the cheaper tool is good enough.
- Bake helper: one small module (`bakeSprings(manager, duration, fps)` returning an AnimationClip) shared by all parts.
- Code-only rule vs Quaternius motion data: ask Sourabh only if the code walk fails.

## Sources

- pixiv/three-vrm (MIT; packages list; MToon `feature-test.html`; springbone `single.html`, `VRMSpringBoneJoint.ts`): https://github.com/pixiv/three-vrm
- VRM spec samples: https://github.com/vrm-c/vrm-specification/tree/master/samples ; VRM Public License: https://vrm.dev/en/licenses/1.0
- VRoid Studio guidelines: https://vroid.com/en/studio/guidelines ; OGA note on VRoid samples: https://opengameart.org/content/vroid-studio-cc0-models ; VRMA pack news: https://vroid.com/en/news/6HozzBIV0KkcKf9dc1fZGW
- ToxSam Open Source Avatars: https://github.com/ToxSam/open-source-avatars
- Quaternius: https://quaternius.com/packs/universalbasecharacters.html , https://quaternius.com/packs/universalanimationlibrary.html
- MPFB2 and licence files: https://github.com/makehumancommunity/mpfb2
- Google GNM Head: https://github.com/google/GNM , https://huggingface.co/google/gnm-v3
- CharacterStudio: https://github.com/M3-org/CharacterStudio
- three.js face example: https://threejs.org/examples/webgl_morphtargets_face.html , source https://github.com/mrdoob/three.js/blob/dev/examples/webgl_morphtargets_face.html
- three.js addons checked in local `node_modules/three` 0.181.2 (CCDIKSolver, SkeletonUtils, OutlineEffect, OutlineNode, SobelOperatorShader, SSAA/TAA passes, physics wrappers)
- webgl-outlines: https://github.com/OmarShehata/webgl-outlines ; pmndrs/postprocessing: https://github.com/pmndrs/postprocessing
- SDF face shadow references: https://godotshaders.com/shader/anime-style-face-shader/ , https://github.com/NoiRC256/URPSimpleGenshinShaders
- Rhubarb Lip Sync and LICENSE.md: https://github.com/DanielSWolf/rhubarb-lip-sync
- TalkingHead (README, modules folder, lipsync-bn.mjs): https://github.com/met4citizen/TalkingHead
- face-to-voice: https://github.com/OliverA100/face-to-voice
- wawa-lipsync: https://github.com/wass08/wawa-lipsync
- MFA Hindi dictionary: https://mfa-models.readthedocs.io/en/latest/dictionary/Hindi/Hindi%20CV%20dictionary%20v2_0_0.html
- CMU mocap: http://mocap.cs.cmu.edu/ ; FBX conversion (CC BY-NC): https://data.4tu.nl/datasets/0448aab2-3332-449f-a8e2-d208cb58c7df
- Bandai Namco motion dataset: https://github.com/BandaiNamcoResearchInc/Bandai-Namco-Research-Motiondataset
- closed-chain-ik-js: https://github.com/gkjohnson/closed-chain-ik-js ; Kalidokit: https://github.com/yeemachine/kalidokit
- HyperFrames three adapter: `~/.claude/skills/hyperframes-animation/adapters/three.md`
