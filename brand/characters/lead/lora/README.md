# Lead character LoRA versions

One folder per version. Weights (`*.safetensors`) stay local and are backed up off-machine (see "Backup");
everything else (config, script, captions, checksums) is in git, so any version can be retrained exactly.

| Version | Date | Base model | Data | Steps / res | Use | Status |
|---|---|---|---|---|---|---|
| klein-v3 | 2026-10-27 | FLUX.2 klein base 4B, Modal L40S (`klein-v3/modal_train.py`), FROM SCRATCH | FACE ONLY: 39 head-and-shoulders drawn by ChatGPT from `../master-face-phase2.png` unchanged (v1's 36 slots + talking front, talking three-quarter, determined), ringer tee, beige bg; upscaled 4x to 1024 (`lab/lead-phase2/dataset/`, captions + hashes in `klein-v3/dataset/`) | klein-v2 settings: 2500 @ 512+768px, rank 16, lr 1e-4, 30 min, under $1 | face LoRA; outfit and body from prompt or reference images | **CURRENT lead LoRA, step 2500** (Sourabh approved 2026-10-27): closest to the master, reads 19-20, only step that keeps the gold eye at full-body size. Test `lab/lead-phase2/klein-v3-test/`, page https://claude.ai/artifact/VADiCDKgrR8s6dQRhD7WdX |
| klein-v2 | 2026-10-26 | FLUX.2 klein base 4B, Modal L40S (`klein-v2/modal_train.py`) | FACE ONLY: v1's 36 head-and-shoulders (`lab/open-image/train/lead/data/`, hashes = `v1/dataset/images.sha256`) | klein-v1 settings: 2500 @ 512+768px, rank 16, lr 1e-4 | face LoRA; outfit and body from prompt or reference images | PARKED (Sourabh 2026-10-26: looks 15-16; the master face itself reads young). Trained 30 min, ~$1; best step 2500; test `lab/open-image/train/lead/klein-v2-test/`, page https://claude.ai/artifact/SVDRkWzfzUYB1suFye7V9Q |
| klein-v1 | 2026-10-26 | FLUX.2 klein base 4B, Modal L40S (`klein-v1/modal_train.py`) | v3's 63 (`data-v3`) | 2500 @ 512+768px, rank 16, lr 1e-4, 29 min, ~$0.94 | Ten minute v4 keys | replaced by klein-v3 on 2026-10-27 (was the lead LoRA: reads 19, acts best, but drifted from the master); on HF `lead/klein-v1/` (weights, configs, script, 63 images + captions; all 133 files hash-checked 2026-10-26) |
| v3 | 2026-10-23 | same as v2, Modal L40S | v2's 52 + 11 right-hand close-ups with the keyhole large (60-72, marks softened; `lab/open-image/train/lead/v3-shots.md`) = 63 | 2500 @ 512+768px, rank 16, lr 1e-4 (v2 settings), 37 min, ~$2 | to pick after the test | trained, testing paused |
| v2 | 2026-10-19 | same + adapter v2, Modal L40S | v1's 36 faces + 16 new (outfit, chappal, keyhole mark, full body, hands) = 52 | 2500 @ 512+768px, rank 16, lr 1e-4, 39 min, ~$1.5-2 | **final (step 2500)** | full body, outfit, chappal, hands OK; keyhole mark NOT learned (squiggle/wrist) -> v3 |
| v1 | 2026-10-16 | Z-Image-Turbo + Ostris training adapter v2 | 36 head-and-shoulders (11 angles, 24 expressions, master), navy shirt, beige bg | 1500 @ 512px, rank 16, lr 1e-4, Kaggle T4 (~11.5 h) | **step1000** (default), step1250 (alt) | CURRENT |

## v1
- Files: `v1/leadboy_v1_step1000.safetensors`, `v1/leadboy_v1_step1250.safetensors`, `training-config.yaml`,
  `train.py` (Kaggle script), `dataset/*.txt` (captions) + `dataset/images.sha256` (which images),
  `weights.sha256`. Source images: `brand/characters/lead/full/` (local); also Kaggle dataset
  `sourabhbgp/leadboy-face-lora` (version 1). Full run output incl. steps 250 to 1500: `lab/open-image/train/lead/v1-out/`.
- Use on the Mac: `mflux-generate-z-image-turbo -m OsaurusAI/Z-Image-Turbo-mflux-8bit --base-model z-image-turbo
  --lora brand/characters/lead/lora/v1/leadboy_v1_step1000.safetensors 1.0 --prompt "<standard prompt>"`
- Standard prompt: see `../README.md` (trigger `leadboy`, age line, eye line, no stickers).
- Known limits: hands in two-hand poses, full body (no such training images); daylight at step 1500 turns
  the brown eye amber.

## Learnings, klein-v3 (2026-10-27)
- The face set copies the master: draw every image from the confirmed master unchanged (one upload, expressions in words).
  A "cleaned-up" master (older jaw, fringe moved) shrank the eyes and lost the strand: rejected by Sourabh.
- ChatGPT 2x2 grids give ~615 px panels; Real-ESRGAN anime 4x then down to 1024 keeps them crisp for training.
- Laugh prompts: write "both eyes open with visible irises" (or "closed in happy arcs"); "eyes squeezed" draws the
  brown eye as a white eye with no iris at every step. LoRA weight 0.8 turns it into a clean wink.
- The fringe strand sits near the gold eye because the master has it; when a shot needs the gold eye fully clear, say so.
- Steps 1500 and 2000 lost the gold eye at full-body size (both eyes amber); 2500 kept it.
- Use in a film frame (klein edit): add `--lora-paths klein-v3/leadboy_klein-v3.safetensors --lora-scales 1.0`, put
  `leadboy.` at the start of the prompt and use `master-face-phase2.png` as the face reference
  (`lab/lead-phase2/klein-v3-test/s102h_v3.py` is the worked example).

## Learnings, klein-v2 (2026-10-26)
- A face-only LoRA copies the master's AGE faithfully: v2 looked 15-16 because `master-face.png` itself reads young.
  klein-v1 looked 19 only because its full-body data pulled it away from the master.
- Prompt wording, LoRA strength 0.8, or mixing in klein-v1 (0.7 + 0.4) did NOT age v2: blush and soft cheeks stayed.
  Age has to be fixed in the training images (phase 2: `../master-face-phase2.png`).
- What v2 did well: no navy-shirt leak although all 36 images wear it (captions named it), eyes right 5/5 at step 2500,
  full body held with a fit reference. With 36 images, step 1500 lost the gold eye in the full-body shot.
- One image cannot train a LoRA (it learns that one pose and smile); ~36 across angles and expressions is the working set.
- mflux, two LoRAs at once: `--lora-paths A B --lora-scales 0.7 0.4`.

## Rules
- Never overwrite a version folder. A new training = new folder (v2, v3) + a new row above.
- Record the parent: v2 starts from the v1 dataset plus what was added, so v1 can always be rebuilt.
- Backup: private Hugging Face model repo `sourabhbgp1994/sourabh-anime-characters` (created 2026-10-18), one folder
  per character and version (`lead/v1/`, later `mummy/v1/` ...). v1 uploaded 2026-10-18: both weights, config,
  script, captions and the 36 training PNGs (`lead/v1/dataset/`), all checksums verified. klein-v1 uploaded 2026-10-26 (`lead/klein-v1/`: final weights, config-used, stats, modal_train.py, training-config, captions and the 63 data-v3 PNGs in `lead/klein-v1/dataset/`; local copies of the text files in `klein-v1/`). klein-v3 uploaded 2026-10-27 (`lead/klein-v3/`: final weights, config-used, stats, modal_train.py, training-config, weights.sha256, master-face-phase2.png, and the 39 PNGs + captions + images.sha256 in `lead/klein-v3/dataset/`; 86 files hash-checked). v2 uploaded 2026-10-20 (`lead/v2/`: both weights, configs, `modal_train.py`, captions and the 52
  training PNGs in `lead/v2/dataset/`), every file hash-checked against local. Upload through the website
  (chrome-devtools `upload_file`, no size limit); the local HF token is read-only, used only to verify.
- Training: Modal (free $30/month, setup in `~/Desktop/personal-brand/experiments/voice-clone/`), not Kaggle (from v2 on).

## v2 (in preparation)
- Parent: the v1 dataset (36 images) plus new outfit and full-body images, about 56 in all, in
  `lab/open-image/train/lead/data-v2/` (png + txt pairs). Captions and `images.sha256` go in `v2/` before the run.
- Files: `v2/modal_train.py` (Modal app `leadboy-lora`), `v2/training-config.yaml`. The image caches ai-toolkit at
  commit `12395a10` (the code v1 trained with), torch 2.11.0 cu128 and the Z-Image-Turbo + adapter v2 weights.
- Run from the repo root:
  `~/Desktop/personal-brand/experiments/voice-clone/.venv/bin/modal run brand/characters/lead/lora/v2/modal_train.py --tag v2`
  (options: `--data <dir>`, `--steps N` for a test). The data is uploaded to Volume `leadboy-lora-out:/_data/<tag>/`,
  checkpoints every 250 steps land in `leadboy-lora-out:/<tag>/` and are downloaded to `lab/open-image/train/lead/v2-out/<tag>/`
  with `stats.json`, `train.log` and the exact `config-used.yaml`.
- GPU: L40S (46 GB usable). Settings: 2500 steps, buckets 512 and 768 (each image at both sizes, so about 22 passes per size),
  rank 16, lr 1e-4, adamw8bit, bf16. Quantization and low_vram are off: a smoke test sample read about 21 GB used of 46 GB
  with the full bf16 model, so the qfloat8 trick v1 needed on a 16 GB T4 is not needed. If Modal ever gives a card
  under 40 GB, the script turns the v1 memory savers back on by itself.
- Smoke test 2026-10-18 (20 steps on the v1 data): pass, 0.77 s per step (mixed 512/768), 2.2 min model load,
  7.8 min wall time including the first image build, Modal cost $0.20.
- Estimate for the real run: 2500 x 0.77 s = 32 min of steps, about 35 to 45 min in all, about $1.5 to $2.
