# Expression test "Ten minute" (2026-10-23)

Can the local model make the lead act and talk? 32 s phone call, six emotions, script in `SCRIPT.md`. Voice
ElevenLabs (Chinku as stand-in); every image local on the Mac. Every try is on the lab page, Step 10
(https://claude.ai/artifact/TfZRiZAPWDyxstdYKyDq5S), via `live.py`.

## Pipeline (repo root)
1. `make_base.py`: 4 base frames, LoRA v2 step 2500 (Z-Image-Turbo). Picked seed 202.
2. `face_edit.py crop`, then `face_edit.py <src> <out> <seed> "<change>"`: FLUX.2-klein edits of the 512 head box
   (upscaled to 1024). Keys: `make_keys.sh`, `make_keys2.sh`; mouths m0-m3 + blinks e1/e2 per key: `make_vars3.sh`.
3. `compose.py plan-full.json out.mp4` (run with `.venv-parler/bin/python`): pastes the key face into the base
   (feathered square), mouth and eye patches only where they differ from the key (shift-aligned, soft ellipse),
   mouth state per frame from `scripts/lipflap.py`, blinks, slow push-in, voice muxed.

## What we learned
- klein ACTS well (anger, confusion, hurt, brave smile); the LoRA img2img cannot (pulls back to a grin).
- Eye colours drift in klein: 3 of 12 right with the eye line at the end of the prompt; 11 of 12 right with
  "His two eyes are DIFFERENT colours: picture-left GOLD, picture-right BROWN" put FIRST.
- klein drew tears and a sweat drop unless the prompt says "eyes completely dry, no tears".
- "Half blink" edits come out as winks: blink with the closed frame only (4 frames).
- Dissolving between two key faces ghosts (double eyes). Cut faces behind a blink instead (fade 0).
- A grin key with pasted closed mouths leaves grin lines around the mouth: use the key's closed-mouth frame as
  the key.
- mflux never overwrites: if the output name equals an input it writes `name_1.png`. Input and output names differ.
- Kept seated all through (script had him half-stand on line 4 and stand on line 7): poses not tested yet.
