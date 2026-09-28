# Local open-source AI animators for 2D cartoon art on an M5 MacBook (16 GB), as of Sept 2026

Scope: turn a flat ChatGPT-image-style cartoon (bold outlines, cel shading) into short animated shots (lip sync to a Hindi voice file, expressions, head motion, maybe body/walk), running locally on Apple Silicon (MPS/MLX/CPU, no NVIDIA). Researched 2026-09-28. Note: no em-dashes used in this file (project rule); " - " separates claim from source.

## Q1. Which models work on non-photoreal cartoon faces?

### Takeaway
Cartoon support is claimed or shown for LatentSync (anime, but needs a video input), JoyVASA (+LivePortrait), InfiniteTalk (v1.5 claims anime), HunyuanVideo-Avatar, Sonic, EchoMimicV3 (paper claim), and ToonCrafter (made for cartoons). Most talking-head models are trained on real faces and have no documented cartoon results. For bold-outline cel art, the face-keypoint models (LivePortrait, SadTalker, Wav2Lip) depend on a face detector finding the cartoon face, which is the main risk.

### Cited Findings
- LivePortrait (Kuaishou/Kling): humans mode plus a separate animals mode; the README does not describe a dedicated cartoon mode - [LivePortrait GitHub](https://github.com/KlingAIResearch/LivePortrait). Secondary sources say it animates "real photos, cartoons, and artistic images" - [search summary of gaga.art / liveportrait sources](https://gaga.art/blog/liveportrait/) (secondary, not primary).
- JoyVASA (JD Health) "can drive portraits of humans, animations, artworks, and animals at the same time" because its motion generation is identity-independent; it uses LivePortrait as the renderer - [JoyVASA paper](https://arxiv.org/html/2411.09209v4); [JoyVASA GitHub](https://github.com/jdh-algo/JoyVASA).
- LatentSync (ByteDance) shows anime examples (taken from VASA-1 anime demos) - [LatentSync GitHub](https://github.com/bytedance/LatentSync). Marketing pages say it drives "photorealistic digital humans or anime characters" - [latentsync.org](https://www.latentsync.org/) (third-party site).
- InfiniteTalk v1.5 swaps Wav2Vec2 for Whisper-Large and "generalizes to stylized domains (anime, animals, complex real-world conditions)" - [Creepybits comparison](https://zanno.se/lets-talk-multitalk-infinitetalk-wan-s2v/); repo also mentions stylized-domain support - [InfiniteTalk GitHub](https://github.com/MeiGen-AI/InfiniteTalk).
- HunyuanVideo-Avatar handles "photorealistic, cartoon, 3D-rendered, and anthropomorphic characters" - [HunyuanVideo-Avatar GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar).
- Sonic repo shows anime example inputs (e.g. anime1.png) - [Sonic GitHub](https://github.com/jixiaozhong/Sonic).
- EchoMimicV3 paper claims cartoon-style performance "on par with" HunyuanAvatar and FantasyTalk - [EchoMimicV3 arXiv](https://arxiv.org/abs/2507.03905); but the repo README shows no cartoon examples and focuses on realistic humans - [EchoMimicV3 GitHub](https://github.com/antgroup/echomimic_v3).
- SadTalker docs make no mention of anime/cartoon support - [SadTalker GitHub](https://github.com/OpenTalker/SadTalker).
- ToonCrafter is built specifically for cartoon interpolation between two keyframes (plus sketch colorization), output up to 512x320, up to 16 frames - [ToonCrafter GitHub](https://github.com/Doubiiu/ToonCrafter); [ToonCrafter HF card](https://huggingface.co/Doubiiu/ToonCrafter).
- Meta Animated Drawings rigs a drawn human figure and retargets any BVH motion (e.g. walk) onto it via motion + retarget configs - [AnimatedDrawings README](https://github.com/facebookresearch/AnimatedDrawings/blob/main/README.md).
- General image-to-video models (Wan 2.1/2.2, LTX, Hunyuan Video, SkyReels, SVD) are prompt-driven and style-agnostic; Draw Things lists SkyReels as "human-focused ... optimized for facial animations" - [Draw Things wiki](https://wiki.drawthings.ai/wiki/Video_Generation_Basics).

### Inferences
- For our cel-shaded "Mummy and Beta" art, the most cartoon-proven talking-head path is JoyVASA-style audio-driven LivePortrait (motion keypoints, keeps the drawing's pixels, so outlines and colors stay intact). Diffusion talking-head models (Hallo, EchoMimic, Sonic, Hunyuan-Avatar) re-render the whole frame and tend to drift the art style.
- Animated Drawings is the only listed tool that gives true walking/body motion from a static drawing without diffusion, but it expects a full-body, front-facing figure separated from the background; the look is "paper puppet" rather than painterly.

### Gaps
- No primary before/after evidence found of LivePortrait, Wav2Lip, MuseTalk or SadTalker on bold-outline cel-shaded Indian-family cartoons specifically; needs a local test.
- AniPortrait, V-Express, Hallo/Hallo2/Hallo3, EchoMimic v1/v2: not researched in depth (tool-call budget); no cartoon evidence gathered.

## Q2. Does audio lip sync work for Hindi?

### Takeaway
All the audio-driven models map audio features (wav2vec2 or Whisper) to mouth shapes, not text, so they are language-agnostic in principle; none claims Hindi. Whisper-based models (LatentSync, InfiniteTalk v1.5, MuseTalk) are the best bet since Whisper was trained on multilingual audio including Hindi.

### Cited Findings
- LatentSync uses Whisper for audio embeddings; v1.5 "improves performance on Chinese videos" - [LatentSync GitHub](https://github.com/bytedance/LatentSync).
- InfiniteTalk v1.5 uses Whisper-Large for "more accurate lip synchronization" - [Creepybits](https://zanno.se/lets-talk-multitalk-infinitetalk-wan-s2v/); the repo's base model uses Chinese-wav2vec2-base - [InfiniteTalk GitHub](https://github.com/MeiGen-AI/InfiniteTalk).
- EchoMimicV3 ships English (wav2vec2-base-960h) and Chinese (chinese-wav2vec2-base) audio encoders only - [EchoMimicV3 GitHub](https://github.com/antgroup/echomimic_v3).
- JoyVASA uses wav2vec2, trained on a private Chinese set plus two English sets "ensuring better multilingual support" - [JoyVASA paper](https://arxiv.org/html/2411.09209v4).
- JoyVASA's lip-sync scores lag some baselines ("slightly lower level of synchronization") - [JoyVASA paper](https://arxiv.org/html/2411.09209v4).
- Wav2Lip is "zero-shot" for any speaker - [lipsync.com, Jan 2026](https://lipsync.com/blog/open-source-lip-sync).

### Inferences
- Hindi is phonetically close enough to the training languages that visemes (open/closed/round mouth) should track; a cartoon mouth needs only coarse sync. English-only wav2vec2-960h (EchoMimicV3 default) is the weakest choice for Hindi.

### Gaps
- No published Hindi lip-sync evaluation found for any of these models.

## Q3. Apple Silicon / MPS support and realistic speed (5 s, 720x1280, 16 GB)

### Takeaway
Only a few run on Mac at all: LivePortrait (official MPS, humans mode only), SadTalker (Mac install doc), Animated Drawings (tested on macOS), FramePack (Mac fork), MuseTalk (community MLX port), LTX-2.x (MLX port and Draw Things), and Wan 2.1/2.2 (Draw Things, ComfyUI GGUF). Diffusion video models at 720x1280 for 5 s are effectively out of reach on 16 GB: published Mac numbers are from 64-128 GB machines and still take minutes to hours. Most talking-head diffusion repos (Sonic, Hunyuan-Avatar, InfiniteTalk, EchoMimicV3, LatentSync) are Linux/CUDA only.

### Cited Findings
- LivePortrait: Apple Silicon supported via `PYTORCH_ENABLE_MPS_FALLBACK=1`, "maybe 20x slower than RTX 4090"; animals mode NOT supported on macOS (X-Pose op is Linux/Windows + NVIDIA only) - [LivePortrait GitHub](https://github.com/KlingAIResearch/LivePortrait).
- MuseTalk: open issue asking about macOS install problems - [MuseTalk issue #393](https://github.com/TMElyralab/MuseTalk/issues/393); a community MLX port of MuseTalk 1.5 is torch-free, macOS 14+, targets <=4 GB unified memory and 30 FPS - [musetalk-mlx](https://github.com/dahai80/musetalk-mlx) (small community project, maturity unverified). MuseTalk ran 8 s of video in 5 min on an RTX 3050 Ti laptop, 4 GB VRAM fp16 - [Spheron blog 2026](https://www.spheron.network/blog/self-host-ai-avatar-generator-heygen-alternative-2026/).
- SadTalker has a dedicated macOS install tutorial in its docs - [SadTalker GitHub](https://github.com/OpenTalker/SadTalker).
- Animated Drawings tested on macOS Ventura 13.2.1 and Ubuntu 18.04 - [AnimatedDrawings README](https://github.com/facebookresearch/AnimatedDrawings/blob/main/README.md).
- Sonic: NVIDIA CUDA, tested on a single 32 GB GPU, Linux only - [Sonic GitHub](https://github.com/jixiaozhong/Sonic).
- HunyuanVideo-Avatar: Linux only; min 24 GB for 704x768 x129 frames ("very slow"), later 10 GB single-GPU mode (June 2025) - [HunyuanVideo-Avatar GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar).
- InfiniteTalk: Wan2.1-I2V-14B base, requires CUDA 12.1, no Mac mention; low-VRAM and FP8 options - [InfiniteTalk GitHub](https://github.com/MeiGen-AI/InfiniteTalk). FP8 checkpoints fail on Metal ("Undefined type Float8_e4m3fn") - [lilting.ch, Mar/Apr 2026](https://lilting.ch/en/articles/ltx2-wan22-mac-local-video-gen).
- EchoMimicV3 Flash: 12 GB VRAM for 768x768 at 8 steps, 6.5 GB for 768x512; no Mac mention - [EchoMimicV3 GitHub](https://github.com/antgroup/echomimic_v3); [search summary of repo](https://huggingface.co/BadToBest/EchoMimicV3).
- LatentSync: 8 GB (v1.5) or 18 GB (v1.6) VRAM inference, no Mac mention - [LatentSync GitHub](https://github.com/bytedance/LatentSync).
- Wan 2.2 TI2V-5B: official needs >=24 GB VRAM (with offload), 720p = 1280x704 or 704x1280 at 24 fps, 5 s 720p "under 9 minutes" on one consumer GPU; no Mac mention - [Wan2.2-TI2V-5B HF card](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B). About 4 min for 5 s 480p on RTX 4090 without optimizations - [stable-diffusion-art](https://stable-diffusion-art.com/wan-2-2-image-to-video/).
- Mac benchmark (M1 Max 64 GB, GGUF): Wan 2.2 14B, 832x480, 33 frames = 82 min 45 s; LTX-2 dev 512x288, 33 frames = 6 min 54 s; LTX-2 official 2-stage pipeline produced NaN garbage on MPS; author concluded LTX-2 on Mac "not feasible" - [lilting.ch](https://lilting.ch/en/articles/ltx2-wan22-mac-local-video-gen).
- Draw Things (native Mac app) supports LTX-2.3 (I2V with sound), Wan 2.1 (1.3B/14B, up to 720p, 81 frames), Wan 2.2, Hunyuan Video, SkyReels, SVD; Wan 2.1 1.3B works on 8 GB devices, 14B ideally >=32 GB; CausVid LoRAs allow 4-12 steps - [Draw Things wiki](https://wiki.drawthings.ai/wiki/Video_Generation_Basics). No talking-head/lip-sync model listed there.
- ltx-2-mlx (pure MLX port of LTX-2.3/2.5): on M5 Pro 64 GB, 704x448 49 frames = ~40 s; 1280x704 121 frames (5 s) = 207.5 s but peaked at 76 GB; distilled at 704x448 needs ~21 GB (int8); "Smaller Macs can use int4, shorter clips, or --low-ram"; has a `lipdub` command (LipDub IC-LoRA, needs a reference video) - [ltx-2-mlx GitHub](https://github.com/janishar/ltx-2-mlx).
- LTX2.3 Image+Audio-to-Video lip sync on MPS: recommends 128 GB, peaks 65-70 GB, ~10 min per chunk on M5 Max 128 GB; MPS forces STG off and caps steps at 10 - [LTX2.3-ImageAudioToVideo](https://github.com/techfreakworm/LTX2.3-ImageAudioToVideo).
- LTX-Video (older 0.9.x line, incl. 2B distilled): MPS tested with PyTorch 2.3.0; 2B distilled needs 8 or fewer steps, ~15x faster than non-distilled - [LTX-Video GitHub / PyPI summary](https://pypi.org/project/ltx-video/). A claim of "4-6 minutes per 10-second clip at 1080p" on M3/M4 appeared in a search summary but I could not trace it to a primary benchmark; treat as unreliable.
- FramePack Mac fork (brandon929): MPS; default resolution 416 (maybe 480); >30 GB download; M4 Max 128 GB took ~22 min for 5 s I2V vs ~6 min on RTX 4090 - [brandon929/FramePack](https://github.com/brandon929/FramePack); [ASCII.jp / TechnoEdge coverage](https://www.techno-edge.net/article/2025/04/28/4319.html). Upstream needs >=6 GB GPU memory.

### Inferences
- Realistic on M5 16 GB: LivePortrait/JoyVASA (keypoint warping, light models), SadTalker, MuseTalk-MLX, Animated Drawings, and Wan 2.1 1.3B or LTX distilled at low resolution (480p class) in Draw Things, then upscale. A native 720x1280 5 s diffusion clip on 16 GB is likely tens of minutes to hours, if it fits at all (extrapolated from 64 GB numbers above; unverified on 16 GB).
- Because our reels already composite scenes in HyperFrames, generating only the character (small crop, e.g. 512x512 face) and compositing it is far cheaper than generating full 720x1280 frames.

### Gaps
- No published M5 (base) 16 GB benchmark found for any model here; speeds must be measured locally.
- Hallo/Hallo2/Hallo3, AniPortrait, V-Express, AnimateDiff, Wan 2.1 1.3B Mac timing not verified.

## Q4. Model download sizes

### Takeaway
Keypoint models are small (hundreds of MB); diffusion video stacks are 20-30+ GB, which is a "download big things" side effect per project rules.

### Cited Findings
- Wan 2.2 14B GGUF stack (two Q4_K_S experts 8.75 GB each + 6.04 GB text encoder + VAE) about 24 GB; LTX-2 GGUF stack (12 GB model + 6.8 GB Gemma 3 + 2.7 GB connector + 2.3 GB VAE) about 24 GB - [lilting.ch](https://lilting.ch/en/articles/ltx2-wan22-mac-local-video-gen).
- FramePack: "more than 30GB" from Hugging Face - [brandon929/FramePack](https://github.com/brandon929/FramePack).
- LTX2.3 Image+Audio pipeline: ~50 GB disk - [LTX2.3-ImageAudioToVideo](https://github.com/techfreakworm/LTX2.3-ImageAudioToVideo).
- EchoMimicV3 is 1.3B parameters (Wan2.1-Fun-V1.1 base) - [EchoMimicV3 GitHub](https://github.com/antgroup/echomimic_v3). Wan 2.2 TI2V-5B is 5B dense - [HF card](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B).

### Gaps
- Exact byte sizes for LivePortrait, SadTalker, MuseTalk, JoyVASA, Animated Drawings, ToonCrafter weights not collected (from memory they are sub-5 GB, but unverified here).

## Q5. Licenses (commercial / social-media use)

### Takeaway
Clean for a monetizable Instagram brand: LivePortrait code and JoyVASA (MIT, but see InsightFace), SadTalker (now Apache 2.0), MuseTalk (MIT), LatentSync (Apache 2.0), EchoMimicV3 (Apache 2.0), InfiniteTalk (Apache 2.0), Wan 2.2 (Apache 2.0), ToonCrafter (Apache 2.0 per HF), Animated Drawings library (MIT), FramePack (MIT). Not allowed: Wav2Lip (research/personal only) and Sonic (CC BY-NC-SA). Check separately: LTX-2 weights (Lightricks own license), HunyuanVideo-Avatar (Tencent license), InsightFace detection weights.

### Cited Findings
- LivePortrait and JoyVASA are MIT, but upstream use InsightFace buffalo_l detectors, which are non-commercial; a mediapipe (Apache-2.0) swap is a commercial-clean alternative - [omniavatar-core liveportrait-joyvasa package docs](https://pkg.go.dev/github.com/plexusone/omniavatar-core/providers/liveportrait-joyvasa); LivePortrait README flags InsightFace licensing - [LivePortrait GitHub](https://github.com/KlingAIResearch/LivePortrait).
- SadTalker: Apache 2.0, "updated from previous non-commercial restriction" - [SadTalker GitHub](https://github.com/OpenTalker/SadTalker); some secondary sources still say non-commercial - [sync.so blog](https://sync.so/blog/the-best-free-open-source-lipsync-tools-2) (stale).
- Wav2Lip: results "should only be used for research/academic/personal purposes"; commercial via Sync Labs - [Wav2Lip GitHub](https://github.com/Rudrabha/Wav2Lip). A third-party site claiming commercial use is allowed ([wav2lip.org](https://www.wav2lip.org/)) contradicts the official repo; trust the repo.
- Sonic: CC BY-NC-SA 4.0, "our license is non-commercial" - [Sonic GitHub](https://github.com/jixiaozhong/Sonic).
- MuseTalk: MIT - [Spheron blog](https://www.spheron.network/blog/self-host-ai-avatar-generator-heygen-alternative-2026/).
- LatentSync: Apache-2.0 - [LatentSync GitHub](https://github.com/bytedance/LatentSync).
- EchoMimicV3: Apache 2.0 - [EchoMimicV3 GitHub](https://github.com/antgroup/echomimic_v3).
- InfiniteTalk: Apache 2.0 - [InfiniteTalk GitHub](https://github.com/MeiGen-AI/InfiniteTalk).
- Wan2.2-TI2V-5B: Apache 2.0 - [HF card](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B).
- ToonCrafter: Apache-2.0 - [ToonCrafter HF / search summary](https://huggingface.co/Doubiiu/ToonCrafter).
- Animated Drawings: library MIT (commercial OK); the web demo's terms prohibit commercial use - [AI Dude summary](https://aidude.info/tools/animated-drawings); [AnimatedDrawings README](https://github.com/facebookresearch/AnimatedDrawings/blob/main/README.md).
- FramePack: MIT - [brandon929/FramePack](https://github.com/brandon929/FramePack).
- ltx-2-mlx code MIT; LTX-2 weights under Lightricks' own license, check model card - [ltx-2-mlx](https://github.com/janishar/ltx-2-mlx).
- daVinci-MagiHuman (2026, 15B): Apache 2.0, but needs H100 80 GB - [Spheron blog](https://www.spheron.network/blog/self-host-ai-avatar-generator-heygen-alternative-2026/).

### Gaps
- HunyuanVideo-Avatar license text and any territory exclusions not extracted. LTX-2 community license revenue threshold not verified. Hallo series, AniPortrait, V-Express, AnimateDiff licenses not checked.

## Q6. Output quality and failure modes

### Takeaway
Keypoint/warp models (LivePortrait, SadTalker) keep identity but distort on large poses and give limited body motion; GAN mouth-inpainters (Wav2Lip) blur; diffusion models give richer motion but drift identity/style and are slow. Cartoon-specific interpolation (ToonCrafter) is low-res and short.

### Cited Findings
- LivePortrait "exhibits suboptimal performance when handling large pose variations"; JoyVASA quality is bounded by LivePortrait, especially at extreme head poses - [JoyVASA paper](https://arxiv.org/html/2411.09209v4).
- Wav2Lip: accurate sync but "slightly blurry," worse at higher resolution; SadTalker gives head motion from one photo but "lip sync accuracy is less precise than Wav2Lip's"; MuseTalk gives sharper mouths than GANs but "results vary by face type and lighting"; LatentSync has strong identity preservation - [lipsync.com, Jan 2026](https://lipsync.com/blog/open-source-lip-sync).
- LatentSync base resolution 256x256 (v1.6 adds 512x512 to reduce blurriness) and requires a video input, not a still image - [LatentSync GitHub](https://github.com/bytedance/LatentSync). Same for MuseTalk (re-lips an existing photo/video) - [Spheron blog](https://www.spheron.network/blog/self-host-ai-avatar-generator-heygen-alternative-2026/).
- LTX-2 on Mac: I2V gave "either static frames or motion instability depending on control strength"; T2V "subject unidentifiable" - [lilting.ch](https://lilting.ch/en/articles/ltx2-wan22-mac-local-video-gen).
- ToonCrafter: max 512x320, 16 frames - [ToonCrafter GitHub](https://github.com/Doubiiu/ToonCrafter).

### Inferences
- A practical two-stage path on this Mac: (a) make a short idle/head-motion clip of the cartoon (LivePortrait driven by a template video, or an I2V model at low res), then (b) lip sync it to the Hindi audio with a video-input lip-syncer (LatentSync/MuseTalk). Stage (b) on Mac is only proven via the MuseTalk MLX port.

### Gaps
- No first-hand failure reports for cel-shaded outlines (e.g. line wobble, mouth-interior hallucination) found.

## Q7. Ease of scripting (Python/CLI) and project staleness

### Takeaway
LivePortrait, SadTalker, LatentSync, Animated Drawings, InfiniteTalk and Wan all have CLI entry points. Several projects are stale (SadTalker last notable update June 2023; Sonic Jan-May 2025; LatentSync last release June 2025); active in 2026: EchoMimicV3 (Jan 2026), InfiniteTalk/LongCat (May 2026), LTX-2.x MLX ports, Draw Things.

### Cited Findings
- LivePortrait: `python inference.py -s <source> -d <driving>`; animals model update Jan 2025 - [LivePortrait GitHub](https://github.com/KlingAIResearch/LivePortrait). A community issue proposes JoyVASA audio-driven integration - [LivePortrait issue #465](https://github.com/KwaiVGI/LivePortrait/issues/465).
- SadTalker: CLI, Gradio, SD-WebUI extension; `--still` mode; last listed update June 12, 2023 - [SadTalker GitHub](https://github.com/OpenTalker/SadTalker).
- LatentSync v1.6 June 11, 2025; v1.5 March 14, 2025 - [LatentSync GitHub](https://github.com/bytedance/LatentSync).
- EchoMimicV3 Flash-pro Jan 22, 2026; AAAI 2026; ComfyUI node exists - [EchoMimicV3 GitHub](https://github.com/antgroup/echomimic_v3); [ComfyUI_EchoMimic](https://github.com/smthemex/ComfyUI_EchoMimic).
- InfiniteTalk released Aug 19, 2025; LongCat-Video-Avatar-1.5 released May 21, 2026; ComfyUI branch and Gradio demo - [InfiniteTalk GitHub](https://github.com/MeiGen-AI/InfiniteTalk).
- Sonic released Jan 14, 2025 (CVPR 2025) - [Sonic GitHub](https://github.com/jixiaozhong/Sonic).
- HunyuanVideo-Avatar weights May 28, 2025 - [HunyuanVideo-Avatar GitHub](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar).
- ltx-2-mlx has CLI commands incl. `lipdub`, `--low-ram`, int4/int8 quantization - [ltx-2-mlx](https://github.com/janishar/ltx-2-mlx). Native Mac app wrappers exist for LTX-2/2.3/2.5 - [ltx-video-mac](https://github.com/james-see/ltx-video-mac).
- FramePack Mac fork is a Gradio app (`--port`, `--output_dir`) - [brandon929/FramePack](https://github.com/brandon929/FramePack).
- Draw Things is a GUI app (Mac App Store) - [Draw Things downloads](https://drawthings.ai/downloads/).

### Inferences
- Best scriptable Mac-native shortlist to test first: (1) LivePortrait (MPS) with a JoyVASA audio-to-motion front end, swapping InsightFace for mediapipe for license cleanliness; (2) musetalk-mlx for mouth re-sync; (3) Animated Drawings for walk cycles; (4) Wan 2.1 1.3B / Wan 2.2 5B or LTX distilled in Draw Things or ComfyUI at 480p for generic motion shots, then upscale. Skip Wav2Lip and Sonic (non-commercial) and CUDA-only heavy models (Hunyuan-Avatar, InfiniteTalk 14B, Hallo3, MagiHuman).

### Gaps
- Whether JoyVASA runs on MPS was not verified. Draw Things CLI/scripting (it has an HTTP API per general knowledge) not verified in this pass.
