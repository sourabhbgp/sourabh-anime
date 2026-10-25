# Local image models for storyboards, final frames and character LoRAs (2026-10-26)

The "Short answer" ranks models for rough boards. For the bigger scope (final frames plus our own
character LoRAs) see "Bigger scope" below, which re-ranks.

Goal: draw greyscale pencil-sketch storyboard panels (16:9 and 9:16, 80 to 600 frames a film, many
iterations) locally on an Apple M5 with 16 GB unified memory and about 18 GiB free disk (`df`). Current
model: Z-Image Turbo (8-bit, mflux), about 1 minute a frame, sometimes adds or keeps a person the
prompt says is absent.

Read-only research. Nothing was installed or downloaded. Installed: mflux 0.22.0. Latest on PyPI:
0.23.0 (2026-10-16). Newer models (MOSS-Image, Iris-3B) are on mflux git `main` only.

Legend: (V) = read in a primary source (model card, license text, mflux README, file listing).
(U) = unverified or estimated. Every Mac timing below was measured on a bigger Mac than a 16 GB M5
unless it says otherwise, and every 1024x576 time is scaled from a 1024x1024 figure by pixel
count (about 0.56x), not measured.

## Short answer

1. **FLUX 3 Image Klein** (BFL, Oct 2026) is the one to test first: top of the open-weights board,
   bounding boxes in the prompt for who stands where, up to 10 reference images for the same Mummy
   and Beta in every frame, in mflux 0.23, a ready 5.3 GB 4-bit copy. License allows commercial
   use of the images for creators under US$5M revenue, with an output review duty. Biggest risk:
   nobody has published its peak memory on a 16 GB Mac.
2. **ERNIE-Image Turbo** (Baidu, Apache 2.0) has the best published staging numbers (GenEval
   position and two-object), says "storyboards, comics, multi-panel" on its card, runs in the
   installed mflux 0.22, 8 steps. No reference images.
3. **FLUX.2 klein 4B** (Apache 2.0) is already on disk (q8), 4 steps, multi-reference edit. The
   safe fallback and the speed baseline.

Out for this channel on license alone, whatever their quality: **Qwen-Image 2.1** (base and Turbo,
and every GGUF of it), **Ideogram 4**, **Fibo 2.0**. Out on memory: **Krea 2**, **Ideogram 4**.
**MOSS-Image** is Apache 2.0 and strong on layout, but about 8 minutes a frame in mflux; watch it.

## Bigger scope (added 2026-10-26): one model for boards, final frames and character LoRAs

New brief: the chosen model also makes FINAL video frames (replacing ChatGPT), and we fine-tune
character LoRAs on rented GPUs (Modal or RunPod), then run them locally on the M5 16 GB.

### Push back first: what our own history says

- We have already done this once. Lead LoRA v1 to v3 were Z-Image Turbo LoRAs (Z-Image Turbo plus the
  Ostris training adapter, rank 16, 2500 steps at 512+768 px; trainer script `modal_train.py`, tool not named in the record): v2 and v3 took 37 to 39 min on a
  Modal L40S for about US$1.5 to 2, and load in mflux with `--lora` (V,
  `brand/characters/lead/lora/README.md`). On 2026-10-23 Sourabh judged that local LoRA art is NOT
  production quality ("ChatGPT with reference images draws all lead art ... LoRA v3 still misses the
  mark"). The 2026-10-23 expression test worked because FLUX.2 klein **edit** did the acting and the
  LoRA only gave identity.
- So "replace ChatGPT for finals" is unproven for every model below. No open model has published
  evidence of final-quality Indian 2D cartoon characters with clean hands. The first test must be a
  blind side-by-side against a real ChatGPT final frame from a posted reel, judged by Sourabh, before
  any LoRA money is spent.
- The edit route (reference images in, new pose out) is what already worked for us; plan for LoRA
  plus edit, not LoRA alone.

### Comparison for the bigger scope

Training cost per character LoRA is estimated from our own Z-Image runs (about 40 min on an L40S for
2500 steps) scaled by model size; only the Z-Image row is measured. GPU prices fetched 2026-10-26:
Modal L40S US$1.95/h, A100 80GB US$2.50/h, H100 US$3.95/h ($30 free credit a month); RunPod
community L40S US$0.79/h, A100 80GB US$1.19 to 1.39/h, H100 US$1.99 to 2.69/h.

| Model | (a) LoRA trainers | VRAM to train, time and cost per LoRA | Trained LoRA runs in mflux on the Mac? | (b) 2D cartoon / anime evidence | (c) Reference route | (d) License for outputs and for our fine-tuned LoRA |
|---|---|---|---|---|---|---|
| FLUX 3 Image Klein | ai-toolkit (trains `flux-3-image-klein-base`) (V), SimpleTuner (V, published test LoRAs), diffusers PEFT. Not `mflux-train` (V) | (U) 24 GB class with gradient checkpointing; a 48 GB L40S is comfortable. About 45 to 70 min for 2500 to 3000 steps on L40S: about US$1.5 to 2.5 on Modal, under US$1 on RunPod | **Yes**: mflux 0.23 `--lora` reads ai-toolkit/ComfyUI, PEFT and kohya formats; a Base-trained LoRA loads on the distilled model (V, mflux README; ausboss LoRAs are trained on Base and used on distilled) | Launch gallery includes illustration; community restyle edits to anime noted by ausboss (V). No Indian cartoon or hands evidence found (U) | **Strongest**: up to 10 reference images, edit and multi-reference in the same model (V). Community Consistency LoRA halves frame shift on restyles (V) | Outputs: yes under US$5M (2.a). Derivatives: 2.a lets a Qualifying User "access and use the FLUX Model and Derivatives in a production environment solely for the purpose of generating such Outputs" (V), which covers using a private character LoRA to make our frames. The tension is inside 2.a itself: part (i) grants the right to "create Derivatives" only "for ... Non-Commercial Purposes" (and 2.b repeats "You may only ... create Derivatives ... for Non-Commercial Purposes, except as set forth in Section 2.a"), so making the LoRA for a monetized channel is not clearly granted, while using one in production is. Clearly forbidden (1.c, 4.b): distilling or training another model from FLUX. The BFL card adds that the commercial exception the commercial exception "is not blanket permission for commercial fine-tuning or distribution" (V). **Grey area; keep the LoRA private, never distribute it, and ask BFL (licensing page) in writing before relying on it.** |
| FLUX.2 klein 4B | ai-toolkit (trains `FLUX.2-klein-base-4B`), `mflux-train` on the Mac (V), diffusers | (U) about 12 GB+ per a search summary of BFL's training docs, not read directly. (U) about 30 to 40 min on L40S, about US$1 to 1.5 Modal | **Yes** (`--lora`, LoKr too) (V) | Small text encoder can turn anime prompts photographic (V). Our 2026-10-23 test: good acting edits on our lead (V, memory note) | Multi-reference edit (V); proven in our lab | **Apache 2.0 for model, outputs and LoRA**: no conditions. Cleanest of all. (9B is under a different BFL license: avoid.) |
| Z-Image (Turbo / Base) | ai-toolkit (with training adapter) (V, our runs), `mflux-train` (V) | **Measured by us**: L40S, 2500 steps, 37 to 39 min, about US$1.5 to 2 on Modal | **Yes**, proven (our v1 to v3) | Z-Anime: Apache 2.0 full anime fine-tune of Z-Image Base, 4 and 8-step variants (V, `SeeSee21/Z-Anime`); not tested in mflux (U) | None (no edit model); ControlNet only | Apache 2.0, clean |
| ERNIE-Image (Turbo) | `mflux-train` (V, Base and Turbo configs), ai-toolkit (Base only) (V) | (U) 8B DiT: 48 GB L40S comfortable, about 60 to 80 min, about US$2 to 3 Modal | Yes (mflux has an ERNIE LoRA mapping and trains it) (V) | Card: "comics, storyboards ... stylized aesthetics"; tends to vivid, high contrast (V). No cartoon tests found | img2img only, no reference images | Apache 2.0, clean |
| MOSS-Image | ai-toolkit (V), AI Search tutorial covers LoRA training with ai-toolkit (V) | (U) 5B DiT plus 9B encoder: 48 GB class | **No**: "LoRA flags are not available for this model" in mflux (V). ComfyUI only | Community anime LoRAs exist (`axiomofmind/Moss-image-anime-lora`, `Langzaigg/moss-image-anime-turbo`) (V, not evaluated) | Community edit LoRAs, ComfyUI only | Apache 2.0, clean |
| Krea 2 | ai-toolkit incl. edit training (V), `mflux-train` (V, "Krea 2 Raw and LoRA training") | (U) 12.8B: 48 to 80 GB, A100/H100 | Yes, but the model does not fit 16 GB (27 to 29 GB peak) | Official `Krea-2-LoRA-retroanime`, `kidsdrawing` style LoRAs (V) | Community identity-edit LoRA (`conradlocke/krea2-identity-edit`) | Under US$1M: 2.3 covers "the Krea Model, Derivatives, or Outputs" (V). Clean, but out on memory |
| Qwen-Image 2.1, Ideogram 4, Fibo 2.0 | all in ai-toolkit (V) | n/a | n/a | Qwen has many anime fine-tunes | Qwen and Fibo edit well | **Non-commercial: excluded** |
| Anima (CircleStone, 2B anime) | ai-toolkit (V) | small | Not in mflux | Built for anime (V) | No | `circlestone-labs-non-commercial-license`: **excluded** |

### Re-ranked shortlist for the bigger use

1. **FLUX.2 klein 4B**: the only candidate where model, outputs and our own LoRA are all plain
   Apache 2.0, it trains on the Mac or cheaply on Modal, its LoRA runs in mflux, and its
   multi-reference edit already did our acting. Weakness: lowest quality ceiling of the three; it is
   not on the leaderboard excerpt (its 9B sibling is 929). Use it as the legally safe production
   base unless FLUX 3 clearly beats it in the blind test.
2. **FLUX 3 Image Klein**: best quality on the board (1043), 10 references, bounding boxes, LoRAs
   train in ai-toolkit and SimpleTuner and load in mflux 0.23. Ranked second only because of the
   license grey area on our own fine-tuned LoRA and the unmeasured 16 GB peak. If BFL confirms in
   writing that a private character LoRA used to make our own frames is fine for a Qualifying
   User, it moves to first. Using it **without** a LoRA (references only) is the clear part of the
   license.
3. **Z-Image (Turbo, or the Apache Z-Anime fine-tune)**: proven LoRA path at about US$2 a character,
   but no edit mode, the weakest staging score (GenEval position 0.65), and our own v3 LoRA was
   judged below ChatGPT. Keep as the fallback for boards only.

ERNIE-Image Turbo stays a strong candidate for rough boards only (best staging numbers, Apache,
trainable) but has no reference route, so it cannot carry character consistency in finals.

### Test plan for the bigger use (before buying any training)

1. Same scene, three ways, each at 1024x576 and 576x1024: FLUX 3 edit with Mummy and Beta sheets
   as references; FLUX.2 klein 4B edit with the same sheets; the ChatGPT final of a matching beat.
   Sourabh scores blind: face match, Indian look, expression, hands at full size, background.
2. Only if a local model is within reach of ChatGPT: one character LoRA on the winner on Modal
   (about US$2, inside the free US$30), versioned per `lora-versioning`, then repeat step 1 with the
   LoRA plus references.

## Licenses: which top models allow a monetized channel

| Model | License | Commercial use of images | Key line |
|---|---|---|---|
| FLUX 3 Image Klein | FLUX Kommunity License v1.0 | **Yes, with conditions** (V) | 2.a: "solely if you are a Qualifying User, use Outputs, including Outputs from Derivatives, for commercial purposes". Qualifying User: "gross annualized revenue is less than US$5,000,000". 2.e: you must run content filters or "ensure Output undergoes review for unlawful or infringing content before public ... distribution", and disclose AI use where the law requires. The review duty is already met by Sourabh approving every MP4 before posting. |
| Qwen-Image 2.1 / 2.1 Turbo | Qwen Research License (2026-09-20) | **No** (V) | 2.a: rights granted "FOR NON-COMMERCIAL PURPOSES ONLY"; 1.i: "Non-Commercial shall mean for research or evaluation purposes only". The GGUFs (unsloth, leejet, Abiray) and the mflux `--small-text-encoder` adapter inherit it. |
| Fibo 2.0 (dev, edit-turbo) | CC BY-NC 4.0 | **No** (V) | Comfy-Org mirror: "You may use them for non-commercial purposes only. Commercial use requires a separate agreement with BRIA AI". FIBO 1.x in mflux is also CC BY-NC. |
| Ideogram 4 | Ideogram Non-Commercial Model Agreement | **No** (V) | 1.(d): not non-commercial is any use "that involves generating Output to include in, or to advertise or promote, revenue-generating products or services". |
| Krea 2 (Turbo, Raw) | Krea Community License | **Yes under US$1M** (V) | 2.3: "Commercial Use ... of the Krea Model, Derivatives, or Outputs is permitted only if you ... have total company-wide annual revenue of less than one million United States dollars". 5.3: "You own all Outputs you generate". |
| MOSS-Image (SFT, Base) | Apache 2.0 | **Yes** (V) | "The model weights and bundled inference code are released under the Apache License, Version 2.0". The SFT repo bundles the Qwen3.5-9B text encoder under the same card (V). |
| ERNIE-Image / Turbo | Apache 2.0 | **Yes** (V) | Model card `license: apache-2.0`. |
| FLUX.2 klein 4B | Apache 2.0 | **Yes** (V) | HF tag `license:apache-2.0`. Note: FLUX.2 klein **9B** is `license: other` and gated (BFL non-commercial terms, not re-read here). |
| Z-Image Turbo | Apache 2.0 | **Yes** (V) | HF tag. |
| Iris-3B | Apache 2.0 | **Yes** (V) | Model card and mflux README. |

Edit add-ons: chinoll/Moss-Image-Edit code is GPLv3 (weights license not stated, U);
akhaliq/MOSS-Image-Edit-HQ is Apache 2.0.

## Comparison table

Elo = Artificial Analysis AA-Image-T2I v2.1 open-weights board, fetched 2026-10-26 (supplied by
the coordinator, not re-fetched by me). ERNIE figure from the theopenweights.com mirror. "n/l" =
not in the supplied excerpt (only ranks 1 to 7, 18 and 20 were supplied), so it could sit at 8 to 17.

GenEval columns quoted from the ERNIE-Image model card (Baidu's own benchmark run, so treat as
indicative): two-object / counting / position.

| Model | Released | Params (DiT + text encoder) | Elo | License, commercial | Mac runtime | Download at recommended quant | Est. RAM on 16 GB | Reference / edit | Staging evidence | Sketch fit |
|---|---|---|---|---|---|---|---|---|---|---|
| FLUX 3 Image Klein (distilled, 16 steps) | Oct 2026 | 5.6B + Qwen3-VL-4B | 1043 (1st) | FLUX Kommunity, yes under US$5M | mflux **0.23** (`mflux-generate-flux3`, `-flux3-edit`); stable-diffusion.cpp (leejet GGUF) | 5.3 GB (`mflux-community/flux-3-image-klein-mflux-q4`) | (U) M4 Pro 64 GB: q4 peak 18.5 GB, but that included a 13.8 GB VAE decode that is now 1.6 GB, so the real peak is likely about 7 to 9 GB (anchor: FLUX.2 klein 9B at `-q 4 --low-ram` peaks at 7.1 GB at 1024x1024 with the same strip decode, V); not measured on 16 GB, watch Activity Monitor on run one | Yes: t2i, single edit, up to 10 refs in one model | Bounding boxes `[top,left,bottom,right]` on a 0 to 1000 grid in the prompt (V). Card warns boxes are guides, "small requested elements may not appear" (V). No GenEval found. | No published sketch tests (U) |
| Qwen-Image 2.1 / Turbo (8 steps) | Sep 2026 | 7.1B + Qwen3-VL-8B | 1042 (2nd) | Qwen Research, **no** | mflux 0.22 (Turbo needs 0.23) | Turbo q4 mflux: about 10 GB; GGUF DiT Q3_K_M 3.2 GB + text encoder | mflux q8 512x512: about 13 GB, 8 GB with `--low-ram` (V, M-series, not 16 GB) | Yes: up to 10 refs, identity keeping, circles and masks | Strong (AI Search: "best local editor") but licence rules it out | n/a |
| Fibo 2.0 dev / edit-turbo | Oct 2026 | 8.1B + Qwen3-VL-4B | 1039 (3rd) | CC BY-NC, **no** | Not in mflux (only FIBO 1.x). ComfyUI GGUF only | GGUF Q4_K_M 6.2 GB + 4.9 GB encoder | (U) | Yes: edit, multi-reference, structured JSON prompts | JSON captions (V) | n/a |
| Ideogram 4 | Jun 2026 | 9.3B + Qwen3-VL-8B | 1026 / 1002 | Non-commercial, **no** | mflux 0.22 | q4 save 14 GB | q4 peak 22 GB (V, M5 Pro 64 GB): **does not fit** | No | Best 7Bench layout per its card; bbox JSON | n/a |
| MOSS-Image SFT | Oct 2026 (paper 2026-10-19) | 4.9B + Qwen3.5-9B | not on board | Apache 2.0, yes | mflux **git main only** (`mflux-generate-moss-image`, commit 2026-10-22); stable-diffusion.cpp; ComfyUI native | 7.5 GB (`mflux-community/moss-image-sft-mflux-q4`); q3 smaller | q4 1024x1024: about 10.5 GB MLX memory (V, 36 GB Mac) | Not in mflux. Community edit LoRAs (up to 4 refs) in ComfyUI only | JSON layout prompts with boxes; RealLayoutArena backbone ranked 1st among generators with shared prompts (V, own paper) | (U) |
| ERNIE-Image Turbo (8 steps) | Apr 2026 | 8B (+ text encoder, size not read) | about 914 | Apache 2.0, yes | mflux **0.22** installed | 6.6 GB (`mflux-community/ernie-image-turbo-mflux-q4`) | (U) likely 8 to 10 GB at q4 | img2img only, no reference images | GenEval Turbo w/o PE: 0.96 / 0.79 / 0.80. Card: "posters, comics, storyboards, and multi-panel compositions" (V) | Card claims stylized range (U) |
| FLUX.2 klein 4B (4 steps) | Jan 2026 | 3.9B + Qwen3-4B | n/l (9B is 929) | Apache 2.0, yes | mflux 0.22 | already on disk (q8); q4 about 4.3 GB loaded | q4 at 512x512 peak 4.3 GB; with `--small-text-encoder` 3.7 GB (V, M4 Pro) | Yes: multi-reference edit | GenEval for 9B: 0.96 / 0.83 / 0.72 (4B not published) | Small encoder can turn anime prompts photographic (V) |
| Z-Image Turbo (current) | Nov 2025 | 6.2B + text encoder (U) | 936 (18th) | Apache 2.0, yes | mflux 0.22, on disk (8-bit) | on disk | known: works today | No (ControlNet union only) | GenEval Turbo: 0.95 / 0.77 / **0.65** (weakest position score here), matches the extra-person problem | Known: fine |
| Iris-3B Turbo (4 steps, pixel space) | Oct 2026 | 3B + Qwen3-VL-4B | n/l | Apache 2.0, yes | mflux **git main only** | no pre-quantized mirror found: 5.6 GB + 8.2 GB download, q4 save 4.7 GB | q4: 5.9 GB peak loading, 4.4 GB generating (V, M4 Pro) | No | None found (U) | Needs about 1 MP; patch artifacts below (V) |
| Krea 2 Turbo | Jun 2026 | 12.8B | n/l | Krea Community, yes under US$1M | mflux 0.22 | about 33 GB first download | q8 peak 27 to 29 GB (V, M5 Max): **does not fit** | Style-reference only via LoRA | (U) | Many style LoRAs |

Speed notes (all (V) on bigger Macs, then (U) scaled to 1024x576):

- FLUX 3 klein: 7.0 s/step at q4, 1024x1024, M4 Pro; 16 steps is about 112 s. At 1024x576, about
  60 to 70 s plus load. On a base M5 GPU (fewer cores than M4 Pro) it may be slower. (U)
- FLUX.2 klein 4B: about 20 to 27 s per 1024x1024 image (4 steps, M4 Pro). About 12 to 15 s at
  1024x576. (U)
- Iris-3B Turbo: 18 s per 1024x1024 image (M4 Pro).
- MOSS-Image: 9.7 s/step at q4, 1024x1024, 36 GB Mac, 50 steps with CFG: about 8 minutes a
  frame. mflux says "LoRA flags are not available for this model", so the 8-step DMD LoRAs
  (lodestones) cannot speed it up in mflux; they work in ComfyUI.
- Qwen-Image 2.1 Turbo q8 (ControlNet run) 45 s on M5 Max; base 78 s at bf16.

## "Qwen-Image 2.1 runs in 3 GB RAM": not supported

Two searches found no source for it. The likely origin is the file size of the denoiser alone:
Qwen-Image-2.1 Q3_K_M GGUF is 3.17 GB (unsloth) or 3.19 GB (Abiray Turbo), and Q2_K is about
2.45 GB. That excludes the Qwen3-VL-8B text encoder (17.5 GB bf16, about 5 GB at Q4) and the
0.7 to 1.4 GB VAE. Community guides put a Q3 run at 6 to 8 GB VRAM with the encoder swapped out
(ComfyUI or stable-diffusion.cpp `--offload-to-cpu`), and Unsloth's guide lists a CPU-only route
at 12 to 16 GB RAM with Q4_K_M. The closest real low-memory path on a Mac is mflux
`--small-text-encoder` (Qwen3.5-0.8B plus a 158M adapter, about 2.1 GB download, English prompts
only, experimental). Moot for us: the license is research-only.

## Ranked shortlist to test

Shared test, so the three results are comparable. Two prompts, each at 1024x576 and 576x1024,
seeds 1 to 4:

- Staging prompt (aims at the extra-person bug): "Rough greyscale pencil storyboard sketch, loose
  graphite lines, light hatching, white paper, no colour. Exactly two people in a small Indian
  kitchen. On the left, near the camera, a middle-aged Indian mother in a saree stands facing
  right, holding a steel ladle, angry frown. On the right, far back by the door, her 19-year-old
  son in a t-shirt faces left, shoulders hunched, guilty look. No other people."
- Absence prompt: "Rough greyscale pencil storyboard sketch ... An empty Indian living room with
  a sofa and a ceiling fan. Nobody is in the room."

Score: correct head count, left/right and near/far correct, facing right, emotion readable,
looks like a pencil board. Then one reference test: two character-sheet images in, "the same
mother, now sitting on the sofa, the son standing behind her".

Disk: `df` shows 18 GiB available, so FLUX 3 q4 (5.3 GB) and ERNIE q4 (6.6 GB) fit together.
The Hugging Face cache holds about 56 GB (Hunyuan3D, indic-parler-tts and others) if more room is needed.

### 1. FLUX 3 Image Klein, 4-bit (needs mflux 0.23)

```sh
uv tool upgrade mflux        # 0.22.0 -> 0.23.0
mflux-generate-flux3 \
  --model mflux-community/flux-3-image-klein-mflux-q4 --base-model flux3-image-klein \
  --width 1024 --height 576 --steps 16 --seed 1 --low-ram \
  --prompt "<staging prompt>"
# with boxes: append a JSON list to the prompt, e.g. tag "mother <m1>" and "son <s1>" and add
#   [{"id":"m1","bbox":[150,40,1000,420],"desc":"..."},{"id":"s1","bbox":[250,650,900,860],"desc":"..."}]
mflux-generate-flux3-edit \
  --model mflux-community/flux-3-image-klein-mflux-q4 --base-model flux3-image-klein \
  --image-paths mummy_sheet.png beta_sheet.png --width 1024 --height 576 --low-ram \
  --prompt "<full scene caption with the edit folded in>"
```

HF ids: `mflux-community/flux-3-image-klein-mflux-q4` (5.3 GB, ungated mirror; the BFL license
still binds, accept it at `black-forest-labs/flux-3-image-klein`). Also `OsaurusAI/FLUX-3-Image-Klein-mflux-4bit`.
Watch the first run's peak memory in Activity Monitor; that is the open question. The card says
short prompts give generic output; write full scene captions.

### 2. ERNIE-Image Turbo, 4-bit (runs in installed 0.22)

```sh
mflux-generate-ernie-image-turbo \
  --model mflux-community/ernie-image-turbo-mflux-q4 --base-model ernie-image-turbo \
  --width 1024 --height 576 --steps 8 --seed 1 --low-ram \
  --prompt "<staging prompt>"
```

HF id: `mflux-community/ernie-image-turbo-mflux-q4` (6.6 GB; q3 is 5.2 GB). Consistency would
have to come from img2img (`--image-path`, `--image-strength`) or a second pass in FLUX 3 or
FLUX.2 edit.

### 3. FLUX.2 klein 4B, 8-bit (on disk now)

```sh
mflux-generate-flux2 \
  --model mflux-community/flux2-klein-4b-mflux-q8 --base-model flux2-klein-4b \
  --width 1024 --height 576 --steps 4 --seed 1 \
  --prompt "<staging prompt>"
mflux-generate-flux2-edit \
  --model mflux-community/flux2-klein-4b-mflux-q8 --base-model flux2-klein-4b \
  --image-paths mummy_sheet.png beta_sheet.png --steps 4 --width 1024 --height 576 \
  --prompt "<edit caption>"
```

Fastest of the three and Apache 2.0. If it stages as well as FLUX 3, keep it for speed.

### Watch list

- **MOSS-Image**: Apache 2.0, JSON layout with boxes, highest download momentum on HF this week
  (MOSS-Image-SFT is the top trending text-to-image repo). Too slow in mflux today (50 steps,
  about 8 minutes a frame). Revisit when mflux takes the 8-step DMD LoRA or an edit mode.
  `mflux-community/moss-image-sft-mflux-q4` (7.5 GB), needs mflux from git main.
- **Iris-3B Turbo**: Apache 2.0, small and fast, but text-to-image only and no staging evidence.

## Sources

- Artificial Analysis open-weights board (coordinator-supplied, 2026-10-26): https://artificialanalysis.ai/image/leaderboard/text-to-image/open-weights
- FLUX 3 Klein card and license (via unsloth mirror, the BFL repo is gated): https://huggingface.co/unsloth/flux-3-image-klein-GGUF , https://huggingface.co/unsloth/flux-3-image-klein-GGUF/blob/main/LICENSE.md , https://huggingface.co/black-forest-labs/flux-3-image-klein
- FLUX 3 mflux copies: https://huggingface.co/mflux-community/flux-3-image-klein-mflux-q4 , https://huggingface.co/OsaurusAI/FLUX-3-Image-Klein-mflux-4bit
- mflux README, model READMEs and release notes: https://github.com/filipstrand/mflux , https://github.com/filipstrand/mflux/tree/main/src/mflux/models (flux3, qwen21, moss_image, flux2, z_image, iris, ernie_image, krea2, ideogram4), https://github.com/filipstrand/mflux/releases , https://pypi.org/project/mflux/
- Qwen-Image 2.1 card and license: https://huggingface.co/Qwen/Qwen-Image-2.1 , https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE , https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Qwen-Image 2.1 GGUFs: https://huggingface.co/unsloth/Qwen-Image-2.1-GGUF , https://huggingface.co/Abiray/Qwen-Image-2.1-Turbo-GGUF , https://huggingface.co/leejet/Qwen-Image-2.1-GGUF , https://huggingface.co/mflux-community/qwen-image-2-1-turbo-mflux-q4
- Qwen 3 GB claim searches: https://unsloth.ai/docs/models/qwen-image-2.1 , https://codersera.com/blog/how-to-run-qwen-image-2-1-locally-2026/ , https://www.spheron.network/tools/gpu-recommender/unsloth/Qwen-Image-2.1-GGUF/ , https://www.mindstudio.ai/blog/qwen-image-2-1-local-install/
- MOSS-Image: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT , https://arxiv.org/abs/2610.23374 , https://huggingface.co/Comfy-Org/MOSS-Image , https://huggingface.co/mflux-community/moss-image-sft-mflux-q4 , https://huggingface.co/realrebelai/MOSS-Image_GGUFs , https://huggingface.co/leejet/MOSS-Image-SFT-GGUF , https://huggingface.co/lodestones/Kromoss , https://huggingface.co/chinoll/Moss-Image-Edit , https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ
- AI Search videos: https://www.youtube.com/watch?v=cUeZMUGCxrw (MOSS, 2026-10-20), https://www.youtube.com/watch?v=BaE6UBfNdQk (Qwen-Image 2.1, 2026-09-22)
- ERNIE-Image: https://huggingface.co/baidu/ERNIE-Image (GenEval, OneIG tables), https://huggingface.co/baidu/ERNIE-Image-Turbo , https://huggingface.co/mflux-community/ernie-image-turbo-mflux-q4
- Ideogram 4: https://huggingface.co/unsloth/ideogram-4-fp8 , https://huggingface.co/ideogram-ai/ideogram-4-fp8/blob/main/LICENSE.md
- Fibo 2.0: https://huggingface.co/Comfy-Org/Fibo-2.0 , https://huggingface.co/briaai/Fibo-2.0-dev , https://huggingface.co/vantagewithai/Fibo-2.0-Dev-and-Edit-Turbo-ComfyUI-GGUF
- Krea 2: https://huggingface.co/krea/Krea-2-Turbo , license PDF https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- FLUX.2 klein: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B , https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Z-Image Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Iris-3B: https://huggingface.co/speridlabs/iris-3b
- stable-diffusion.cpp docs: https://github.com/leejet/stable-diffusion.cpp/blob/master/docs/flux3.md , .../docs/moss_image.md , .../docs/qwen_image.md
- Bigger-scope sources: ai-toolkit supported models https://github.com/ostris/ai-toolkit ; SimpleTuner FLUX 3 LoRA https://huggingface.co/SimpleTuner/flux-3-klein-image-domokun-1024 ; FLUX 3 Consistency LoRA https://huggingface.co/ausboss/FLUX-3-Image-Klein-Consistency-LoRA ; BFL klein training docs https://docs.bfl.ai/flux_2/flux2_klein_training ; Z-Anime https://huggingface.co/SeeSee21/Z-Anime ; Anima https://huggingface.co/circlestone-labs/Anima ; MOSS anime LoRAs https://huggingface.co/axiomofmind/Moss-image-anime-lora , https://huggingface.co/Langzaigg/moss-image-anime-turbo ; Krea identity edit https://huggingface.co/conradlocke/krea2-identity-edit ; GPU prices https://modal.com/pricing , https://www.runpod.io/pricing ; our own LoRA record `brand/characters/lead/lora/README.md`
