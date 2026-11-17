# Brief: S7 kitchen action, video model ONE MORE WAY: full frame, raw (worker "kvid3", Opus). Never call the advisor. Do not commit.
Sourabh (21:5x): try the video model once more, differently. What worked: the S6-01 walk = video model RAW, full shot,
unmasked (`anim/S6-S7/moves/walk/`, approved). What failed in the kitchen: crops + face pastes + room swaps + plate
masks ("misaligned", "lip sync off", "vibrating"): `anim/S6-S7/moves/kitchen/REPORT.md`, NOTES-SOURABH-v2.md 14-18.
Do it like the walk:
1. AniSora V3.2 on **H100 only** (`anim/S6-S7/moves/moves_i2v.py`, Modal), FULL FRAME (no crop), the model's best
   portrait size (e.g. 720x1280 or larger if supported), 41+ frames.
2. Two variants, 3 seeds each, all clips in parallel containers, saved as they finish:
   V-a: FIRST frame P1 only (`anim/S6-S7/kitchen/frames/P1.png`), no last frame; prompt the whole action (his right hand
   reaches into the kadhai, pinches a potato, her ladle taps his wrist, he lifts the potato to his mouth and bites; she
   smiles; camera locked; nothing else moves; the set physics from `kitchen/PHYSICS-BLOCK.md`; low motion elsewhere).
   V-b: first P1, last P3 (`P3.png`), same prompt.
3. Output RAW: upscale to 1080x1920 with no compositing at all (no face paste, no mask, no room swap). Retime to the
   sounds by picking frames (reach 10.4, tap ~10.9, bite 11.7) on twos.
4. Pick the best seed per variant by eye frame by frame (hands, ladle, faces, no wobble of the room). Preview
   `anim/S6-S7/kitchen/kitchen-video3-preview.mp4`: left V-a best, right V-b best, with `audio/S6-S7/S6S7-v4-short.wav`
   9.0-12.6, + a 12 fps sheet. Note honestly: the mouths will be the model's (no lip-sync paste).
Budget $4 Modal. Time box 25 min. Report in 2 lines. Other workers run in parallel (kgif, fable7): do not touch their folders.
