# Anime film pipeline (plan, 2026-10-16)

Goal (Sourabh): one day make an animated anime film with an Indian world. This is how the pieces fit.

## What gets trained

- One **base model** for everything: Z-Image-Turbo (Apache 2.0, runs on the Mac). Never retrained.
- Small **LoRA add-ons** (~80 MB each) teach it one specific thing; load the ones a scene needs, each with
  its own trigger word.

| Thing | LoRA? | Why |
|---|---|---|
| Each main character (lead, Mummy, Papa, Neha) | Yes, one each | Faces must never drift |
| The show's art style | Yes, one, later | Every frame looks like the same anime |
| Recurring home rooms | Maybe, later | Only if prompts + references drift |
| One-off places, props, extras | No | Prompt only |

Versions: `brand/characters/<char>/lora/vN/` (recipe in git) + private Hugging Face model repo (weights).
Cost per LoRA: free overnight on Kaggle (T4, 512px, ~11 h) or ~$0.50 on RunPod 24 GB (~1 h, 768px).

Known hard part: two trained characters in one image can blend. Fixes: draw each separately and combine
with the edit model (FLUX.2-klein), or inpaint each character into its own region. Test once Mummy has a LoRA.

## Film pipeline

1. Script. 2. Storyboard (shot list). 3. Keyframes: base + LoRAs per shot. 4. Motion. 5. Voices, music, sound.

## Motion (step 4): how the lead can walk, jump on the sofa, put a hand on a wall, fall

- **Pose control (now, on the Mac):** draw a stick-figure pose (or take it from a photo/video of Sourabh acting
  it) and use Z-Image's ControlNet (`alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1`, Apache 2.0, in mflux
  as `mflux-generate-z-image-controlnet`) + his LoRA: the exact pose, his face. Gives keyframes for any action.
- **Keyframe animation (now):** a few poses per action (crouch, jump, land) cut together with camera moves,
  smears and lip flap. Classic limited anime; cheap and fully controllable.
- **Image-to-video (later, RunPod):** give a keyframe (and optionally a reference video of Sourabh doing the
  move) to an open video model: Wan 2.2 Animate (Apache 2.0, drives a character from a performance video),
  LTX-2.3, Minimax H3. Needs a 24 GB+ NVIDIA GPU. A character LoRA trained for the video model keeps the face.
- **Blender (explored earlier, `lab/blender-anime`):** 3D blocking for complex moves, rendered in anime style.

## Order

1. Lead: decide outfit, then v2 LoRA with waist-up/full-body images and clear hands.
2. Mummy in the new style + her LoRA; test lead + Mummy in one scene.
3. Papa, Neha. 4. Style LoRA. 5. Pose-controlled keyframes, then short motion tests (keyframes, then image-to-video).
