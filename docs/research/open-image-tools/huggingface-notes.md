# Open image tools: Hugging Face notes (2026-10-15)

Why: ChatGPT's daily image cap blocked art. Goal: a reliable, mostly open-source way to make the fixed
cast (Mummy, Papa, Beta as Sourabh's avatar) now, and manga pages and animation later.

Machine: Apple M5 MacBook, 16 GB unified memory, 104 GB free disk, no NVIDIA GPU.
HF account `sourabhbgp1994` is a free account (not PRO), checked with `hf_whoami`.

Sources: live Hub data via the HF MCP (trending, repo details, README and LICENSE files read directly),
the official ZeroGPU doc, the mflux GitHub README, the Draw Things App Store listing, and a few
third-party guides (marked "third party"). Nothing was installed, downloaded or generated.

## Read this first: licence traps

- **Qwen-Image-2.1 and 2.1-Turbo are the top trending models and are NON-COMMERCIAL.** Their LICENSE
  is the "Qwen RESEARCH LICENSE AGREEMENT" (2026-09-20): "FOR NON-COMMERCIAL PURPOSES ONLY", where
  non-commercial means "research or evaluation purposes only". Every GGUF, Turbo, Lightning,
  "uncensored" or mflux quant of 2.1 inherits this. A monetised Instagram channel is commercial. Do
  not build on it unless Qwen grants a licence. The older **Qwen-Image-2512** and
  **Qwen-Image-Edit-2511** are Apache 2.0 and fine.
- **Anima** (`circlestone-labs/Anima`, the best pure-anime model trending) is under the "CircleStone
  Labs Non-Commercial License v1.2": no revenue-generating use and no use that "has impact on
  third-party end users". Outputs are excluded from "Derivatives", but the model itself may only be
  used for a Non-Commercial Purpose, so a monetised channel is out.
- **FLUX.2-klein-9B, FLUX.1-dev, FLUX.1-Kontext-dev**: FLUX Non-Commercial License. BFL's own help
  page says 9B is "non-commercial local use; commercial use requires API" (third party quoting BFL).
  Avoid. **FLUX.2-klein-4B is Apache 2.0** and fine.
- **Krea 2** (Turbo/Raw): Krea 2 Community License, commercial use only while total annual revenue
  is under USD 1M (krea.ai licensing page). Fine for him today, but gated, 12.8B, and a moving
  threshold to watch.
- **MiniMax-H3** (video): MiniMax H3 Community License excludes the EU, UK, South Korea and USA.
  India is inside. Commercial use free under USD 20M revenue; outputs may not be used to improve
  other AI models. 33B, so hosted only anyway.
- **LTX-2.x** (video): LTX-2.x Community License, free commercial use under USD 10M annual revenue.

Commercial use here means: images or videos posted on a monetised Instagram channel. Licences
marked OK below allow that. Always keep a copy of the LICENSE text with the model when downloaded.

## Need 1: text-to-image base models for cartoon/anime

| Model | Repo id | Licence | Size / memory | 16 GB Mac? | Free hosted | Strengths | Weaknesses |
|---|---|---|---|---|---|---|---|
| Z-Image-Turbo | `Tongyi-MAI/Z-Image-Turbo` (base: `Tongyi-MAI/Z-Image`) | Apache 2.0, OK | 6.15B; repo ships fp32 (24.6 GB transformer + 8 GB encoder); ~12 GB transformer in bf16, ~10 GB total at 8-bit | Yes, 8-bit or 4-bit in Draw Things or mflux. Third party: ~12 s per image at 4-bit on 16 GB (chip not stated) | Official Space `Tongyi-MAI/Z-Image-Turbo` (MCP server); already wired into Claude here as the `gr1_z_image_turbo_generate` tool | Fast (8 steps), natural-language prompts, 9.4M downloads, big LoRA/ControlNet ecosystem, LoRA training in mflux and Draw Things | Default look leans realistic; cartoon style needs prompting or a style LoRA |
| FLUX.2-klein-4B | `black-forest-labs/FLUX.2-klein-4B` (Base variant for LoRA training) | Apache 2.0, OK | 3.9B; single file 7.75 GB bf16 | Yes, comfortably (~4 GB at 8-bit). Third party: ~8 s at 8-bit on 16 GB | Official Space `black-forest-labs/FLUX.2-klein-4B` | Text-to-image AND edit in one model, up to 4 reference images, smallest modern model, LoRA training on Mac | Smaller model, less detail than 9B / Qwen; weaker anime knowledge than danbooru models |
| Qwen-Image-2512 | `Qwen/Qwen-Image-2512` | Apache 2.0, OK | 20.4B | No in practice (Q4 transformer ~12 GB plus a 7B text encoder) | Space `Qwen/Qwen-Image-2512` | Best text rendering and prompt following among the commercial-OK set | Too big for this Mac; hosted quota only |
| Animagine XL 4.0 | `cagliostrolab/animagine-xl-4.0` | openrail++ (CreativeML Open RAIL++-M), OK with use restrictions | 2.6B SDXL, ~6.5 GB | Yes, easily, any app | Space `Asahina2K/animagine-xl-4.0` | Pure anime look, tiny, mature SDXL tools (OpenPose, IP-Adapter, LoRA everywhere) | Danbooru tags, Japanese anime bias, weak natural language, hands |
| Illustrious XL v2.0 | `OnomaAIResearch/Illustrious-XL-v2.0` | creativeml-openrail-m, OK with use restrictions | SDXL, ~6.5 GB | Yes, easily | Many SDXL Spaces | Strong anime base, huge LoRA ecosystem | Same SDXL limits; many popular merges are NSFW-focused |
| NoobAI XL 1.1 | `Laxhar/noobai-XL-1.1` | Fair AI Public License 1.0-SD (outputs OK; shared derivatives must stay open) | SDXL, ~6.5 GB | Yes | `gokaygokay/NoobAI-Animagine-T-ponynai3` | Illustrious-based, very strong anime | Tagged "not-for-all-audiences"; tag prompting only |
| Krea 2 Turbo | `krea/Krea-2-Turbo` (gated) | Krea 2 Community, OK under USD 1M revenue | 12.8B | Borderline: mflux 8-bit build `mflux-community/krea-2-turbo-mflux-q8` exists; Draw Things supports it | Space `krea/Krea-2` | High aesthetics, 8 steps | Revenue cap, gated, photo focus, heavy |
| Qwen-Image-2.1 / Turbo | `Qwen/Qwen-Image-2.1` | **Qwen Research, NON-COMMERCIAL** | 7.1B + 8B text encoder | Yes (mflux 4/8-bit quants exist) | Space `Qwen/Qwen-Image-2.1` | Strongest current open model, edit + 10 refs + RGBA in one | **Blocked by licence** |
| Anima | `circlestone-labs/Anima` | **CircleStone NON-COMMERCIAL** | 2B | Yes (Draw Things lists "Anima Preview 3") | `akhaliq/Anima-2.9B` etc. | Best pure-anime quality | **Blocked by licence** |
| Ming-Image-0.1-Design | `inclusionAI/Ming-Image-0.1-Design` | MIT, OK | 6.15B + 16B MoE text encoder | No (text encoder too big) | `inclusionAI/ming-image-0-1-design-demo` | Graphic design, text, RGBA | Two days old, design not characters |

## Need 2: consistent characters (edit/reference models and LoRA training)

### Reference and edit models

| Model | Repo id | Licence | Size / memory | 16 GB Mac? | Free hosted | Strengths | Weaknesses |
|---|---|---|---|---|---|---|---|
| FLUX.2-klein-4B (edit mode) | `black-forest-labs/FLUX.2-klein-4B` | Apache 2.0, OK | 7.75 GB bf16 | **Yes**, the only modern multi-reference editor that fits comfortably | `black-forest-labs/FLUX.2-klein-4B`, `prithivMLmods/Flux.2-Klein-Edit-Ultra-Fast` | Up to 4 reference images (cast sheet + pose + background), edits in seconds | Identity holds less tightly than a trained LoRA; small model |
| Qwen-Image-Edit-2511 | `Qwen/Qwen-Image-Edit-2511` | Apache 2.0, OK | 20B; GGUF `unsloth/Qwen-Image-Edit-2511-GGUF` Q4_K_M = 13.2 GB, Q3_K_M = 9.9 GB, plus 7B text encoder | **No** locally (Q4 + encoder exceeds 16 GB with the OS); Q2/Q3 maybe in Draw Things, slow and lossy | Space `Qwen/Qwen-Image-Edit-2511`; multi-angle LoRA `fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA` | Best commercial-OK editor: "improved character consistency", multi-image, angle-change LoRAs | Hosted only for us, so it eats the 5 min/day ZeroGPU quota |
| Qwen-Image-2.1 (edit) | `Qwen/Qwen-Image-2.1` | **NON-COMMERCIAL** | 7.1B | Yes | yes | 10 references, identity preservation | **Blocked by licence** |
| FLUX.1-Kontext-dev | `black-forest-labs/FLUX.1-Kontext-dev` | FLUX Non-Commercial | 12B | Slow | yes | Pioneer of in-context editing | Superseded by klein-4B; licence blocked |
| Krea 2 identity edit | `conradlocke/krea2-identity-edit` | Krea 2 Community (USD 1M cap) | 12.8B base | Borderline | Space of same name | Identity edits | Community LoRA, revenue cap |

### LoRA training of one character from about 20 images

A cast LoRA is the real answer to consistency: one LoRA per character (or one with three trigger
words) trained on the existing approved ChatGPT cast sheets and reel panels.

| Tool | Licence | Where it runs | Models it trains | Free? | Notes |
|---|---|---|---|---|---|
| Draw Things (built-in trainer) | Free app with optional paid tiers (Draw Things+ USD 8.99); app is not fully open source (a partial community edition is on GitHub) | On the Mac | App Store notes (v26.1013.0): "LoRA training for FLUX.2 [klein] 4B / 9B / Z Image / Qwen Image", plus ERNIE Image and Anima Preview 3; SDXL long supported | Yes | Easiest path, GUI. Speed on 16 GB not published: expect hours per LoRA, benchmark first |
| mflux (`mflux-train`) | MIT | On the Mac (MLX) | README table: Z-Image and FLUX.2 (Krea 2 credited in a PR) | Yes | CLI. Z-Image example config: 8-bit, LoRA rank 8. Strictly FOSS |
| ai-toolkit (ostris) | MIT | NVIDIA GPU (24 GB reference configs; 12 GB+ for klein-4B per BFL docs). No confirmed Mac path | Z-Image, FLUX.2 klein, Qwen-Image, SDXL, LTX, Wan | Yes on free cloud | The community standard trainer |
| OneTrainer, kohya_ss | GPL / Apache | NVIDIA GPU | SDXL, FLUX, Z-Image, Qwen (OneTrainer) | Yes on free cloud | Kohya is the classic SDXL path |
| Kaggle notebooks | Free | Cloud T4 x2 / P100, ~30 h per week, 9 h sessions (third party) | Anything ai-toolkit or kohya trains that fits 16 GB VRAM | Yes | Best free cloud for training. 20 to 60 min per SDXL character LoRA on free GPUs (third party) |
| Google Colab free | Free | T4, variable hours, 12 h sessions | Same | Yes | Throttles at peak; save to Drive |
| HF ZeroGPU Spaces | Free tier 5 min/day | Cloud | Some trainer Spaces exist (e.g. `ltx-community/ltx2-lora-trainer`, `AiSudo/Z-Image-to-LoRA`) | Quota far too small | Training takes 10 to 60+ GPU minutes; not viable on a free account |

## Need 3: pose and expression control

| Tool | Repo id | Licence | For base | 16 GB Mac? | Notes |
|---|---|---|---|---|---|
| Z-Image ControlNet Union 2.1 | `alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1` (base: `alibaba-pai/Z-Image-Fun-Controlnet-Union-2.1`) | Apache 2.0, OK | Z-Image | Yes (mflux lists Union ControlNet for Z-Image) | Pose, depth, canny in one; Space `AiSudo/ZIT-Controlnet` |
| xinsir ControlNet Union SDXL | `xinsir/controlnet-union-sdxl-1.0` | Apache 2.0, OK | SDXL / Animagine / Illustrious | Yes | Most mature pose control there is |
| xinsir OpenPose SDXL | `xinsir/controlnet-openpose-sdxl-1.0` | Apache 2.0, OK | SDXL | Yes | Best SDXL OpenPose |
| IP-Adapter (SDXL) | `h94/IP-Adapter` | Apache 2.0, OK | SDXL | Yes | Style or face from a reference image; helps with the cast without training |
| FLUX.2 klein reference images | built in | Apache 2.0 | klein-4B | Yes | Pass a pose sketch or stick figure as one of the 4 references; no ControlNet needed. Klein ControlNets are scarce (only `DiffSynth-Studio/Template-KleinBase4B-ControlNet`, 1 like) |
| Qwen-Image-Edit-2511 angle LoRA | `fal/Qwen-Image-Edit-2511-Multiple-Angles-LoRA` | check card; base Apache 2.0 | Qwen-Image-Edit-2511 | No (hosted) | Turn a character to a new camera angle |
| Draw Things pose editor | in app | app | SDXL, FLUX, Z-Image | Yes | Built-in pose editor plus "full ControlNet support" per App Store |

Expressions: easiest is a cast LoRA plus prompt ("angry, eyebrows down, mouth open"), then fix with a
klein-4B edit ("same character, make her smile"). Mouths for lip flap can be made the same way.

## Need 4: image-to-video and animation

| Model | Repo id | Licence | Size | 16 GB Mac? | Free hosted | Strengths | Weaknesses |
|---|---|---|---|---|---|---|---|
| Wan 2.2 TI2V-5B | `Wan-AI/Wan2.2-TI2V-5B`; GGUF `QuantStack/Wan2.2-TI2V-5B-GGUF` | Apache 2.0, OK | 5B (20 GB bf16 + 11 GB umT5 encoder); GGUF much smaller | **Only video model that realistically fits**, via GGUF in ComfyUI or Draw Things. Expect many minutes per short clip (no 16 GB benchmark found; a 14B Wan clip took 82 min for 2 s on a 64 GB M1 Max, third party) | Wan Spaces on ZeroGPU | Open, permissive, 720p 24 fps, text or image to video | Slow on Mac; lower quality than 14B |
| Wan 2.2 Animate | `Wan-AI/Wan2.2-Animate-14B` (new `Wan-AI/Wan2.2-Animate-2-14B`) | Apache 2.0, OK | 17B | No | `alexnasa/Wan2.2-Animate-ZEROGPU` | Drives a still character with a reference performance video (Sourabh could act a line) | Hosted only; quota |
| LTX-2.3 | `Lightricks/LTX-2.3` | LTX-2.x Community, OK under USD 10M | 22B (46 GB files; 7.6 GB distilled LoRA) | Draw Things lists it; on 16 GB expect heavy quantisation and long waits (older LTX-2 ~15 min per clip on M1 16 GB, third party) | Space `Lightricks/LTX-2-3` | Fast on NVIDIA, audio + video, first/last frame, LoRA trainer Space | Too big for comfort here |
| LTX-2.5 | `Lightricks/LTX-2.5` (gated) | LTX-2.x Community, OK under USD 10M | ~22B | No | Space `Lightricks/LTX-2.5` | Newest LTX (2026-10-11), up to 4K with upscalers | CUDA tooling, gated |
| MiniMax-H3 | `MiniMaxAI/MiniMax-H3` | MiniMax H3 Community (India OK, under USD 20M) | 33B + Qwen3-VL-32B encoder | No | `MiniMaxAI/MiniMax-H3-Turbo-Lora` and others | Strongest open video, 15 s, native audio, up to 9 reference images | Huge; key prompt pre-processor is hosted only |
| Kandinsky 6.0 Pro | `kandinskylab/Kandinsky-6.0-Pro-5s-Diffusers` | check card (gated) | large | No | | New (2026-10-12) | Unverified |
| Stable Video Diffusion | `stabilityai/stable-video-diffusion-img2vid-xt` | Stability community licence | small | Yes | | Old, small | Outdated quality |

Honest view: AI image-to-video on this Mac is an experiment, not a weekly production tool. The current
lip-flap plus HyperFrames motion (and the Blender lab) stays the main motion path. Use hosted
ZeroGPU for an occasional hero shot (one or two LTX or Wan clips per day on the free tier).

## Need 5: running on the Mac

| App / library | Licence | What it runs (relevant here) | Notes |
|---|---|---|---|
| **Draw Things** | Free app; Draw Things+ USD 8.99 optional; not fully open source | SDXL, FLUX.1, FLUX.2 (klein 4B/9B), Z-Image, Qwen Image (incl. Edit 2511), Krea 2, Wan 2.2, LTX-2.3, Anima, ControlNet, pose editor, inpaint, LoRA import and on-device LoRA training | Best Mac speed (Metal-optimised, 8-bit "S" variants faster on M4/M5, ANE hybrid mode), GUI (an HTTP API is mentioned in app docs, not checked this session). Draw Things reports M5 Max is 3.3x M4 Max (Lightning Draft on M5 Max only); base M5 not stated. **Needs Sourabh's OK: repo rule is free and open-source only; this is free but not fully open source** |
| **mflux** | MIT | Z-Image, FLUX.2 4B/9B, Krea 2, Qwen Image, Qwen Image 2.1, FLUX.1 Kontext, ControlNet (Union for Z-Image), SeedVR2 upscaler; LoRA training for Z-Image and FLUX.2 | CLI and Python, MLX native, 8-bit quantisation, easy for Claude to script. Strictly FOSS |
| **ComfyUI** (desktop for Mac) | GPL-3.0 | Everything (GGUF loaders, Wan, LTX, all ControlNets) | Most flexible, runs on PyTorch MPS. Slower than MLX/Draw Things on Mac; FP8 weights do not work on Metal (use bf16 or GGUF) |
| DiffusionBee | free, open source | Mainly SD 1.5 / SDXL | Simple but behind on new models; not recommended |

Memory rule of thumb for 16 GB unified memory: keep model files at or under about 10 to 11 GB total
(transformer + text encoder) so macOS and the browser have room. That means 8-bit or 4-bit for
Z-Image (6B), 8-bit or bf16 for klein-4B, and SDXL as is. 20B models (Qwen-Image-2512,
Qwen-Image-Edit-2511) and all 14B+ video models are hosted only. Every speed figure above is from
other chips or a third party: benchmark on his M5 on day one.

## Need 6: free hosted (Hugging Face ZeroGPU)

From the official doc (huggingface.co/docs/hub/spaces-zerogpu, read 2026-10-15):

| Account | Daily GPU quota | Queue priority |
|---|---|---|
| Not logged in | 2 min | Low |
| **Free (his account)** | **5 min** | Medium |
| PRO (about USD 9/month, price not rechecked) | 40 min, extendable with credits at USD 1 per 10 min | Highest |

- Quota resets 24 hours after first use. GPU is half an RTX Pro 6000 Blackwell (48 GB).
- A free account can host up to 2 own ZeroGPU Spaces (account older than 30 days, verified email).
- 5 min a day is roughly 10 to 30 fast images (Z-Image-Turbo, klein) or 1 to 2 short video clips.
  Enough for edits the Mac cannot do (Qwen-Image-Edit-2511), not enough for training.
- Already connected: the HF MCP exposes the `gr1_z_image_turbo_generate` tool (Z-Image-Turbo
  Space), so Claude can generate from the terminal on his quota. Not invoked during this research.
- Useful official Spaces: `Tongyi-MAI/Z-Image-Turbo`, `black-forest-labs/FLUX.2-klein-4B`,
  `Qwen/Qwen-Image-Edit-2511`, `Qwen/Qwen-Image-2512`, `Lightricks/LTX-2-3`,
  `alexnasa/Wan2.2-Animate-ZEROGPU`.
- Community Spaces with "uncensored" in the name are common; ignore them.

### Not shortlisted

- HiDream, OmniGen: not trending in 2026, 13B+ or superseded by FLUX.2-klein-4B and Qwen-Image-Edit-2511.
- HunyuanVideo: 13B+, not Mac-fit; Tencent community licence (from memory, not rechecked: excludes
  EU/UK/KR, India fine). Superseded by LTX-2.x, Wan 2.2 and MiniMax-H3 on the Hub today.
- Pony / SD 1.5 finetunes: older, NSFW-heavy ecosystems; SDXL anime models above cover the need.

## Need 7: licence summary for the recommended set

| Model / tool | Licence | Monetised Instagram OK? |
|---|---|---|
| Z-Image / Z-Image-Turbo | Apache 2.0 | Yes |
| Z-Image ControlNet Union 2.1 | Apache 2.0 | Yes |
| FLUX.2-klein-4B | Apache 2.0 | Yes |
| Qwen-Image-Edit-2511, Qwen-Image-2512 | Apache 2.0 | Yes |
| Animagine XL 4.0 | CreativeML Open RAIL++-M | Yes (follow use restrictions) |
| Illustrious XL v2.0 | CreativeML Open RAIL-M | Yes (follow use restrictions) |
| xinsir ControlNets, h94 IP-Adapter | Apache 2.0 | Yes |
| Wan 2.2 (5B, Animate) | Apache 2.0 | Yes |
| LTX-2.3 / 2.5 | LTX-2.x Community | Yes under USD 10M revenue |
| Krea 2 | Krea 2 Community | Yes under USD 1M revenue |
| MiniMax-H3 | MiniMax H3 Community | Yes in India under USD 20M |
| Qwen-Image-2.1 (all quants) | Qwen Research | **No** |
| Anima | CircleStone Non-Commercial | **No** |
| FLUX.2-klein-9B, FLUX.1-dev, FLUX.1-Kontext-dev | FLUX Non-Commercial | **No** (local) |

## Recommended stack for this Mac

**Default (modern path)**
1. Base: **Z-Image-Turbo** (Apache 2.0) at 8-bit, for new panels and backgrounds.
2. Editor: **FLUX.2-klein-4B** (Apache 2.0) for "same character, new pose / expression / prop" with
   up to 4 reference images (cast sheet, pose sketch, background).
3. Consistency: **one cast LoRA** trained on the existing approved ChatGPT cast art (about 20 images
   per character), on Z-Image (or klein-4B Base). Train on the Mac in Draw Things or `mflux-train`;
   if too slow, train free on Kaggle with ai-toolkit.
4. Pose: Z-Image ControlNet Union 2.1 (OpenPose), or a pose sketch as a klein reference.
5. App: **Draw Things** for the GUI and speed (needs his OK on the FOSS rule), **mflux** (MIT) for
   scripted batch runs Claude can drive.
6. Hosted top-up: free ZeroGPU 5 min/day for Qwen-Image-Edit-2511 (hard edits, angle changes) and
   the occasional LTX-2.3 or Wan 2.2 Animate clip.

**Fallback (proven anime path)**: Animagine XL 4.0 or Illustrious XL v2.0 (SDXL, ~6.5 GB) with xinsir
OpenPose ControlNet, IP-Adapter and an SDXL cast LoRA (kohya on Kaggle or Draw Things). Most mature
pose tools and the most tutorials, but Japanese-anime bias and tag-only prompts.

**The deciding test (before any training)**: in Draw Things, recreate Mummy, Papa and Beta from the
current reference sheets on Z-Image-Turbo, klein-4B and Animagine 4.0, same prompts, 4 images each.
Pick the base whose untrained output is closest to the current ChatGPT house look, then train the
cast LoRA on that base only.

**Animation**: keep lip flap, HyperFrames and Blender as the main motion. Wan 2.2 TI2V-5B (GGUF) is
the only local video option and is slow; treat AI video as hosted experiments.

## Main risks

- Style drift: no open model reproduces the ChatGPT cartoon look out of the box. Without a cast
  LoRA the family will not stay on model. The LoRA is mandatory, not optional.
- All speed numbers are third party or other chips. Real M5 16 GB speed for generation and
  especially LoRA training is unknown until tested.
- Draw Things training coverage comes from App Store notes; the 16 GB training time is untested.
- Licence trap: the most-hyped models (Qwen-Image-2.1, Anima, FLUX klein 9B) are non-commercial.
- Free ZeroGPU (5 min/day) is a top-up, not a pipeline; PRO (about USD 9/month, 40 min/day) is a
  side-effect decision for Sourabh.
- Local video at a weekly cadence is not practical on 16 GB.
