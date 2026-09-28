# Consistent, animation-ready character parts from an image generator (as of Sept 2026)

Scope: getting rig-ready 2D cutout assets (layers, eyes, visemes, head turns, walk poses) for existing ChatGPT-image cartoon characters (Mummy and Beta), animated in code, free tools, Mac M5 16 GB, no Blender.

## 1. Prompting ChatGPT image for character sheets, turnarounds, expression/viseme and sprite sheets; transparency; how well consistency holds

### Takeaway
Generate many poses in ONE image (a grid/sheet) from one clean reference image, with fixed grid, fixed baseline, fixed scale and explicit exclusions; this holds identity better than generating frames one by one. OpenAI itself still lists recurring-character consistency and precise layout as known limitations, and left/right limb swaps are the most reported failure. Transparent PNG output exists in the API; transparency causes holes in white areas (eyes, white clothes).

### Cited Findings
- OpenAI docs (fetched Sept 2026): transparent background is set with `background: "transparent"` plus `output_format: "png"` or `"webp"`. The page names the current models as `gpt-image-2.5-sunburst` ("for workflows where editing precision matters most") and `gpt-image-2.5-flare` ("fast, high-quality everyday image generation"), both supporting transparency; quality levels low/medium/high/xhigh/max/auto. Supports multiple reference images, alpha-channel masks for region edits, and multi-turn editing via the Responses API. - [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- Same page lists limitations verbatim: "The model may occasionally struggle to maintain visual consistency for recurring characters or brand elements" and "may have difficulty placing elements precisely in structured or layout-sensitive compositions"; complex prompts can take up to 2 minutes. - [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- ChatGPT Images 2.5 released September 2026 (per a prompt-guide aggregator; not verified against an OpenAI announcement). - [NanoPrompts / search summary](https://nanoprompts.org/gpt-image-2/prompt-handbook/character)
- GPT Image 2.5 sprite-sheet workflow (Indie Hackers, 11 Sept 2026): upload one clean reference image (defines proportions, face, clothing, colours, outline weight, shading), then one structured prompt with an exact grid (e.g. 4x4 = 16 frames), explicit frame order ("contact, down, passing, up..." for a walk), properties fixed across all cells, transparent background, and exclusions ("No text, labels, borders..."). Rationale: all frames share context so "every pose can see the same character, palette, scale, camera". Failure of the old frame-by-frame approach: "The second made the character taller. The third moved the sword to the other hand. The fourth changed the jacket, face, or color palette." Cleanup, alignment and slicing were still manual. - [Indie Hackers](https://www.indiehackers.com/post/gpt-image-2-5-a-full-sprite-sheet-from-one-reference-110562d19f)
- OpenAI community thread (gpt-image-2 sprite sheets): model confuses left/right, reading "left leg" as screen-left; advice is to work with the bias rather than fight it. Tips: retry the same prompt 2 to 3 times, number frames, use 3D-mannequin-style pose references with clear joints, generate full sheet then refine individual frames, final "normalize the style, character consistency and size for this sprite sheet, keeping all the poses intact" pass. Pose-transfer prompt: "Transfer only the pose. Preserve Image 2's character identity, proportions, material/style... Do not mirror the pose. Do not swap left/right limb assignments." Another poster: full-sheet requests can give "incomplete results with repeated poses". - [OpenAI Community](https://community.openai.com/t/developing-sprite-sheets-with-gpt-image-2/1379831)
- gpt-image-1 transparency bug: with transparent background, characters with large white areas (bellies, eyes) got transparent holes "about 80% of the time"; workaround was a follow-up edit ("fill in the stomach"). - [OpenAI Community bug report](https://community.openai.com/t/gpt-image-1-transparency-remove-background-also-cuts-out-other-white-spots-of-the-image/1273481)
- Turnaround prompt pattern: front, three-quarter, side, back in one row, full body, same height on one baseline, neutral relaxed pose, plain light background; "same face, hair, proportions, outfit, colors, and rendering style in every view". Expression sheet: 3x3 grid of head close-ups, same face and hair. Always re-upload the reference image and regenerate with targeted corrections. - [search summary of NanoPrompts / selfielab / PromptMake guides](https://selfielabstudio.com/blog/chatgpt-image-gen-character-sheet-mastery-tutorial-20260220)
- A comparison claim: "Nano Banana Pro reproduces identity and style across panels most faithfully; ChatGPT Image 2 is a strong alternative" (opinion from a prompt site, not a benchmark). - [NanoPrompts](https://nanoprompts.org/gpt-image-2/prompt-handbook/character)
- Rhubarb Lip Sync uses 6 to 9 mouth shapes; the first six (A to F) are the minimum to draw (G, H, X are optional extended shapes). - [Rhubarb Lip Sync GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)
- Practitioners who tried AI-generated mouths found them unreliable: a Cartoon Animator creator "experimented with AI-generated eyes and mouths... they lacked the consistency and expressiveness needed for proper lip sync", so drew them by hand - [Reallusion Magazine, July 2025](https://magazine.reallusion.com/2025/07/03/using-ai-tools-to-speed-up-cartoon-animator-workflow/); a production paper likewise "removed the generated mouth shape using Photoshop, and replaced it with a library of hand-drawn shapes" - [Generative AI for 2D Character Animation, arXiv 2405.11098](https://arxiv.org/html/2405.11098v2)

### Inferences
- For Mummy and Beta: make one "model sheet" reference per character (front + side, neutral, on flat mid-grey or chroma-green rather than transparent, to avoid white-hole bugs, then cut out locally). Then request each asset family as one grid image with that reference attached: (a) viseme sheet: 3x3 grid, same head crop and scale, labelled by cell position not text, shapes A to H + X described in words (e.g. "A: lips closed, M/B/P"; "D: wide open, AA"); (b) eye states grid (open, half, closed, looking left/right); (c) head-turn row (front, 3/4, side); (d) walk row of 8 side-view frames with named phases.
- Mouths are where consistency breaks visibly (the only thing that changes frame to frame). Safer option: generate only the neutral head with mouth area blank/closed, and have the mouth shapes either generated as a separate grid at the same scale and composited, or drawn as simple vector shapes in code (cartoon mouths are simple). Two independent practitioner sources fell back to hand-made mouths.
- Keep cell positions (not text labels) as the key; the model renders text poorly and labels must be cropped anyway.
- ChatGPT web UI (Sourabh's Chrome, not API) exposes less control; whether the ChatGPT app honours "transparent background" for 2.5 was not verified. Plan on a local cut-out step regardless.

### Gaps
- No quantitative study of how many cells per grid GPT-image 2.x can hold before identity drifts; only anecdotes.
- Could not confirm from OpenAI an official "character reference" feature in ChatGPT UI; the Indie Hackers post mentions "reusable character references" but I found no OpenAI source for it.
- The model names `gpt-image-2.5-sunburst/flare` come from the fetched docs page only; not cross-checked.

## 2. Tools to split a flat character into layers (bg removal, segmentation, layer decomposition, inpainting), and Apple Silicon 16 GB fit

### Takeaway
Background removal and point/text-prompted segmentation run fine on the Mac (Apple Vision, rembg/BiRefNet-ToonOut, SAM 3 with MPS/MLX). True "PSD-like" decomposition with hidden-part completion exists (See-through, SIGGRAPH 2026; Qwen-Image-Layered), but both are CUDA-first and heavy (See-through 8 to 16 GB VRAM, anime-tuned; Qwen-Image-Layered is 20B BF16), so on a 16 GB M5 they are marginal at best. Generating parts separately (or asking the generator for limbs apart) avoids the occlusion problem entirely.

### Cited Findings
- Apple Vision `VNGenerateForegroundInstanceMaskRequest` (macOS 14+) is the same model behind Finder/Preview "Remove Background"; a ~70-line Swift CLI exists (`stroniarz/remove-bg`, with a Claude Code skill), local, free, under a second per 12 MP photo. - [remove-bg GitHub](https://github.com/stroniarz/remove-bg); [Apple docs](https://developer.apple.com/documentation/vision/vngenerateforegroundinstancemaskrequest)
- BiRefNet-ToonOut: BiRefNet fine-tuned for anime/cartoon cut-outs, pixel accuracy 95.3% to 99.5%. - [ToonOut, arXiv 2509.06839](https://arxiv.org/html/2509.06839v1). GGUF build runs via vision.cpp: `vision-cli birefnet -m BiRefNet-ToonOut-F16.gguf -i input.png -o mask.png --composite comp.png` - [HF Acly/BiRefNet-toonout-GGUF](https://huggingface.co/Acly/BiRefNet-toonout-GGUF/blob/main/README.md)
- rembg: most widely used open-source bg remover; supports BiRefNet models; on Apple Silicon the onnxruntime CoreML provider hangs on some models, so CPU is default (CoreML opt-in via `REMBG_PROVIDERS=CoreMLExecutionProvider,CPUExecutionProvider`). - [rembg GitHub](https://github.com/danielgatis/rembg); [remove-background-local](https://github.com/tecnomanu/remove-background-local)
- SAM 3: promptable segmentation by points, boxes, masks or short text phrases ("exhaustively segment all instances of an open-vocabulary concept"). Inference on MPS and CPU landed (device auto-picks CUDA, then MPS, then CPU; `SAM3_DEVICE`); there is also an MLX port `mlx-community/sam3-image`. - [facebookresearch/sam3 PR #627](https://github.com/facebookresearch/sam3/pull/627); [mlx-community/sam3-image](https://huggingface.co/mlx-community/sam3-image). A known MPS bug via Ultralytics (pin_memory) - [ultralytics issue #22954](https://github.com/ultralytics/ultralytics/issues/22954)
- See-through (SIGGRAPH 2026, arXiv 2602.03749, Apache-2.0): single anime illustration to up to 23 semantic layers (hair, face, eyes, clothing, accessories...) with inpainted hidden parts and inferred drawing order, exported as PSD with Live2D-style layer names. Requirements: 12 to 16 GB VRAM at 1280 px bf16; ~10 GB with group offload; ~8 GB with NF4 quantization. CUDA 12.8 or ROCm; Mac/MPS not documented. Built on SDXL-based LayerDiff 3D, Marigold depth, SAM, Grounding DINO. Limitations: anime-specific; "Not full Live2D", no rigging. - [See-through GitHub](https://github.com/shitagaki-lab/see-through); [arXiv](https://arxiv.org/abs/2602.03749)
- Qwen-Image-Layered (arXiv 2512.15603, Apache-2.0): end-to-end diffusion model decomposing one RGB image into a variable number of RGBA layers (e.g. 3, 4, 8; recursive decomposition possible); trained on layers extracted from PSD files. 20B params BF16, recommended 640 px, 50 steps in the quick start, diffusers `QwenImageLayeredPipeline` with `device_map="cuda"`. ComfyUI workflow exists. - [HF model card](https://huggingface.co/Qwen/Qwen-Image-Layered); [arXiv](https://arxiv.org/html/2512.15603v1); [ComfyUI docs](https://docs.comfy.org/tutorials/image/qwen/qwen-image-layered)
- Base Qwen-Image BF16 needs 48 GB+; GGUF quantization brings it to ~8 GB; on Apple Silicon unified memory the practical route is GGUF + ComfyUI-GGUF, reported ~13 s/step at 1024x1024 on an M4 Pro 48 GB. - [DEV Community GGUF guide](https://dev.to/gary_yan_86eb77d35e0070f5/qwen-image-2512-gguf-complete-guide-to-running-ai-image-generation-on-consumer-hardware-1l6c); [modelfit.io](https://modelfit.io/blog/qwen-image-2-1-mac-apple-silicon/)
- Hosted "layer splitter" web tools exist (imagetolayers.com, komiko, llamagen) that split hair/face/eyes/mouth/body into transparent PNG/PSD for Live2D/Spine; freemium, not open source. - [imagetolayers](https://www.imagetolayers.com/solutions/character-into-layers); [komiko](https://komiko.app/layer_splitter)
- Production precedent: SAM split a generated hero frame into body parts, imported to Character Animator; ~50 shots in ~8 weeks with 1 full-time + 2 part-time animators, with "significant manual intervention". - [arXiv 2405.11098](https://arxiv.org/html/2405.11098v2)

### Inferences
- On 16 GB M5: Apple Vision / BiRefNet-ToonOut for the silhouette, then SAM 3 (MLX or MPS) with point or text prompts ("arm", "head") for part masks is realistic and fast. Qwen-Image-Layered at 20B would need a Q4-ish GGUF (~12 GB) and would be slow and memory-tight; See-through has no Mac path and is tuned for anime (not Indian family flat cartoon), so expect worse results.
- Hidden areas (torso behind arm, shoulder joint) are the real cost of splitting a flat image. Cheaper fix: ask ChatGPT for the character in an "A-pose / arms slightly away from body, legs apart" rig pose, and ask for separate part images ("the same character's left arm alone, straight, on grey") so occlusion never occurs; overlap joints with round caps in code.
- Inpainting can also be done in ChatGPT itself (edit with a mask, "complete the torso under the arm"), per the mask-edit feature in the docs.

### Gaps
- No benchmarks found for SAM 3 speed/memory on an M5 16 GB specifically.
- No evidence found of See-through or Qwen-Image-Layered being run successfully on Apple Silicon.
- LayerDiffuse (SD1.5/SDXL transparent generation) was not researched in depth for this question; it is a generator, not a splitter.

## 3. Automatic rigging from a single image; Live2D/Inochi2D from one image

### Takeaway
Meta Animated Drawings (MIT, runs on macOS) is the only mature free 2D auto-rigger: it detects the figure, makes a mask and a joint skeleton and animates it, but the repo was archived Sept 2025, needs Docker/TorchServe for the auto step, and wants a front/profile figure with separated limbs. Research systems (DrawingSpinUp, CharacterGen, Make-A-Character 2) go through 3D, which is out of scope without Blender. Live2D-from-image research (Textoon, CartoonAlive) targets anime/face portraits and outputs proprietary Live2D; no Inochi2D auto-generator found.

### Cited Findings
- Animated Drawings: MIT license; tested on macOS Ventura and Ubuntu; M1/M2 users must restrict conda subdirs to osx-arm64/noarch. Auto annotation via TorchServe in Docker: detects humanoid, segments, estimates joints; outputs `char_cfg.yaml` (skeleton), `texture.png`, `mask.png`, and MP4 / transparent GIF. You can supply your own annotations (those three files). Designed for two-arm two-leg figures with clearly separated limbs, front-facing or profile. Archived 3 Sept 2025, no longer maintained. - [AnimatedDrawings GitHub](https://github.com/facebookresearch/AnimatedDrawings)
- DrawingSpinUp (SIGGRAPH Asia 2024): reconstructs a 3D model from one character drawing, uses Mixamo for rigging/retargeting, removes and restores contour lines to keep drawing style. - [GitHub](https://github.com/LordLiang/DrawingSpinUp); [arXiv 2409.08615](https://arxiv.org/abs/2409.08615)
- CharacterGen: single image to 3D pose-canonicalized mesh for downstream rigging. - [CharacterGen](https://charactergen.github.io/). Make-A-Character 2: animatable 3D from one image. - [arXiv 2501.07870](https://arxiv.org/html/2501.07870v1)
- Sprite Sheet Diffusion (arXiv 2412.03685): conditions on a reference image plus pose sequence to generate sprite frames. - [arXiv](https://arxiv.org/pdf/2412.03685)
- Textoon (Jan 2025): text description to Live2D cartoon model in under a minute; repo ships TextoonPromptParsing (Qwen2.5-1.5B-Instruct), `main.py` and a Gradio UI. Text-driven, uses its own template, not a given existing character. - [Textoon GitHub](https://github.com/Human3DAIGC/Textoon); [arXiv 2501.10020](https://arxiv.org/abs/2501.10020)
- CartoonAlive (July 2025): single portrait photo to Live2D model (face, eyebrows, eyes, nose, mouth, body, clothing layers) in under 30 s, driven by 52 ARKit expression controls; ears fixed, pupils imprecise; code release not stated. - [arXiv 2507.17327](https://arxiv.org/html/2507.17327v1)
- See-through outputs Live2D-named layers but explicitly no rigging. - [See-through GitHub](https://github.com/shitagaki-lab/see-through)

### Inferences
- For code-driven animation, a full auto-rigger is not needed: a cutout rig is ~10 parts with hand-set pivot points (shoulder, elbow, hip, knee, neck). Setting pivots once per character by hand (or with an LLM looking at the image) is less work than fighting archived Docker tooling. Animated Drawings' `char_cfg.yaml` joint format is a usable schema even without its detector.
- Live2D output is proprietary-runtime; not a good fit for a HyperFrames/HTML pipeline.

### Gaps
- Found no 2025-2026 open tool that auto-rigs a flat non-anime cartoon into a 2D bone rig with pivots; also no Inochi2D-from-image generator.
- Whether Animated Drawings' TorchServe Docker images run on Apple Silicon (arm64) was not confirmed.

## 4. Real creator workflows (AI character to 2D puppet / PNGtuber), adapted to free tools

### Takeaway
Real workflows keep the AI for the base character and do separation, hidden parts and especially mouths by hand in Photoshop, then rig in Character Animator or Cartoon Animator (paid). PNGtuber practice is the lowest-cost pattern: a few whole-head swaps (eyes open/closed x mouth open/closed or 6 to 9 visemes) driven by audio.

### Cited Findings
- Cartoon Animator creator (Reallusion Magazine, July 2025): extracted character layers and props manually in Photoshop, kept backgrounds separate; AI mouths/eyes were inconsistent, so drew mouth shapes and eye poses by hand; "days, not weeks". - [Reallusion Magazine](https://magazine.reallusion.com/2025/07/03/using-ai-tools-to-speed-up-cartoon-animator-workflow/)
- Character Animator: Photoshop/Illustrator layers named in a specific way are auto-tagged (head, eyes, mouth, chest) and auto-rigged; only independently moving parts need separate layers. - [Adobe help: prepare artwork](https://helpx.adobe.com/adobe-character-animator/using/prepare-artwork.html); [GraphicMama tutorial](https://graphicmama.com/blog/character-animator-photoshop/)
- Studio pipeline: ControlNet hero frame, SAM split, Character Animator lip-sync with hand-drawn mouth library. - [arXiv 2405.11098](https://arxiv.org/html/2405.11098v2)
- PNGtuber: PNGTube Remix has lip-sync with mouth sets; tutorials and a "Mouth Stitcher" tool exist. - [PNGTube Remix lipsync tutorial (YouTube)](https://www.youtube.com/watch?v=7NN0NyhdJFE)
- Rhubarb Lip Sync: free CLI, audio in, timed mouth-shape cues (A to F minimum, G/H/X optional) out; works for cartoons and games. - [Rhubarb GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)

### Inferences
- Free adaptation: ChatGPT (sheet grids) -> Apple Vision/BiRefNet cut-out -> SAM 3 part masks or separately generated parts -> PNG layers with pivot JSON -> HyperFrames/GSAP transforms in code; Rhubarb on the ElevenLabs audio for mouth cues. Rhubarb's recognizer is English-trained; for Hindi, its phonetic (language-independent) recognizer option should be tested (not verified here).

### Gaps
- Found no YouTube/Reddit tutorial specifically on ChatGPT-image to puppet with open-source tools only; evidence is mostly paid-tool workflows.
- Rhubarb's accuracy on Hindi speech not researched.

## 5. Alternative: vector SVG characters so parts are natively separable

### Takeaway
vtracer (colour, fast, open source) can turn flat cartoon art into SVG, but the output is stacked colour shapes, not semantic parts, so you still need masks (SAM) to group paths into head/arm/leg. Tracing each separately generated part PNG is the cleaner route.

### Cited Findings
- vtracer handles colour images with a linear O(n) pipeline; potrace is 2-colour (foreground/background), O(n^2), best for line art and logos. - [vtracer GitHub](https://github.com/visioncortex/vtracer); [BrightCoding blog](https://www.blog.brightcoding.dev/2026/03/25/vtracer-the-revolutionary-raster-to-vector-graphics-converter)
- StarVector research evaluates potrace/vtracer against deep-learning image-to-SVG and LLM text-to-SVG (GPT-4V, CodeLlama). - [StarVector, arXiv 2312.11556](https://arxiv.org/html/2312.11556v3)

### Inferences
- Pipeline: segment into part PNGs first, then vtracer each part into its own `<g id="arm_upper_l">`. That yields crisp, scalable, recolourable parts and lets mouths/eyes be simple hand-authored SVG paths that an LLM can write (few shapes, flat colours), which fits "everything moves" and avoids mouth-consistency drift.
- LLM-drawn full characters from scratch would not match the existing ChatGPT art style closely; use SVG for simple swappable features (mouths, eyelids, brows), keep traced art for the body.

### Gaps
- No head-to-head quality comparison of vtracer on ChatGPT-style flat cartoons with soft shading found; shading gradients will posterize into bands.
