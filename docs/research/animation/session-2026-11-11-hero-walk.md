# Session 2026-11-10/11: anime walk test and the film method decision

Branch `lab/hero-anime-walk` (worktree ~/Desktop/sourabh-anime-code-anim). Shot work and every job result:
`lab/code-animation/hero3d/shots/anime-walk/NOTES.md`. Research that started it: `fable-anime-approaches-2026-11.md` (this folder).

## Result
- Final: `hero3d/shots/animewalk-final.mp4` (1920x1080, 24 fps, 3 s; copy at main repo `lab/hero-anime-walk-final.mp4`, untracked).
- Sourabh: walk 8.5/10. Character look (clothes, hair) still needs work.
- Walk = CMU 35_02 cleaned (`tools/mocap/walk-bake-clean.mjs`), drawings on twos, camera on the drawings.
- Look = target 07 "coloured lines, tinted shadows" (`hero3d/public/looks/`), plate = fantasy village (`public/shot/plate-fantasy.jpg`).

## What worked
- Orchestration: one Fable 5.2 agent per small job, main checks each result and reports; two at once only on separate files.
- A live page (`?shot=anime-walk`, `compare.html`, `looks.html`) so he watches work land.
- A reference benchmark side by side (Unity-chan, study only) and a TV-anime clip for timing.
- Walk physics rulebook + measuring script (`shots/anime-walk/physics/RULEBOOK.md`, `measure.mjs`): every walk passes 59 rules.
- Permanent arm check `node tools/walk-phase.mjs`.

## What we learned
- "Vibration" was the held figure sliding ~8 px per frame while its drawing is held. Hold the drawing against the ground.
- 100STYLE Proud had same-side arms in the capture itself; never trust a source, measure arm-vs-leg phase on every step.
- Job 3 missed it because arms were judged by eye. Measure, do not eyeball.
- Character and background must match in detail level, lines and colour: simplify the character toward the plate.
- Codex makes style and outfit targets fast in parallel; it loses the heterochromia, so check eyes on every image.
- He prefers motion that already exists (old CMU walk) over a "better on paper" style.

## Decision
- 3D hero route is too slow for endless one-off actions (each interaction needs motion data, IK contact, transitions).
- Film default = Cloud River mix (`~/Documents/ChatGPT/sourabh-anime-codex/lab/cloud-river-cinematic-demo`): ChatGPT
  keyframes + in-betweens for faces and small actions, AniSora (Wan2.2 I2V) on Modal for big body actions, HyperFrames for
  environment and camera. Guard identity: every clip from an approved keyframe, 2 to 4 s, cut away before drift.
- 3D hero kept as a helper: walk cycles and moods (swap motion or dial posture), pose and angle guides, reference sheets;
  possibly a game character later.
- Cost: AniSora clip ~5 min H100 on Modal ~$0.34; load once per batch ~$0.22. Stay on Modal ($30/month free); test A100-80GB.

## Parked, for later
- Outfit B (isekai mix: tee + travel cloak, trousers, boots) and better hair, before any method.
- Walk library page (20 to 40 free walk styles, select buttons).
- NVIDIA MotionBricks (Apache 2.0 code, NVIDIA open model licence, needs NVIDIA GPU) for interactions like a vault.
- Modal cost work: batching, A100 test.
- A game with the lead.
