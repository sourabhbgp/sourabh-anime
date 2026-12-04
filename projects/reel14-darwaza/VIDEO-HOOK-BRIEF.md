# Reel 14 Darwaza: hook video, step 1 (scene 1 only)

Never call the advisor. Approved by Sourabh: the hook board (board/frames/S1-H1..H8 + H4b, H4c, all approved in
Studio), the hook plan (director/PLAN-hook.md), the hook voices (old Mummy = Kahani aged, ringleader = Tinku).
The final hook audio is being written now by another agent: `sound/hook/hook-final.wav` + `hook-final.json` (exact
times of every line and key sound: thud, bell stop). Start building on the plan's timing; when hook-final.json exists,
retime the picture to it (the voiced timing moves cues after H5 by about +1.45 s; read sound/hook/CUES.md).

How we build now: read `projects/reel13-story-copy/LEARNINGS.md` and `HANDOFF.md` (the latest proven build: motion,
moves, joins, render) and the `reel` skill step 8 and 9, plus `docs/PIPELINE.md`. Use the same tools reel 13 used.
Skills to load: `reel`, `cinematic`, `continuity-check`, `reel-expression` (mouths), `reel-qa` (for your own check).

Picture rules (his, mandatory):
- Everything moves: a slow push or pull on every shot (the plan gives each move and speed); no still frame under
  sound. Joins exactly as the plan's Joins section (cuts on action, hard cut on the thud, 6-frame soft cut into H8).
- The fall (H4, H4b, H4c) must read as one fast fall on a phone: whole drawings in sequence (GIF approach), held for
  the right frames; if 3 drawings stutter, say so in your report (do not invent new drawings yet).
- H1: her lips move with "Aa rahi hoon..." (mouth shapes on the locked head, features only; strip-check frame by
  frame). The ringleader in H6 turns his head as he speaks: lip flap only if his mouth is visible.
- H5: hold the contact; no blood, no bump. H7: the bell stops exactly as the finger lifts.
- H8: the pull back from the shut door, the boys running down the lane, then the 1 s dissolve into the SAME porch
  framing years earlier (only needed as the last 1 s: use the porch frame with a bright-afternoon colour grade as a
  placeholder and say so; scene 2's real frame comes later).
- 9:16, 1080x1920, 30 fps. Safe zones per the reel skill. No text, no stickers, no music.
Output: `video/hook/hook-v1.mp4` (with hook-final.wav once it exists; before that, with hook-mix-A.wav and say so).
Then run your own reel-qa pass (black/frozen frames, every cut, sound on picture, mouths, hands) and fix what fails.
Report: the path, the length, what QA found and fixed, and anything you could not solve. Never overwrite a render;
a new name per version.
