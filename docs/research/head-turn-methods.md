# Head turn from still image models (back view to three-quarter front)

Research 2026-10-28, about 20 minutes of web search plus a check of our local mflux install.
Goal: 5 to 8 drawings of the lead turning his head from a back view to a three-quarter front,
same face, same hair, same shirt, no AI video, no warping, no optical flow.
Related: `walk-and-face-reveal.md` (the look-back beat), `local-image-models-2026-10.md`.

## Short answer

Nobody online has a proven, documented recipe for this exact case. The pieces exist:
1. a pose or structure guide for every frame (a 3D proxy rendered at exact angles),
2. an image model that redraws that guide as our character (klein edit with the LoRA and a
   face reference),
3. anime timing that needs fewer drawings than you think (3 to 5 real poses, held, plus one
   smear or blur frame).
The more frames we ask a model to invent freely, the more the face and hair drift.

## 1. All angles in one image (turnaround grid or strip)

What people do:
- One prompt for a sheet: neutral pose, fixed layout (for example 3:2), labelled panels
  (front, three-quarter, side, back), written like a technical brief, with explicit "same face,
  hair, outfit, colours" constraints
  ([Dreamina GPT Image 2 guide](https://dreamina.capcut.com/resource/gpt-image-2-for-character-turnaround-sheets),
  [ai-flow template](https://ai-flow.net/templates/character-sheet-generator/)).
- Horizontal guide lines for top of head, eyes, chin and shoulders across all panels, so the
  character does not grow or shrink while turning
  ([dreampixelforge turnaround guide](https://www.dreampixelforge.com/blog/character-turnaround)).
- Make a grid, keep the strongest panels, reuse them as references
  ([invideo](https://invideo.io/faq/how-do-you-use-ai-character-sheet-grid-panels-to-keep/)).

Failure modes reported:
- Faces drift even inside one image: an OpenAI community user saw facial drift across four
  panels generated together ([invideo blog](https://invideo.io/blog/ai-character-consistency/),
  [Leadde on GPT Image 2 drift](https://leadde.ai/blog/how-to-keep-characters-consistent-in-gpt-image-2-5-fix-face-and-pose-drift)).
- One guide says do not combine angles in one sheet, it causes artifacts that leak into later
  generations ([diyai](https://diyai.io/ai-tools/image-generation/ai-character-sheet/)). Others
  report the opposite. Treat it as unproven.
- Turnaround sheets are made for design reference, at 90 degree or 45 degree steps. Nobody
  reports clean 15 to 20 degree steps for animation. The model tends to snap to the "standard"
  views (back, side, three-quarter, front) and the steps between are uneven.
- Panels are small (a 6-panel strip at 1536 px gives about 250 px per head), so each frame
  needs an upscale and a redraw anyway.
- Vendor claims (GPT Image 2 or Nano Banana Pro "most consistent") are not independent tests.

Verdict: good for the **keys** (back, profile, three-quarter, 3 panels in a 2x2 grid with one
spare), weak for even in-betweens. Matches our rule of 4 panels per grid.

## 2. Pose guided frames from a 3D proxy

What exists:
- **FLUX.2 has no ControlNet inputs by design.** Black Forest Labs says structure comes through
  multi-reference editing: pass an image that shows the pose or structure, say in the prompt which
  image gives the pose and which gives the person. It matches structure by meaning, not pixel for
  pixel. klein takes up to 4 input images
  ([BFL: editing instead of ControlNets](https://docs.bfl.ai/guides/usecases_editing_controlnets),
  [BFL FLUX.2 overview](https://docs.bfl.ai/flux_2/flux2_overview),
  [BFL character consistency](https://docs.bfl.ai/guides/usecases_editing_character_consistency)).
- **Our mflux install confirms this path works today:** `mflux-generate-flux2-edit` takes
  `--image-paths` (several images) and `--lora`. There is no ControlNet flag for flux2.
  mflux does have ControlNet commands for other models: `mflux-generate-controlnet` (FLUX.1
  canny), `mflux-generate-depth` (FLUX.1 depth), `mflux-generate-z-image-controlnet`
  (Z-Image Turbo union 2.1: canny, depth, pose), `mflux-generate-krea2-controlnet` (depth). Our
  lead LoRA is a klein LoRA, so those would lose identity.
- **Community klein control LoRAs:** RefControl depth LoRAs for klein 4B and 9B base (needs a
  depth map, weight about 0.8 to 1.0)
  ([civitai RefControl 9B depth](https://civitai.com/models/2655430/refcontrol-flux2-klein-9b-reference-depth-lora),
  [civitai 4B variant](https://civitai.com/models/2655452)); RefControl pose LoRA for 9B base, prompt
  "apply pose from image 1 with reference from image 2"
  ([HF](https://huggingface.co/thedeoxen/refcontrol-FLUX.2-klein-9B-reference-pose-lora));
  MatchingPose for 9B, using a mannequin pose image
  ([HackerNoon](https://hackernoon.com/flux2-klein-9b-matchingpose-a-guide-to-identity-preserving-pose-transfer)).
  Whether these load in mflux is untested (they target ComfyUI). The 4B depth one is the one to
  try, since our LoRA is on 4B.
- **User tips for klein pose transfer** (one Reddit user, anecdotal): write "Transfer just the
  pose from image 2", describe the pose in text too, weight the character image above the pose
  image ([Reddit snapshot](https://reddit.sentinel-team.org/posts/1t6zci0/snapshots/2026-05-08T22%3A27%3A28.91308Z)).
- **Blender as the guide renderer:** studios and ComfyUI users render depth, Freestyle line and
  mask passes from Blender and feed them to ControlNet, with an identity LoRA doing identity
  ([RunComfy Blender + ComfyUI](https://www.runcomfy.com/comfyui-workflows/ai-rendering-3d-animations-with-blender-and-comfyui),
  [Reallusion AI render](https://discussions.reallusion.com/t/official-consistent-characters-and-precise-control-for-ai-films-and-commercial-production/14440)).
  Those use AnimateDiff for temporal smoothing, which we skip: we run each frame as a still.
  A rotating proxy head with yaw control even exists as a ComfyUI node
  ([GNM Head Render](https://comfy.icu/node/GNMHeadRender)).
- **Guilty Gear Xrd** is the proof that a toon shaded 3D model, timed like limited animation
  (frames cut, held poses), reads as drawn anime
  ([BlenderNation on Motomura's talk](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/),
  [Motomura slides PDF](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf)). Our own Blender
  toon walk test (2026-10-24) "felt like anime" too.

Known risk for us: per-frame generation is independent, so hair strands, collar and shading
flicker between frames even when the pose is right. Mitigations: same seed for every frame,
same prompt, the previous accepted frame passed as an extra reference, and fixed lighting in the
proxy render. A back view has almost no face, so the first frames are the easy ones; drift
risk is in the last 2 or 3.

Multi-view models (CharacterGen, SIGGRAPH 2024, trained on 13,746 VRoid anime characters; MVDream,
yaw by azimuth) make multiple views from one image, but for A-pose full bodies at fixed views,
mainly to build 3D, and need a CUDA GPU
([CharacterGen paper](https://arxiv.org/html/2402.17214v3),
[MVDream](https://arxiv.org/pdf/2308.16512)). Not a fit except as a way to get a proxy mesh.

## 3. In-betweening tools that are not video diffusion or optical flow

- **AnimeInbet** (ICCV 2023, [paper](https://openaccess.thecvf.com/content/ICCV2023/html/Siyao_Deep_Geometrized_Cartoon_Line_Inbetweening_ICCV_2023_paper.html),
  code github.com/lisiyao21/AnimeInbet). Turns black line art into a graph of points, matches
  points between two keys and moves them. **Line art only, no colour.** Trained on Mixamo bodies
  (MixamoLine240). Weak exactly on our case: big motion and out-of-plane rotation; in large
  motion almost half the points have no match. A head turn shows parts (face, eyes) that the
  back view does not have at all, which no point-matching method can invent. Not a fit.
- **Sketch in-betweening research** (STD-12K dataset and similar) targets rough sketches and
  states that standard interpolation fails on big changes between keys; no clear usable code.
- **SketchKit** (HKUST-GZ) animation module uses RIFE, which is optical flow: excluded
  ([docs](https://cislab.hkust-gz.edu.cn/projects/sketchkit/docs/manual/5_animation.html)).
- ToonCrafter, AniDoc and the Kyoto 2026 SIGGRAPH talk
  ([link](https://www.image.media.kyoto-u.ac.jp/en/publication/conf-intl/202607-siggraph_talk/))
  are video models: excluded.

Verdict: there is no open tool that in-betweens a coloured head rotation from back to front
without flow or video diffusion. A head turn changes what is visible; it must be drawn (or
rendered), not interpolated.

## 4. Recommended pipeline for us, ranked

Anime craft first: a back-to-three-quarter turn in TV anime is usually 3 to 5 drawings on twos
or threes, with one smear or motion blurred frame in the middle and the ease at the end
(spacing on an arc, the head dips a little mid-turn). 5 drawings at 24 fps on twos is about
0.4 s. Fewer drawings means fewer chances to drift.

**Rank 1. Blender proxy guide + klein edit with LoRA, per frame (effort: 1 to 2 days; risk: medium).**
- Build a simple head and shoulders proxy in Blender (sphere head, hair block shaped like his
  hair, neck, shirt collar), or import a VRoid-style base. Animate yaw 180 to about 35 degrees
  on an eased arc with a small head dip. Render 5 to 7 frames as flat toon grey plus Freestyle
  lines, fixed camera and light, exact framing of the shot.
- For each frame: `mflux-generate-flux2-edit` with image 1 = proxy render (pose), image 2 = the
  confirmed master face, image 3 = the previous accepted frame (hair and shirt continuity),
  `--lora` lead, same seed, prompt "draw the person from image 2 in exactly the head angle and
  framing of image 1, keep hair and shirt of image 3".
- Gate every frame: strip check side by side, face and hair outline compared to neighbours;
  redraw failures. Composite on the frozen background plate (character layer only).
- Try the RefControl 4B depth LoRA as an upgrade only if plain reference conditioning ignores
  the angle.

**Rank 2. Keys from ChatGPT, few drawings, film timing (effort: half a day; risk: low to medium).**
- One ChatGPT 2x2 grid: back, profile-ish quarter turn, three-quarter, plus a spare, with guide
  lines for head top, eyes, chin and shoulders in the prompt, master face and outfit refs
  attached. Then the local model redraws each panel as a film frame (our rule: ChatGPT for refs,
  local for frames), using the panel as the pose reference.
- Ship 3 or 4 drawings, add a smear frame (drawn, not warped) and dissolve 2 to 4 frames between
  poses as already planned in `walk-and-face-reveal.md`. This is closest to how real anime does
  the look-back, and it is the cheapest.

**Rank 3. Full Blender toon render of a 3D lead (effort: 3 to 5 days; risk: high on likeness).**
- A real 3D lead head (from `generate_3d`, CharacterGen style output, or hand modelled) toon
  shaded, rendered at every angle. Perfect consistency and smooth spacing, Guilty Gear style.
  Risk: the 3D head will not look like the confirmed master face; a klein repaint pass (rank 1
  step) can bring the face back but then inherits rank 1's flicker. Worth it only if head turns
  become a recurring shot.

**Rank 4. One-image strip of 6 frames from ChatGPT (effort: an hour; risk: high).**
- Cheap to try, but expect uneven angle steps and face drift between panels; useful at most to
  pick keys for rank 2.

Not recommended: AnimeInbet or any line in-betweener (line art only, fails on rotation),
CharacterGen or MVDream (CUDA, A-pose, not frames).

## All options for close consecutive frames

Scope widened 2026-10-28: any motion (head turn, hand wave, standing up, hair, cloth), many
drawings very close to each other, like an animator's keys and in-betweens.

The core problem: every image model call is independent. Asking for "the same picture, 10
degrees later" gives a new drawing each time, and small changes in hair strands, folds and
line weight read as boiling or flicker at 12 to 24 drawings a second. Models are good at
**keys** (big, distinct poses) and bad at **in-betweens** (tiny, even steps). Real studios
also split it this way: senior animators draw keys, in-betweens are mechanical.

### (a) Image models

| Option | Cost | Local on 16 GB Mac | How close consecutive frames stay | Effort | Anime quality | Our risk |
|---|---|---|---|---|---|---|
| ChatGPT image, grid or strip sheet (several poses in one image) | his ChatGPT plan | no (web) | Better than separate calls because panels share one generation, but faces still drift inside one image ([invideo](https://invideo.io/blog/ai-character-consistency/)); steps uneven, snaps to standard poses | low | high | good for 3 or 4 keys, not for in-betweens; ChatGPT does refs only, not film frames (our rule) |
| Gemini / Nano Banana (Pro) sheets and edits | free tier / paid | no (web) | Sprite makers ask for a 16 frame sheet in one request and say style holds ([sprite-animator skill](https://claudemarket.ai/skills/awlevin/sprite-animator), [Rosebud guide](https://rosebud.ai/blog/how-to-create-a-sprite-sheet-with-ai-using-google-gemini-and-nano-banana-easy-guide)); tuned for small game sprites, not large anime frames | low | medium to high | not in our approved tool list (only Lyria music is); would need his OK |
| FLUX.1 Kontext (edit one step at a time) | free dev weights | yes, mflux `kontext` (12B, slow on 16 GB) | BFL reports slower identity drift than rivals over successive edits, but artifacts build up after about 6 chained edits ([Kontext paper](https://arxiv.org/html/2506.15742v2), [Vercel page](https://vercel.com/ai-gateway/models/flux-kontext-pro)) | medium | medium | chaining edits to make in-betweens degrades; no lead LoRA for it |
| FLUX.2 klein 4B edit, multi-reference (our tool) | free | yes, `mflux-generate-flux2-edit --image-paths ... --lora` | Up to 4 references: pose guide + master face + previous frame; structure matched by meaning, not pixels ([BFL](https://docs.bfl.ai/guides/usecases_editing_controlnets)). Keys solid, tiny steps still boil | medium | high with LoRA | best local option; needs a pose guide per frame |
| Qwen-Image-Edit 2511 | free weights | in mflux (`qwen-edit`), but 20B, slow and tight on 16 GB | Better identity, "mitigates drift" per single edit ([HF card](https://huggingface.co/Qwen/Qwen-Image-Edit-2511)); no reports for frame sequences | medium | medium to high | no lead LoRA; memory |
| Seedream 4.x sequential mode | paid API | no | Built to output a linked series (up to 15 images) with the same character ([Cloudflare docs](https://developers.cloudflare.com/ai/models/bytedance/seedream-4.5/index.md), [BytePlus](https://www.byteplus.com/blog/seedream-4-visual-storytelling)); "perfect consistency" is vendor talk | low | medium to high | paid, not approved; story panels, not even in-betweens |
| Multi-view models (CharacterGen, MVDream) | free | no (CUDA) | Fixed view angles of an A-pose body ([CharacterGen](https://arxiv.org/html/2402.17214v3)) | high | medium | wrong tool for motion |

Verdict (a): no image model makes even, close in-betweens on its own. Every working path gives
the model a **structure guide per frame** (a render or a drawn rough) so the model only has to
"ink and paint" it as our character.

### (b) In-betweening tools for drawn frames (not video diffusion)

| Tool | What it does | Cost | Mac | Fit |
|---|---|---|---|---|
| AnimeInbet ([ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Siyao_Deep_Geometrized_Cartoon_Line_Inbetweening_ICCV_2023_paper.html), github lisiyao21/AnimeInbet) | Matches points on black line art between two keys and moves them | free | PyTorch; likely runs on CPU or MPS with effort, untested; built for CUDA | Line art only, no colour; fails on big motion and on turns (new parts appear). Possible for small moves (hand wave, a sleeve), then recolour; quality on our art unknown |
| Blender Grease Pencil Interpolate / Sequence ([manual](https://docs.blender.org/manual/nl/dev/grease_pencil/animation/tools.html)) | Makes in-between strokes between two keys | free | yes | Works only when both keys use the same strokes (moved, rotated, scaled); redrawn shapes break ([BlenderArtists](https://blenderartists.org/t/how-do-you-interpolate-tween-keyframes-in-grease-pencil/1225595)). Fine for our own vector shapes, useless on AI raster frames |
| RIFE, FILM, SketchKit animation | Frame interpolation | free | yes | Optical flow: excluded by our rule |
| ToonCrafter, AniDoc, Kyoto 2026 in-betweener | In-betweens with video diffusion | free | no | Video models: excluded |

Verdict (b): nothing usable today for coloured AI frames. AnimeInbet is the only candidate,
for small motions on line art, and would be a research test, not a pipeline.

### (c) Rigs

How a rig makes close frames: the character is cut into drawn parts (head, hair front and back
locks, upper arm, forearm, hand, sleeve), each on its own layer with hidden overlap painted
underneath. Bones or mesh deformers move the parts a little each frame. Because the motion is
continuous math, consecutive frames are as close as you want.

**Honest answer on our "no warping part of a still" rule.** That rule came from bending or
rotating a region of a finished frame, which dragged background pixels with it and made the
room shake, and left smears where nothing was painted behind the moved part. A real rig
differs in two ways: (1) the parts are separate layers on a clean background plate, so the
room never moves; (2) what is behind each part is painted, so moving it reveals drawing, not
a hole. That removes the technical failure. It does **not** remove the look: a rig still
bends and slides one drawing, so a big move (a head turn past about 30 degrees, a stand-up, a
hand turning over) looks like a puppet. Sourabh rejected puppets and walks on 2026-09-28, so a
rig is only safe for **small** motion: breathing, hair and cloth sway, blinks, a small nod, a
hand wave held in one hand shape. Big moves still need new drawings. Mesh deformation inside
a part (bending a sleeve) is warping by definition; whether it is acceptable is his call, and
it should be shown to him as a test before it enters a film.

| Option | Cost | Mac | Effort | Anime quality | Rule risk |
|---|---|---|---|---|---|
| Live2D Cubism | FREE version usable commercially for individuals and companies under 10M yen a year; limits on deformer counts, saving blocked over limits ([Live2D](https://www.live2d.com/en/comparison/), [help](https://help.live2d.com/en/other/other_14/)); not free software in the open-source sense, and macOS Tahoe support not guaranteed ([community](https://community.live2d.com/discussion/comment/1819)) | yes | high (part cutting, rigging days) | very high for VTuber-style small motion, turns up to about 30 degrees | uses mesh warps by design; breaks the free/open-source rule unless he approves |
| Inochi2D (Inochi Creator) | free, open source | yes | high | medium to high, less polished than Live2D | same warp question |
| Spine / Moho | paid (Moho about $399 one-time per [Techjockey](https://www.techjockey.com/compare/moho-pro-vs-spine)) | yes | high | high | paid, mesh warps |
| DragonBones, Synfig, enve | free, open source | yes | high | medium; built for games, cut-out look | puppet look |
| Blender Grease Pencil + bones on drawn parts | free | yes | high | medium to high | cut-out rig, same small-motion limit |
| Blender 3D toon proxy + pose guide + klein (section 2, rank 1) | free | yes | medium to high | high once klein repaints | none: every frame is a new drawing, nothing is warped; risk is boil between frames |

### (d) What low-budget anime and indie animators actually do

- **Keys plus limited in-betweens, timed on twos and threes**, with holds, smears and camera
  moves doing much of the work. That is how TV anime makes motion with few drawings; Guilty Gear
  Xrd cut frames from smooth 3D on purpose so it would read as anime
  ([BlenderNation](https://www.blendernation.com/2015/07/26/junya-c-motomura-behind-the-scenes-of-guilty-gear-xrd/)).
- **3DCG layouts and proxies under hand drawing**: Monkey Turn built 3D layouts before the cel
  animation to save budget ([SIGGRAPH 2004 talk PDF](https://history.siggraph.org/wp-content/uploads/2022/12/2004-Talks-Yamagishi_Workflow-and-CG-Tools-for-the-Cartoon-TV-Program-_Monkey-Turn_.pdf));
  Haikyu!! films used 3D layouts for hand-drawn characters
  ([CGWorld](https://cgworld.jp/article/2408-haikyumovie01.html)); the "To CG or not CG" course
  covers how Japanese studios mix the two
  ([SIGGRAPH Asia 2021 PDF](https://history.siggraph.org/wp-content/uploads/2025/09/2021-SA_Courses_Japanese-Animation-in-2021-To-CG-or-not-CG.pdf)).
- **Cut-out rigs** for TV and web series, because assets are reused and cheap
  ([Toon Boom cut-out workflow](https://learn.toonboom.com/modules/animation-workflow/topic/cut-out-animation-workflow)).
  Used for small acting; the look is a known trade-off.
- **Mixed pipeline in indie work**: small rigs for idle motion (hair, cloth, breath), fresh
  drawings for big acting moments, heavy compositing to unify the look.

### Ranked recommendation (any motion)

1. **Keys by drawing, motion by timing (start now, low risk).** 3 to 5 drawn poses per action
   from klein edit with LoRA (ChatGPT only for references), held on twos or threes, one drawn
   smear frame, short dissolves, camera push. This is how TV anime moves and fits every rule.
2. **Blender 3D proxy guide + klein redraw per frame, for actions that need more frames
   (1 to 2 days to set up, medium risk).** Proxy gives exact even spacing; klein draws each
   frame with master face and previous frame as references, same seed. Free, local, no warping.
   Watch for boil; hold frames on twos so any boil reads as anime line life, not flicker.
   Test the RefControl 4B depth LoRA if klein ignores the guide.
3. **Small rig for idle motion only (2 to 4 days, needs his OK on the look).** Inochi2D (free,
   open source) or Grease Pencil bones on drawn layers over a clean plate, for hair, cloth,
   breathing and blinks. Show him a 3 s test first, since puppets were rejected before and mesh
   bending is close to the warping he dislikes.
4. **Full 3D toon character (3 to 5 days, high likeness risk).** Only if one character's
   motion becomes a recurring need.
5. **Not now:** image-model sequence sheets as in-betweens (drift), Seedream and Nano Banana
   (paid or not approved, no better on tiny steps), AnimeInbet (line art only, research test at
   most), Live2D (licence not open source, rule questions).
