# Brief: Scene 7 kitchen MOTION P1 > P2 > P3 with the video model on H100 (worker "kvid", Opus). Never call the advisor. Do not commit.

Sourabh (20:20): P1, P2, P3 are FINAL (`anim/S6-S7/kitchen/frames/P1.png`, `P2.png`, `P3.png`, 1080x1920). Generate the
motion NOW, in parallel with the art agent kart2 (it draws P4-P6; do not touch those).

Read: `anim/S6-S7/moves/` (prep.py `reach` entry, moves_i2v.py with `parallel`, composite.py, faces.py, hook.py: the
tested path, it worked today for the walk: `moves/walk/REPORT.md`), `anim/S6-S7/NOTES-SOURABH-v2.md` (his notes),
`anim/S6-S7/kitchen/PHYSICS-BLOCK.md`, `audio/S6-S7/timing.json`, `anim/S6-S7/REPORT-v2.md` (mouth charts),
memories no-video-models, head-locked-features-only, mouths-frame-by-frame.

## Clips (AniSora V3.2 on **H100 only**, never A100 or slower; all clips in parallel containers, 2 seeds each, each
## clip saved as it finishes)
1. **P1 > P2 (reach + tap)**: first frame P1, last frame P2. His RIGHT hand comes down from the palms-up pose and
   reaches into the kadhai, pinches a potato; her ladle lifts from the kadhai and taps his right wrist. Lands on the
   reach sound 10.4 and the tap on its sound; P1 holds through "Dho liye!" (9.4-10.37) first.
2. **P2 > P3 (to the mouth)**: first frame P2, last frame P3. The SAME right hand lifts the potato to his mouth (bite
   11.7); her ladle goes back into the kadhai, her right hand stays on it.
Crop around the moving arms/hands/ladle (as the `reach` entry), never the whole frame; prompt spells the physics
(hands on surfaces, one kadhai, her hand always on the ladle, nothing passes through anything).

## Faces and locks
- Faces NEVER from the model: both faces, heads and hair come from P1/P2/P3 (the crop must keep faces outside the
  model region or paste them back with `faces.py`). Mouths: "Dho liye!" on him (9.4-10.37) and "Chal hat!" on her
  (11.0-11.99, sarcastic-fond, smiling) as lip charts like v2 (REPORT-v2.md), his laugh from 12.3.
- Her head stays upright, her left hand flat on the counter top the whole time; his left hand on the counter top.
- Check frame by frame (contact sheet 9.2-12.6 s at 12 fps, zoom the hands): one right hand reach to bite, no morph,
  no extra fingers, no hand into the counter/cabinet, ladle always in her hand.
## Deliver
`anim/S6-S7/moves/kitchen/` frames + chart + hook (`hook.install(B, only=["kitchen"])` style), `compare-kitchen.mp4`
(v2 vs new, with sound, + phone), `REPORT.md` (GPU, seeds, cost, verdict). Do NOT render the full scene or film.
Budget $6 Modal; time box 25 min. Report in 3 lines.
