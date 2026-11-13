# Brief: VIDEO-MODEL ARM for S1-34 (AniSora on Modal), an A/B test against the drawn walk

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Do not commit, no advisor, no
other agents, no em-dashes. Never `rm` a variable, relative or glob path. Sourabh asked for this route (2026-11-13)
and approved spending Modal credit on it: hard cap $3 for this test; stop and report before going past it.

## Why
Hours, tokens and images have gone into drawn walks that vibrate. Sourabh wants to know if the video-model route
(the "Cloud River" mix he used before) is cheaper and faster for body actions. Another session is rebuilding S1-34 as a
drawn camera-follow walk (`director/wave2/WALK-RESEARCH.md` option A); you build the SAME shot with AniSora so we can
compare cost, time and quality.

## Read first
- `/Users/sourabh/Documents/ChatGPT/sourabh-anime-codex/lab/cloud-river-cinematic-demo/` (SPEC.md, REVIEW.md,
  scripts/, how AniSora (Wan2.2 I2V) was run on Modal, its prompts, resolution, frames, cost and the identity guards:
  every clip starts from an approved keyframe, 2 to 4 s clips, cut away before drift).
- Memory: `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/no-video-models.md` (the 2026-11-11 update and
  measured cost: about $0.34 per 832x480 129-frame clip, about $0.22 batched).
- S1-34 card `prod/cards/S1-34.md`, the research option A staging, the approved milkman sheet
  `prod/look/MILKMAN-colour-sheet.png`, and the start keyframe material in `prod/cuts/S1-34/` (his base drawing on the
  ARRIVE plate).

## Do
1. Check Modal works headless (`modal` CLI token). If it needs a login, STOP and say so (Sourabh logs in himself).
2. Make one approved-quality start keyframe for the shot (side-on, camera follows him, feet to the ankle behind the
   verge, as option A) from existing drawings, no new Codex image unless needed (max 1).
3. Run AniSora image-to-video: 2 to 3 clips (prompt variants: unhurried tired walk pushing a bicycle, camera tracking
   alongside, flat TV anime cel style, no face change). Measure GPU seconds and dollars per clip from Modal.
4. Upscale the best clip to 1920x1080 (Real-ESRGAN as used before), cut to 72 frames, `render/cuts/S1-34-modal.mp4`.
5. Your own viewer check: smooth? same man as the sheet (face, gamchha LEFT shoulder, cans, bicycle)? style drift
   (does it still look like flat cel on a painted background)? background stability?
6. Write `prod/cuts/S1-34-modal/NOTES.md`: minutes, Modal dollars, GPU time, images, what worked, what drifted, and
   whether this route would be cheaper than drawn frames for S1-35 and S1-39. Print MODAL DONE.
