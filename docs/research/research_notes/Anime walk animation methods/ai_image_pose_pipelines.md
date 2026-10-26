# AI-image pose pipelines for consistent walk-cycle and action frames (2025-2026)

Scope: image models only (one frame at a time, or one sheet at a time). Video models are excluded and get one note at most. Context: 2D anime Indian boy, local Z-Image-Turbo LoRA plus FLUX.2-klein edits on a 16 GB M5 Mac; current chain (Z-Image Fun ControlNet pose + LoRA, then klein identity swap, then klein eye fix) takes about 13 min per frame because the 6.7 GB ControlNet swaps memory; Modal has $30/month free.

Research budget note: 15 tool calls. Reddit threads did not come up in any search, so "community" evidence below is from guides, Hacker News, model cards and papers. Several sources are vendor or SEO blogs; they are marked as such.

## 1. Pose ControlNet + character LoRA (SDXL, FLUX, Z-Image Fun ControlNet Union, Qwen-Image ControlNet): drift, consistency tricks, speed

### Takeaway
Pose ControlNet + a character LoRA is still the main local way to force an exact pose, and a trained character LoRA is still called the strongest consistency method. But every frame is a fresh denoise, so outfit, face and line details drift frame to frame unless the seed and prompt are fixed and details are repeated. No published seconds-per-image figure exists for Z-Image ControlNet on Apple Silicon. One concrete lead: mflux (MLX, native Mac) lists Z-Image ControlNet Union support with 8-bit quantization, which may avoid the ComfyUI memory swap behind our 13 min per frame (to test, not proven).

### Cited Findings
- Z-Image-Turbo-Fun-Controlnet-Union supports Canny, HED, Depth, Pose and MLSD; "the optimal range for control_context_scale is from 0.65 to 0.80", higher means stronger control; a detailed prompt is recommended for stability; Apache-2.0; a newer 2.0 release adds more control blocks and an inpaint mode; the card gives no timing — [HF model card](https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union)
- mflux (MLX on Mac) supports Z-Image (6B, trainable), FLUX.2 klein (4B and 9B, "fastest + smallest with very good quality and edit capabilities"), Qwen Image, Qwen Image 2.1 (multi-reference editing, LoRA) and FLUX.1 Kontext (legacy). ControlNet: FLUX.1 Canny, **Z-Image Union**, Qwen Image 2.1 Union; no ControlNet listed for FLUX.2. Examples use 8-bit quantization (`-q 8`). The README gives no seconds-per-image numbers — [mflux GitHub](https://github.com/filipstrand/mflux)
- Draw Things says its Z-Image Turbo implementation is up to 54% faster than other implementations on Apple devices, but "not dramatically faster than previous models on a per-step basis"; its 6-bit version takes about 4 GiB in RAM. No seconds figure for M-series — [Draw Things release notes](https://releases.drawthings.ai/p/quantify-z-image-turbo-efficiency)
- Z-Image Turbo: 2.3 s on an RTX 4090 at 1024x1024, 8 steps (third-party comparison, plain text-to-image, not ControlNet) — [kinovi comparison](https://admin.kinovi.ai/blog/z-image-turbo-vs-flux-comparison)
- fal.ai hosts a Z-Image Turbo ControlNet endpoint at $0.0065 per megapixel (paid API, shown only as a cost reference) — [fal.ai](https://fal.ai/models/fal-ai/z-image/turbo/controlnet/playground)
- Why per-frame generation flickers: each frame is denoised from new random noise; a fixed seed and prompt let the pose input drive the motion, and the outfit had to be spelled out in the prompt to stop it changing between frames (older, 2023-era thread) — [Hacker News](https://news.ycombinator.com/item?id=34864589)
- Identity drift guidance: repeat fixed attributes (hair, eyes, skin tone, outfit) in every prompt — [longstories.ai blog](https://longstories.ai/blog/why-ai-animation-errors-happen)
- A character LoRA trained on 15-40 images is "still the strongest method"; generating eight images of a character separately "often yields variations rather than one consistent character"; a community workaround is to stitch references into one grid image — [nuilab guide](https://aigaming.nuilab.org/workflows/character-consistency/); [Apatero spritesheet guide](https://apatero.com/blog/generate-clean-spritesheets-comfyui-guide-2025)
- Older AnimateDiff-era ComfyUI workflows combine OpenPose ControlNet (swapped to DWPose), a character LoRA and a face detailer for character animation — [Civitai workflow](https://civitai.com/models/460491/character-video-generation-animatelcm-openpose-controlnet-lora-face-detailer)
- Optical-flow trick for per-frame SD: generate key frames only, then warp them with the flow of the base sequence to make the in-between frames, instead of denoising each frame — [sd_animation_optical_flow](https://github.com/zyddnys/sd_animation_optical_flow)

### Inferences
- Our 13 min per frame is a memory problem, not a model speed problem: Z-Image Turbo is an 8-step model (2.3 s on a 4090). Two cheap fixes worth testing: (a) mflux with `-q 8` and its native Z-Image ControlNet Union, which avoids running ComfyUI plus separate klein passes in one 16 GB pool; (b) run the pose pass on a Modal GPU, where a 24-80 GB card holds base + ControlNet + LoRA without swap. On a 4090-class card the pose pass should be seconds, not minutes (inference from the 4090 text-to-image number; ControlNet adds some cost).
- Fixed seed + same prompt + same LoRA weight + ControlNet scale in the 0.65-0.80 band is the baseline consistency recipe. Even then, small details (hand shape, shirt print, hair tufts) will vary per frame; at 8-12 fps that reads as "boil".
- Generating a whole walk as ONE image (a sheet/grid) keeps identity better than separate frames, because the model sees all poses in one context. This is the same reason our 2x2 ChatGPT grids work.

### Gaps
- No measured seconds-per-image for Z-Image ControlNet on any Apple Silicon chip, or for mflux on M5. Needs our own timing test.
- No measured identity-drift numbers (e.g. face-similarity scores across a pose sequence) for any of these pipelines.
- Qwen-Image ControlNet (InstantX/DiffSynth) and SDXL anime ControlNets (e.g. for Illustrious/NoobAI) were not reached in this budget.
- No Modal or RunPod timing for this exact chain was found.

## 2. Sprite-sheet and walk-cycle generators: LoRAs, Retro Diffusion, PixelLab, Scenario, Layer.ai

### Takeaway
Dedicated walk-cycle tools are nearly all pixel-art and game-sprite oriented (16-256 px), mostly paid or credit-based, and not built for an on-model anime character at reel resolution. Useful as an idea (a fixed skeleton reused across characters; a LoRA trained on walk sheets), not as a tool for us.

### Cited Findings
- A pixel spritesheet LoRA on Hugging Face makes 4-direction walk frames; outputs should be downscaled by 4 for clean pixels, and distilled FLUX.2 Klein 4B is called a poor match ("ruins the quality of the pixels and the consistency") — [HF svntax-dev LoRA](https://huggingface.co/svntax-dev/pixel_spritesheet_4walk_small_lora_v1/commit/d9d0cf3c7ea04271e9f08b72d539e3ff5147fc89) (via search summary)
- A guide argues dedicated walk-sheet LoRAs are the cheapest route to a coherent set because consistency is built into the model; it describes a 32x32 4-direction walk LoRA — [nuilab guide](https://aigaming.nuilab.org/workflows/character-consistency/)
- Retro Diffusion: the Aseprite extension is a paid one-time purchase ($65 full, $20 Lite), code and models owned by Astropulse LLC; walk cycles come from the hosted RD Animation model (Replicate, Scenario lists Walk Cycle, Run Cycle, Idle). A developer reply says the local extension's models are not capable enough for animating a static sprite — [itch.io page](https://astropulse.itch.io/retrodiffusion/purchase); [Replicate rd-animation](https://replicate.com/retro-diffusion/rd-animation); [Scenario](https://www.scenario.com/models/retro-diffusion-animation); [itch.io comments](https://astropulse.itch.io/retrodiffusion/comments?after=5)
- PixelLab: skeleton animation from a reference image and an estimated skeleton; skeletons can be saved and reused for other characters; canvas sizes 16 to 256 px only — [PixelLab docs](https://www.pixellab.ai/docs/tools/skeleton-animation); free tier said to be 40 fast generations then 5 slow per day (unverified third-party review) — [knowara review](https://knowara.com/ai-tools/image/pixellab-review/)
- Flux Kontext turnaround LoRA workflow makes front, profile, 3/4 and back views from one illustrated character; "works best with stylized and illustrated characters" — [RunComfy](https://www.runcomfy.com/comfyui-workflows/flux-kontext-lora-multi-view-turnaround-sheet)
- Nano Banana Pro sprite-sheet advice: start with a short side-view walk and a simple silhouette (cloaks and swinging items are hard to control); a sheet must show one continuous action, not just a nice grid; output still needs frame prep and a playback check — [geekvibesnation](https://geekvibesnation.com/nano-banana-pro-sprite-sheets-make-the-walk-cycle-work/)

### Inferences
- None of these tools is free AND anime-capable at 1080x1920. PixelLab's 256 px cap and Retro Diffusion's pixel focus rule them out for our art style.
- The transferable idea is the reusable skeleton: one approved walk skeleton (8 or 12 poses) reused for every character and every reel. That is what a ControlNet pose sequence from a 3D rig gives us anyway (section 4).
- A side-view walk with a plain tee (our locked outfit) is the easiest case these guides describe; our lead is a good candidate.

### Gaps
- Scenario and Layer.ai pricing and anime suitability were not checked in this budget.
- No sprite-sheet LoRA for anime (non-pixel) walk cycles at high resolution was found.

## 3. Image edit models with reference (FLUX.1 Kontext, FLUX.2 klein, Qwen-Image-Edit, gpt-image, Nano Banana): redraw character in a pose from a pose image?

### Takeaway
Yes, partly. Qwen-Image-Edit 2509/2511 accept OpenPose keypoint maps (and depth, edges) as a second image and keep identity better than earlier models; an AnyPose LoRA for 2511 copies a pose from a plain reference picture. But the AnyPose author says flat 2D/cel-shaded styles perform poorly and complex poses fail, and a community note says baked-in OpenPose results can still look off. No source gives a measured success rate for any model.

### Cited Findings
- Qwen-Image-Edit-2509: native ControlNet-style inputs (depth, edge, keypoint maps), better facial identity preservation across "pose transformations"; best with one to three input images — [ComfyUI blog](https://blog.comfy.org/p/wan22-animate-and-qwen-image-edit-2509); [stablediffusiontutorials](https://www.stablediffusiontutorials.com/2025/09/qwen-image-edit-2509.html)
- Qwen-Image-Edit-2511: "mitigate image drift, improved character consistency", popular LoRAs built in, new viewpoints from the base model — [Qwen model card](https://huggingface.co/qwen/qwen-image-edit-2511); [ComfyUI docs](https://docs.comfy.org/tutorials/image/qwen/qwen-image-edit-2511)
- AnyPose (LoRA for Qwen-Image-Edit-2511, Apache-2.0): image 1 = character, image 2 = pose reference, no ControlNet/OpenPose; use with the 4-step Lightning LoRA, both AnyPose LoRAs at 0.7. Limits stated by the author: background may change or be hallucinated; "flat or 2D styles such as cel-shading and pixel art perform poorly" (trained mainly on 3D renders); very complex poses fail visibly; multiple people confuse it; best with full body in frame — [HF AnyPose](https://huggingface.co/serotoninboi/AnyPose)
- Even with OpenPose baked into Qwen Image Edit 2511, results "can still look like something is off", e.g. wrong depth or pose not fully matching — [alphaneural AnyPose page](https://app.alphaneural.io/models/lilylilith/AnyPose)
- FLUX.2: pose guidance and multi-reference character consistency are listed features; [klein] takes at most 4 reference images (others take 10); BFL's consistency method is to give character references and describe the new pose or scene — [BFL FLUX.2 overview](https://docs.bfl.ai/flux_2/flux2_overview); [BFL character consistency guide](https://docs.bfl.ai/guides/usecases_editing_character_consistency)
- FLUX.1 Kontext: no direct pose-from-pose-image LoRA for anime found; one Civitai Kontext LoRA makes a character in other positions (jumping, sitting, kneeling, walking) for LoRA dataset building; FLUX.1 [dev] license is non-commercial — [Civitai](https://civitai.com/models/1722303)
- Nano Banana: vendor blogs claim "95% consistency" with 8-14 angle reference sheets (marketing, unverified); a FAQ says it holds one or two main characters reasonably, three or more much less — [selfielabstudio](https://selfielabstudio.com/blog/nano-banana-pro-reference-sheet-tutorials-for-consistent-characters-20260226); [zilliz FAQ](https://zilliz.com/ai-faq/how-many-consistent-characters-can-nano-banana-2-maintain-across-a-workflow)

### Inferences
- Our klein chain is already a version of this. Swapping klein for Qwen-Image-Edit-2511 + keypoint map is the natural one-model alternative (pose and identity in one pass instead of ControlNet then swap then eye fix), but Qwen edit is 20B and will not run well on 16 GB; it is a Modal job.
- gpt-image (ChatGPT) and Nano Banana can follow a pose reference loosely, but they do not lock exact limb positions frame to frame; fine for key poses and action stills, risky for a walk cycle where each foot position must match the timing chart.
- Expect a "pick the good ones" workflow: generate 2-4 per frame and keep the on-model one. No source gives a hit rate, so budget for it in our own test.

### Gaps
- No measured success rate (percent of usable frames) for any edit model on pose transfer, anime or otherwise.
- No test found of FLUX.2 klein specifically with a pose/skeleton image as one of its 4 references.
- gpt-image pose-reference behaviour was not documented by any source found.

## 4. Hybrids: 3D rig/mannequin to pose/depth/lineart then paint-over; EbSynth from painted keyframes; Meta Animated Drawings

### Takeaway
The 3D-to-ControlNet route is well established in pieces (Mixamo/Blender animation, OpenPose rigs, ControlNet + LoRA per frame), but no source documents a full anime Mixamo-to-paint-over-to-EbSynth chain end to end, and per-frame paint-over flickers unless held by fixed seed, depth/lineart control and keyframe-plus-propagation tricks. Meta Animated Drawings works only for simple, flat, front-on human figures with limbs separate from the body.

### Cited Findings
- Mixamo auto-rig add-on for Blender exists (GPL); Mixamo characters can snap to center because of a root bone name mismatch (`mixamorig:Hips`) — [Adobe Mixamo in Blender](https://www.adobe.com/sg/products/substance3d/plugins/mixamo-in-blender.html)
- Tools exist to drive an OpenPose rig from any rigged animation (C4D, incl. Mixamo) and Blender OpenPose add-ons / OpenPose editors — [C4D OpenPose rig](https://theorocq.gumroad.com/l/C4D-OpenPose-Rig-StableDiffusion); [Mikes-StableDiffusionNotes](https://github.com/michaelbrave/Mikes-StableDiffusionNotes)
- OpenPose ControlNet plus a tile ControlNet was used to reduce frame-to-frame flicker (Deforum era, about 2.5 years old) — [ThinkDiffusion](https://learn.thinkdiffusion.com/deforum-controlnet/)
- Temporal Kit + EbSynth is described as "the most complex but most controllable" video-to-video option — [ThinkDiffusion video2video](https://learn.thinkdiffusion.com/video-2-video-using-stable-diffusion/)
- Keyframe-plus-warp: process only key frames with SD, then warp them with optical flow to fill the rest — [sd_animation_optical_flow](https://github.com/zyddnys/sd_animation_optical_flow)
- Meta Animated Drawings: built for human-like figures with two arms and two legs; needs a single figure on a plain page with arms and legs not overlapping the body; weak spots are segmentation with distortion, lighting and shadows — [Meta dev blog](https://developers.facebook.com/blog/post/2023/04/13/meta-os-animated-drawings/); [InfoQ](https://www.infoq.com/news/2023/04/meta-animated-drawings/); [inside.com.tw](https://www.inside.com.tw/article/31322-Meta-open-sourced-animated-drawings); [enter.co](https://www.enter.co/?p=538103)

### Inferences
- For us the strongest hybrid is: Blender walk (Mixamo or our own rig, side view, 8-12 frames) rendered as OpenPose + depth (+ optional lineart) maps, then one AI pass per frame with fixed seed and the LoRA. The 3D base fixes timing and foot contacts, which pure image models never do; the AI pass only adds look. Depth/lineart control cuts flicker more than pose alone, because pose leaves silhouette and clothing free.
- EbSynth-style propagation (paint 2-3 keys, propagate across the rough base) avoids per-frame flicker, but it smears when limbs cross (legs in a walk cross every half cycle), so walks need more keys than slow body moves.
- Animated Drawings is a cut-out deformer: it will look like a paper puppet, which Sourabh already rejected (puppets/walks rejected 2026-09-28).

### Gaps
- No 2025-2026 source with an anime-style Mixamo-to-AI walk and an honest flicker verdict was found in budget.
- EbSynth 2 (Beta) behaviour on crossing legs and on flat cel colours is undocumented in sources found.

## 5. Frame interpolation between drawn keys: ToonCrafter, RIFE, FILM, AnimeInbet

### Takeaway
ToonCrafter is a video diffusion model (built on DynamiCrafter), so it falls under the user's video exclusion; it is noted only. RIFE and FILM are classic flow-based interpolators that degrade with large motion and break lines on sparse line art. AnimeInbet (ICCV 2023) is a non-generative, geometry-based line inbetweener; usable only on clean, vectorizable line art, research-grade.

### Cited Findings
- ToonCrafter: generative cartoon interpolation built on DynamiCrafter (a live-action video LDM), with sketch guidance; 512x320, up to 16 frames, about 24 GB VRAM (community says ~10-12 GB), about 24 s on an A100 at 50 DDIM steps, Apache-2.0, "success rate is not guaranteed" — [ToonCrafter GitHub](https://github.com/Doubiiu/ToonCrafter); [HF paper page](https://huggingface.co/papers/2405.17933)
- Real-video interpolators including RIFE degrade "significantly" as motion grows; existing methods often produce line disconnections in large motion; line-specific methods handle large motion better — [TPS inbetweening paper, AAAI 2025](https://arxiv.org/html/2408.09131v1)
- RIFE and similar rely on estimable motion between frames; EISAI reduces line destruction and ghosting in 2D animation via forward warping and line-distance constraints — [SketchKeyAnime paper, 2026](https://arxiv.org/pdf/2606.19958)
- AnimeInbet: turns raster line art into vertex graphs, matches and repositions vertices to build the in-between; code and MixamoLine240 data on GitHub; beats prior methods especially in large motion; quality depends on precise vectorization (a worse vectorizer cut results notably) — [arXiv 2309.16643](https://arxiv.org/html/2309.16643v1); [ICCV paper](https://openaccess.thecvf.com/content/ICCV2023/html/Siyao_Deep_Geometrized_Cartoon_Line_Inbetweening_ICCV_2023_paper.html)

### Inferences
- For a walk cycle, the leg swing is the "large motion" case where RIFE/FILM ghost; they are fine for small moves (a head turn, a breath, a slow arm) between two on-model frames.
- Anime convention is to animate on 2s or 3s (8-12 drawings per second). If we generate 8-12 good key frames per walk cycle we may not need interpolation at all; holding frames is the anime look, while smooth RIFE motion reads as "AI".
- AnimeInbet needs clean line-only frames; our colored, shaded ChatGPT/Z-Image art would need a line extraction step first. Not practical for a one-person pipeline now.

### Gaps
- No direct RIFE or FILM benchmark on anime cel line art; artifact types were inferred from the TPS paper's general finding.
- ToonCrafter's sketch-guided mode has no official run instructions (community fork only).

## 6. What creators say about consistency and "AI flicker" when frames are generated one by one

### Takeaway
The consistent message across guides is that independent per-frame generation varies details every frame ("boil"), and the fixes are: train a character LoRA, fix seed and prompt, repeat fixed features in every prompt, generate frames together on one sheet, constrain with more than pose (depth, tile, lineart), and use key frames plus propagation instead of generating every frame. No Reddit threads came back in search.

### Cited Findings
- Flicker comes from new noise each frame; fixed seed and prompt plus pose control helps; outfit must be in the prompt to stop it changing — [Hacker News](https://news.ycombinator.com/item?id=34864589)
- Identity drift = hair colour, facial features shifting over a sequence; repeat defining features in every prompt — [longstories.ai](https://longstories.ai/blog/why-ai-animation-errors-happen)
- Separate generations of one character "often yield variations rather than one consistent character" — [Apatero](https://apatero.com/blog/generate-clean-spritesheets-comfyui-guide-2025)
- A sprite sheet must be one continuous action and still needs a playback check — [geekvibesnation](https://geekvibesnation.com/nano-banana-pro-sprite-sheets-make-the-walk-cycle-work/)
- Research uses anchor frames to keep face identity stable when adding motion to a LoRA/DreamBooth model — [arXiv 2312.03775](https://arxiv.org/html/2312.03775v2)

### Inferences
- For our channel the boil risk is highest on the face and hands (where Sourabh already catches errors). A practical guard: generate the body per frame, but paste one locked head per view (or run the same klein eye/face fix with the same seed), and check every hand at full size.
- Compared with hand/rig/3D methods: AI per-frame gives the drawn anime look but costs 2-4 tries per frame and a review per frame; a rig gives perfect consistency but looks like a puppet. The hybrid (3D timing + AI look on few keys + held frames) is the middle path most guides point to.

### Gaps
- No Reddit r/StableDiffusion or r/comfyui threads surfaced; first-hand creator reports for 2025-2026 walk cycles are missing.
- No numbers on how many tries per usable frame creators report.
