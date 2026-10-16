# Lead character LoRA versions

One folder per version. Weights (`*.safetensors`) stay local and are backed up off-machine (see "Backup");
everything else (config, script, captions, checksums) is in git, so any version can be retrained exactly.

| Version | Date | Base model | Data | Steps / res | Use | Status |
|---|---|---|---|---|---|---|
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

## Rules
- Never overwrite a version folder. A new training = new folder (v2, v3) + a new row above.
- Record the parent: v2 starts from the v1 dataset plus what was added, so v1 can always be rebuilt.
- Backup: private Hugging Face model repo `sourabhbgp1994/leadboy-lora`, one tag per version (v1 upload pending a write token).
