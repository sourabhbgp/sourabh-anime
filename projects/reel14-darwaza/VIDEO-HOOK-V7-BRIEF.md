# Reel 14 Darwaza: hook video v7 (scene 1, plan v2)

Never call the advisor. Build hook v7 from `director/PLAN-hook-v2.md` (approved by Sourabh): shots, frame ranges,
moves, joins, and the "Builder and sound notes" section. Extend the existing `video/hook/build.py` (v1 to v6 notes are
in `video/hook/NOTES.md`; read the v6 QA `reviews/qa-hook-v6-independent.md` so none of its fails return).
Skills: `reel`, `cinematic`, `continuity-check`, `reel-expression` (mouths), `reel-qa` (your own check).

Inputs:
- Sound: `sound/hook/hook-v2.wav` and `hook-v2.json` (cue times: the bell stop, thud and so on; the picture follows
  these exactly).
- Frames in `board/frames/` (approved in Studio): S1-H1a, H1b, H1c; S1-H2a + S1-H2 (the phone as a cut-out sliding
  to the seat; the patch is `art/hook-v2/S1-H2-nophone.png`); S1-H3a, b, c; S1-H4F1 to F4 (S1-H4-plate = the
  empty room); S1-H5; S1-H6a, b, c; S1-H8-stride and S1-H8-pass on `video/hook/drawings/H8-clean.png`.
- Still being fixed by another agent (use the current files now and swap in the new versions when they land; the
  file names stay the same): S1-H7-plate, H7a, H7b, H7c (hand fix) and S1-H9-plate, H9a, H9b, H9c (hand fix).
- The scene 2 dissolve: a placeholder, S1-H9-plate graded to bright afternoon, registered exactly (say so).
Mouths: H1c her lip sync on "Aa rahi hoon..." (1.14 to 1.55; mouth-only edits of H1c), the ringer's mouth in H6
(closed grin, half, open laugh) on his line 5.27 to 7.41. Make the mouth pastes with `scripts/codex_image.py`
(at most 3 in flight).
9:16, 1080x1920, 30 fps, no text, no music. Output `video/hook/hook-v7.mp4` (never overwrite a render). Then run your
own reel-qa pass: black or frozen frames, every cut, sound on picture, mouths frame by frame, hands, safe zones. Fix
what fails. Report in plain words: the path, the length, what QA found and fixed, and what you could not solve. Stop.
