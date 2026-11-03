# The anime face and character: is there an "anime GNM"? (2026-11-04)

Question (Sourabh): "If a realistic 3D head can be generated and animated in the browser (OliverA100/face-to-voice:
Google GNM head as glTF morph targets in Three.js, sliders, expressions, TalkingHead lip sync), then an anime-style
one must be possible too. Find the solution."

Scope: the anime FACE and character creation only. The general stack (three-vrm, MToon, spring bones, outlines,
mixer, MFA lip sync for Hindi, baking for HyperFrames) is in `docs/research/open-source-anime-character.md` and is
not repeated here.

## Direct answer

**Yes, an anime head that moves in the browser is possible, but not the way face-to-voice did it, and the premise
does not transfer.** face-to-voice works because a statistical head model already exists: GNM Head (Apache-2.0)
was built from scans of real heads, so "shape sliders" are just its principal components baked into glTF morph
targets. **No equivalent exists for anime faces with a licence we may use.** No anime 3D morphable-model paper
exists; the nearest are RaBit (cartoon bodies, no licence file), CHARM (anime hair, CC BY-NC-SA, non-commercial),
and the anime datasets (PAniC-3D VRoid set, Anime3D, Anime3D++) whose VRM files the authors themselves say cannot
be redistributed. Open "VRoid-like" creators are either part-swap assemblers with no face sliders (CharacterStudio)
or tainted by AGPL base meshes (Hamr via MB-Lab). Image-to-3D for anime (StdGEN, CharacterGen) gives a body you
could rig, but the face comes out as a blurry painted texture and the best model's checkpoints are research-only.

**Best route: build our own small "anime GNM" in code, which hero3d is already half doing, and add the four
tricks that pro anime 3D uses for faces** (edited shading normals, an SDF face shadow map, eyes as a surface patch
with gaze by UV offset, and mouths as atlas swaps or morphs) plus camera-angle morphs for the 3/4 view. Why: an
anime face is not statistical, it is a handful of designed shapes and cheats. Every one of those cheats has a
small open implementation (MIT/CC0) we can port into a ShaderMaterial, and the result stays code-only, ours, and
on model in every frame.

## Ranked routes

| # | Route | What we reuse | Cost | Risk |
|---|---|---|---|---|
| 1 | **Code-built parametric anime head + pro face tricks** (recommended) | Our SDF head (`hero3d/src/parts/head/sdf.js`) as the shape space; morph targets named after VRM presets; MToon `shadingShiftTexture` idea (VRM spec); Godot "Anime Style Face" shader (MIT) for the SDF face shadow; Godot anime eye shader (CC0) and AnimuEyes (Unlicense, already ported in `eyeShader.js`); URPSimpleGenshinShaders face-map logic (MIT); VRM `textureTransformBinds` pattern for mouth/eye atlases | 3 to 6 focused days for face only; zero money; runs on the Mac | The 3/4 view: a hand-made face can look like "another boy" when turned. Mitigated by angle-driven morphs (below). Quality ceiling is our taste, not a model's |
| 2 | **CC0 VRoid sample avatar as a study object and benchmark** (not as our hero) | VRoid Project released its early sample models as CC0 (Sendagaya Shibu = AvatarSample_D, Sendagaya Shino, Sakurada Fumiriya; per a BOOTH redistribution page quoting VRoid help: "all models are CC0"). Load one VRM in `three-vrm` to read how a production anime face is built: eye planes, iris/highlight layers, face mesh topology, the A/I/U/E/O and blink morphs | Half a day; download of a few MB (ask) | Breaks the code-only rule if used as the hero, and the face is the generic VRoid face. Use it to measure ours against, then delete. Verify CC0 on the VRoid Hub page of the exact model first |
| 3 | **Image-to-3D (StdGEN) as a shape reference only** | StdGEN (code Apache-2.0) outputs separate body, clothes and hair meshes in A-pose in about 3 minutes; UniRig (MIT, code and weights) can add a skeleton | Needs a full-body A-pose turnaround of the hero first (ChatGPT reference sheet), then a CUDA GPU: Modal credit or one of the seven public HF Spaces | Checkpoints "for research purposes only" (README) despite the apache-2.0 tag on HF: not usable for a commercial brand until the authors clarify. Face is a soft painted texture, no blendshapes, so the face work of route 1 is still needed. Breaks code-only. Trained on VRoid Hub models (data cannot be redistributed) |

Recommendation: do route 1. Spend half a day on route 2 only if the 3/4 face stalls, to see a working anime face
mesh from the inside. Skip route 3 for the hero; at most try one HF Space run to see what it gives.

---

## 1. Is there an anime equivalent of GNM?

**No.** What exists, checked:

| Candidate | What it is | Licence (verified where marked) | Use for us |
|---|---|---|---|
| GNM Head v3 (in face-to-voice) | Realistic statistical head, 253 identity + 383 expression components, baked to glTF morph targets | Apache-2.0 (face-to-voice README); face-to-voice code MIT (API verified) | Pattern only: "linear model = exact morph targets, sliders write morph weights". We copy the pattern, not the head |
| RaBit / 3DBiCar (CVPR 2023) | Parametric cartoon BODY model (1,500 topology-consistent cartoon bipeds, linear blend shapes) | No licence file (API: none) | Unusable; also bodies, not anime faces |
| CHARM (2025) | Parametric anime HAIR as control-point hair cards, 37K AnimeHair dataset | CC BY-NC-SA 4.0 (arXiv page) | Non-commercial: unusable. The idea (hair as a few control-point cards) matches our hair clumps |
| AnimeCeleb (2021) | Dataset of rendered anime heads with 3DMM-style pose parameters | Dataset terms, research | Not a mesh model |
| M3-org CharacterStudio | Web VRM avatar builder: drag-drop VRM/textures, colour picker, part swap from asset packs, VRM/GLB export, optimizer | Code MIT (API verified); sample asset repo has no licence (API: none) | No face sliders or face blendshape tools; it assembles parts others made. Not a face solution |
| Hamr (hrabanazviking) | "Open-source parametric 3D anime character forge", headless Blender, YAML spec, VRM 1.0 out, 11 stars | README says MIT (API: NOASSERTION); credits **MB-Lab** base mesh | **Licence trap.** MB-Lab `license.txt`: data and meshes AGPL-3.0, and "the default license for models generated by the software is AGPL 3". AGPL is not on our list. Also young and unproven |
| MB-Lab, MPFB2 (MakeHuman) | Realistic human creators with sliders | MB-Lab code GPL-3, data AGPL-3 (read); MPFB2 API: NOASSERTION | Realistic, not anime; licence not on our list |
| VRoid Studio | The de facto anime avatar creator (sliders, hair painting, VRM out) | Free but closed source | Breaks "free and open-source tools only" |
| VRoid CC0 sample models | Finished anime VRMs with expressions and visemes | CC0 (secondary source quoting VRoid help) | Route 2: study and benchmark |
| Commercial: Neural4D AnimeArt, Charakuru (source-available, depends on paid Tripo) | Image to rigged VRM | Paid / not open | Out |

Why none exists: realistic heads are statistical (scan many people, average). Anime faces are designed: big flat
eye shapes, a nose that is a line, a jaw that changes per angle. Studios build each face by hand plus per-shot
cheats. So the "slider model" for anime is something we write: a parametric SDF head (we have it) whose parameters
are the sliders, plus morph targets computed in code.

**How to make our "anime GNM-lite" (route 1, shape side):**
- Sliders = the existing `HEAD_SHAPE` tunables in `sdf.js` (cranium, jaw, chin, cheek). For animation, every
  expression or angle cheat becomes a morph target computed in code: evaluate the SDF with the parameter changed,
  project the same vertices onto the new surface, store the displacement in `geometry.morphAttributes.position`.
  This is exactly face-to-voice's mechanism (linear morphs, weights from sliders), but our basis is designed, not
  learned.
- Name the morphs after VRM presets (`aa, ih, ou, ee, oh, blink, blinkLeft, blinkRight, happy, angry, sad,
  relaxed, surprised, neutral`) so later VRM tooling and our lip-sync clips fit without renaming.

## 2. Image-to-3D for anime characters

| Model | Output | Code licence | Weights licence | Hardware | Notes |
|---|---|---|---|---|---|
| **StdGEN** (CVPR 2025, Tencent AI Lab + Tsinghua) | A-pose character split into body, clothes, hair ("semantic decomposed"), hollow clothing meshes; about 3 min | Apache-2.0 (API) | HF tag apache-2.0, **but README: "Our released checkpoints are also for research purposes only."** Treat as research-only | CUDA 11.8, PyTorch 2.1, xformers; no VRAM figure published; `--low_vram` flag offloads; not Mac. Modal (A10G/A100) or HF Space | User study: preferred over CharacterGen 82.4% vs 4.0%. Paper does not claim face quality; precision "limited" by FlexiCubes and memory. README: trained on full-body images, half-body input gives "suboptimal results" |
| CharacterGen (SIGGRAPH 2024, VAST) | Single image to A-pose multiview, then one fused mesh | Apache-2.0 (API) | Apache-2.0 (HF) | CUDA | Clean licence, but StdGEN's paper reports "low geometric and texture fidelity" and black artifacts; hair and clothes stick to the body (bad for rigging) |
| PAniC-3D (CVPR 2023) | Anime portrait to radiance field (head) | **No licence file** (API) | n/a | CUDA | Unusable as-is |
| DrawingSpinUp (SIGGRAPH Asia 2024) | Drawing to textured 3D, rigged via Mixamo | **No licence file** (API) | n/a | CUDA + Mixamo (Adobe account) | Unusable; Mixamo is a closed service |
| SOAP (2025) | Stylized portrait (incl. anime) to rigged FLAME-topology head with eyes, teeth | **No licence** (API); paper: "for research purposes" | research | CUDA | FLAME rig is realistic-face topology; unusable |
| Make-It-Vivid (CVPR 2024) | Text to textures for RaBit cartoon bodies | **No licence** (API) | n/a | CUDA | Unusable |
| AniGen (2026) | Single image to mesh + skeleton + skin weights | No code found | n/a | n/a | Watch only |
| TRELLIS (Microsoft) | Generic image to 3D, one mesh | MIT | MIT (HF) | CUDA (VRAM not checked) | Not anime-aware, not layered; possible shape reference |
| Hunyuan3D-2 | Generic image to 3D | Tencent community licence ("other" on HF) | same | CUDA | Not on our licence list |
| UniRig (SIGGRAPH 2025, VAST) | Auto-rig any mesh: skeleton + skin weights | MIT (API) | MIT (HF) | CUDA | The rigging step StdGEN lacks |
| See-through (SIGGRAPH 2026) | Anime illustration to up to 23 inpainted 2D layers (PSD), not 3D | Apache-2.0 (API, 5.4k stars) | check model card | CUDA | Belongs to the 2D/Live2D track, not this lab. Worth a separate look for our 2D reels |

**Could StdGEN turn `master-face-phase2.png` into a layered rigged hero?** Not as is:
1. The master is a 623x623 head-and-collar crop. StdGEN wants a full-body image; we would first need a full-body
   A-pose sheet of the hero (a ChatGPT reference, which our rules allow).
2. Output is body/clothes/hair meshes with baked colour, no skeleton and no face blendshapes. UniRig would add a
   skeleton; the face would still be a painted texture that cannot blink or talk, so all of section 3 is still
   our work.
3. Licence: research-only checkpoints for a commercial brand. And a generated mesh breaks hero3d's code-only rule.
4. Hardware: not on the 16 GB Mac (CUDA-only stack). Modal free credit can run it; quickest look is a public HF
   Space (hyz317/StdGEN), free, no install, but only as a look, since the output still sits under research terms.

Verdict: image-to-3D can give a body-proportion and hair-volume reference, never the face.

## 3. How pro anime 3D faces work, and how to do each in our code

The current `shots/faceq34.png` shows the three classic failures this section fixes: the iris discs float off the
face at 3/4, a smeared shadow crosses the cheek and jaw from the real normals, and the face reads as a lit 3D
object instead of a drawing.

### 3a. Edited shading normals (Guilty Gear Xrd, Blue Protocol, Genshin)
- What studios do: the face mesh keeps its shape, but the normals used for lighting are replaced so the cel shadow
  falls in clean designed shapes. Blue Protocol (CEDEC 2021, Takayoshi Oi) tuned artist-set normals to get the
  triangle cheek shadow; Arc System Works (GDC 2015, Junya C. Motomura) built models "made especially for those
  shaders". In Blender the usual method is a Data Transfer modifier copying custom normals from a simple sphere
  onto the detailed face.
- Our code version (no tool needed): we already have the head as an SDF. Make a second, smoother proxy SDF (one
  ellipsoid, or the cranium term only). For every face vertex, set the shading normal to the gradient of the proxy
  at that vertex (optionally blend with the real normal near the jaw edge for the silhouette). Write it as the
  `normal` attribute (or a separate `aShadeNormal` attribute read by our toon shader). The ink outline still uses
  real smooth normals, so keep two attributes. This is the exact analogue of Blender Data Transfer.
- Per-texel nudge: MToon's `shadingShiftTexture` (VRM MToon 1.0 spec: `shading += texture(shadingShiftTexture, uv)
  * scale` before the toony linearstep) lets a mask push areas toward lit (under the eyes, nose bridge) or shadow
  (under the chin). Xrd's community-reconstructed shader does the same with a vertex colour "lit offset" channel
  (community reconstructions say R = occlusion, G = lit offset, B = outline width, ILM alpha = inner lines; not
  confirmed by Arc System Works primary text). For us: a vertex attribute or a CanvasTexture, both code-only.

### 3b. SDF face shadow map (Genshin style)
- Idea: the face ignores normals entirely. A greyscale "threshold map" stores, per texel, the light angle at which
  that texel turns dark. At runtime: project head forward, head right and light direction onto the horizontal
  plane; `RdotL` picks the side (flip `uv.x` for the other side, so one half-face map serves both); the angle from
  `acos` becomes a 0 to 1 threshold; `step` (hard) or `smoothstep` with a small epsilon (soft) against the map;
  `FdotL < 0` means fully shadowed. This is the Godot "Anime Style Face Shader" (MIT, code read) and
  NoiRC256/URPSimpleGenshinShaders (MIT: `litOrShadow = step((-FdotL + 1) / 2, LightMap)`).
- Making the map: studios paint 8 to 16 shadow masks for light angles 0 to 180 degrees and merge them with a
  distance-field interpolation (tools: QuickSDFTool, UE5 plugin, MIT; a paid BOOTH generator). **Code-only shortcut
  for us:** define the shadow boundary as a curve that moves with the angle (for example, a terminator line that
  sweeps from the nose line across the cheek, with the designed triangle under the eye), and write the threshold
  per texel directly into a CanvasTexture: the threshold is simply the angle at which the curve passes that texel.
  No distance transform needed because we own the curve.
- Needs UVs on the face region (a planar projection from the front is enough for the face mask) and only one
  directional key light, which matches our setup (`toon.js` has one `lightDirWorld`).
- Use 3a for the skull, ears and neck; use 3b only on the face mask. Hide real cast shadows on the face (Unreal
  community advice; we do not use shadow maps anyway).

### 3c. Eyes
- How VRoid/Genshin build them: eyes are flat layers (white, iris, highlight, lash line) on a surface slightly sunk
  into the head, not discs in front of it. Gaze is a UV offset of the iris texture, clamped to the eye white; this
  is also VRM's "expression" lookAt type and the Godot anime eye shader (CC0: iris as a gradient circle, a second
  offset circle for the iris shadow, two highlight dots kept round by ignoring the eye's scale, gaze as UV offset
  scaled by movement limits, everything masked by the eye outline).
- Fix for our q34 problem: build each eye as a patch that conforms to the head surface (take the head vertices in
  the eye region, or project a small grid onto the SDF), and draw the whole eye in its shader with gaze, blink and
  lid shape as uniforms. `eyeShader.js` already has the uniforms (`uLook`, `uOpen`); the change is the carrier
  geometry, not the shader.
- Parallax iris (concave look) is optional; shader authors note it must be off on curved eye shapes and users say
  pushed-back irises look wrong when convex. For phone-size TV anime, flat is correct.
- Highlights: keep them in screen-ish space (fixed relative to the camera, not the light) so they do not swim when
  the head turns; that is how drawn anime places them.
- Brows and eyes over the fringe: anime draws brows through hair. In three.js use stencil: hair writes stencil 1
  (`stencilWrite`, `stencilZPass = ReplaceStencilOp`), then a second brow/eye-line material with `depthTest:
  false`, `stencilFunc: EqualStencilFunc, stencilRef: 1`, partial opacity, drawn after hair (`renderOrder`). This
  shows brows only where hair covers them, not through the body (the problem Blender and Godot users report with
  plain depth-off). Blender users solve it with compositor layers; stencil is the realtime equivalent.

### 3d. Mouth: texture swap or morph?
- Both are standard. Morphs (VRoid, Genshin) give smooth transitions; texture swaps (Wind Waker style, most 2D
  anime) give crisp drawn mouths that read better at phone size and match our 2D reels' look.
- VRM supports both in one expression: `morphTargetBinds` and `textureTransformBinds` (scale/offset into an atlas).
  So a mouth atlas (closed, A, I, U, E, O, plus smile and open-smile) drawn into one CanvasTexture, picked by
  `offset`, is spec-legal VRM design and code-only.
- Suggested mix for him: jaw and cheek move by a small morph (so the chin line drops on "aa"); the lip shape is an
  atlas cell on a mouth decal that conforms to the face like the eyes. Anime holds mouths on 2s or 3s, so swaps
  look right.

### 3e. Per-angle cheats (nose line, jaw, eye spacing)
- Anime faces are not one consistent 3D shape: the nose is a short line whose side flips with the turn, the jaw
  gets sharper at 3/4, the far eye is narrowed, the near cheek bulge is flattened. Studios drive corrective shape
  keys from the camera angle (paid Blender add-ons CamKeys/Cam-Shape-Matic, and DillonGoo's Flattice which flattens
  parts toward the camera). Orange (Trigun Stampede, Beastars) adds per-shot exaggeration "depending on facial
  position" (Otakon 2024 panel).
- Our code version, stateless and cheap: each frame compute head yaw and pitch relative to the camera
  (`atan2` of the head-forward vector in camera space). Map yaw through hand-tuned curves to morph weights:
  `q34Left`, `q34Right`, `profileLeft`, `profileRight`, `lookDown`. Nose line, jaw corner, far-eye squash and
  cheek flatten each live in those morphs. Because the weights are a pure function of the camera and head pose,
  HyperFrames seeking stays exact.
- Optional "flatten toward camera": blend vertices of the face region toward a plane facing the camera by a small
  amount (Flattice idea); reduces perspective distortion at close shots. Pure vertex shader, also stateless.

### 3f. Lines
- Silhouette: inverted hull (already in `toon.js`). Inner lines on the face (lid crease, nose, mouth corners) are
  drawn, not detected: paint them into the same CanvasTextures as eyes and mouth. Xrd's "Motomura line" trick (inner
  lines aligned to texel rows so they stay crisp, thickness set by UV width) is a community reconstruction worth
  copying for the jaw and ear lines.

## 4. Expressions and visemes (VRM) and driving them for Hindi

- VRM 1.0 presets (spec, read): emotion `happy, angry, sad, relaxed, surprised`; lip sync `aa, ih, ou, ee, oh`;
  blink `blink, blinkLeft, blinkRight`; gaze `lookUp, lookDown, lookLeft, lookRight`; `neutral`. Each emotion can
  set `overrideMouth`, `overrideBlink`, `overrideLookAt` to `none | block | blend` (so "happy" can block blink, as
  closed happy eyes need). `isBinary` snaps an expression to 0 or 1 (useful for atlas mouths).
- Five vowels fit Hindi well (Hindi vowels map cleanly to a, i, u, e, o); add one closed mouth for m/b/p and a
  rest. Phone timing for our recorded Hindi takes is solved in the other doc (Montreal Forced Aligner with the
  Hindi dictionary; Rhubarb phonetic as fallback).
- New finding here: **HeadAudio** (met4citizen, MIT, the audio module of TalkingHead): MFCC features (12
  coefficients, 16 kHz) classified by Gaussian prototypes with a Mahalanobis distance, outputs the 15 Oculus
  visemes, about 50 ms latency. The shipped model is English (four voices reading Harvard Sentences), but it is
  retrainable with roughly 10 minutes of audio per voice plus phoneme timestamps, which MFA can produce from our
  own ElevenLabs takes. It runs live in an AudioWorklet, so for HyperFrames we would bake its output once into a
  clip. Map the 15 Oculus visemes down to the 5 VRM vowels plus closed. wLipSync (MIT, uLipSync port) is similar
  but needs profiles made in Unity, so skip.
- Emotion is not a viseme problem: per-line expression comes from the script (our approved emotion tags), keyed as
  expression weights, with blinks on beats.

## What to try first (smallest checks, one at a time)

1. Proxy-normal shading on the existing SDF head (3a). Check: the cheek/jaw smear in `faceq34` is gone at front,
   3/4, side.
2. Eye patch conforming to the head with the existing eye shader (3c). Check: no floating iris at 3/4.
3. Face threshold map as a CanvasTexture plus the Godot face shader logic (3b). Check: one clean designed shadow
   shape sweeping as the key light moves, at phone size.
4. Yaw-driven corrective morphs for nose line and jaw (3e). Check: the 3/4 face is "the same boy" as the master.
5. Mouth atlas with `aa ih ou ee oh` + closed (3d), driven by one real Hindi line timed by MFA.

## Sources

Primary (read or API-verified):
- face-to-voice (code MIT; GNM Apache-2.0; HairCS hair mostly CC BY-NC): https://github.com/OliverA100/face-to-voice
- StdGEN code (Apache-2.0) and README disclaimer: https://github.com/hyz317/StdGEN ; paper: https://arxiv.org/abs/2411.05738 ; weights: https://huggingface.co/hyz317/StdGEN ; Space: https://huggingface.co/spaces/hyz317/StdGEN ; project page: https://stdgen.github.io
- CharacterGen (Apache-2.0): https://github.com/zjp-shadow/CharacterGen ; weights: https://huggingface.co/zjpshadow/CharacterGen
- PAniC-3D (no licence): https://github.com/ShuhongChen/panic3d-anime-reconstruction
- DrawingSpinUp (no licence): https://github.com/LordLiang/DrawingSpinUp
- SOAP (no licence): https://arxiv.org/abs/2505.05022 , https://github.com/TingtingLiao/soap
- Make-It-Vivid (no licence): https://github.com/junshutang/Make-It-Vivid
- RaBit (no licence): https://github.com/zhongjinluo/RaBit , https://arxiv.org/abs/2303.12564
- CHARM (CC BY-NC-SA 4.0): https://arxiv.org/abs/2509.21114
- AniGen (no code found): https://arxiv.org/abs/2604.08746
- UniRig (MIT): https://github.com/VAST-AI-Research/UniRig , https://huggingface.co/VAST-AI/UniRig
- TRELLIS (MIT): https://huggingface.co/microsoft/TRELLIS-image-large
- Hunyuan3D-2 (licence "other"): https://huggingface.co/tencent/Hunyuan3D-2
- See-through (Apache-2.0): https://github.com/shitagaki-lab/see-through , https://arxiv.org/abs/2602.03749
- M3-org CharacterStudio (MIT): https://github.com/M3-org/CharacterStudio ; assets (no licence): https://github.com/memelotsqui/character-assets
- Hamr (README MIT, API NOASSERTION, credits MB-Lab): https://github.com/hrabanazviking/Hamr
- MB-Lab licence (code GPL-3, data and generated models AGPL-3): https://github.com/animate1978/MB-Lab/blob/master/license.txt
- VRM 1.0 expressions spec: https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_vrm-1.0/expressions.md
- VRM MToon 1.0 spec (shadingShiftTexture formula): https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_materials_mtoon-1.0/README.md
- three-vrm (MIT): https://github.com/pixiv/three-vrm
- Godot Anime Style Face Shader (MIT, SDF face shadow): https://godotshaders.com/shader/anime-style-face-shader/
- Godot Anime Style Eyes shader (CC0): https://godotshaders.com/shader/anime-style-eyes-procedural-anime-eye-shader/
- URPSimpleGenshinShaders (MIT, face lightmap code): https://github.com/NoiRC256/URPSimpleGenshinShaders ; parent UnityURPToonLitShaderExample (MIT): https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample
- QuickSDFTool (MIT, UE5 face SDF authoring): https://github.com/yeczrtu/QuickSDFTool
- TalkingHead (MIT): https://github.com/met4citizen/TalkingHead ; HeadAudio (MIT): https://github.com/met4citizen/HeadAudio ; wLipSync (MIT): https://github.com/mrxz/wLipSync
- VRoid CC0 sample models (secondary, quotes VRoid help "all models are CC0"): https://booth.pm/en/items/3094418

Secondary (summaries via search, not read in full; treat details as unverified):
- Guilty Gear Xrd GDC 2015 talk (Motomura): https://gdcvault.com/play/1022031/ ; Arc System Works note: https://www.arcsystemworks.com/guilty-gear-xrd-art-talk-at-game-developers-conference-2015/ (the talk PDF at ggxrd.com refused connection)
- Xrd shader community reconstructions (vertex colour channels, ILM inner lines): https://forums.unrealengine.com/t/guilty-gear-xrd-shader-playground/74763 , https://github.com/unitycoder/UNITY-Arc-system-Works-Shader
- Blue Protocol CEDEC 2021 (artist-set normals for the cheek triangle shadow): https://www.gamebusiness.jp/article/2021/09/13/19051.html
- Genshin GDC 2021 talk (no face details found): https://gdcvault.com/play/1027538/
- Normal transfer from a sphere (Blender Data Transfer): https://www.blendernation.com/2019/04/28/daily-blender-tip-239-edit-normals-with-data-transfer/
- Camera-angle shape keys (paid tools, idea only): https://blendermarket.com/products/camkeys ; Flattice: https://80.lv/articles/create-perfect-anime-faces-at-extreme-angles-with-this-blender-tool
- Orange facial exaggeration by position: https://animenewsnetwork.com/convention/2024/all-the-announcements-from-otakon/trigun-stampede-pays-respect-to-the-original-anime-manga/.213938
- Eyebrows over hair (Blender and Godot threads): https://blenderartists.org/t/help-with-eyebrow-through-hair-effect-using-stencil-depth-in-blender-npr-5-2/1654063 , https://godotforums.randommomentania.com/d/19677-render-anime-character-eyebrows-over-hair
