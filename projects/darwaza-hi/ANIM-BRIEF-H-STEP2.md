# Brief: the Hook, video step 2 (make it alive)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or approved frames (new drawings go in
`projects/darwaza-hi/anim/H/` subfolders, never in board/frames).

Sourabh approved the Hook step 1 video (`anim/H/H-slideshow-v2.mp4`, its timing `H-TIMING.md`), the board and the
audio (`audio/H/H-mix.wav` v2, `timing.json`). Step 2 = lip sync, in-betweens, alive faces, motion. Keep the cut,
the timing and the audio exactly as approved. Finish the whole Hook, QA it, then report once (his rule: finish the
scene, then show).

## Read first
- Last reel's step 2 briefs and code, the method that worked: `projects/thoda-waqt-hi/ANIM-BRIEF-S1-LIPSYNC.md`,
  `ANIM-BRIEF-S1-MOTION.md`, `projects/thoda-waqt-hi/anim/S1/` (lipsync, motion, blink, fall folders).
- GIF approach recipe (complex body action with weight: the slip and fall): `projects/film-01-do-thaliyan/prod/lib/METHOD.md`.
- Skills: `reel-art` (in-betweens), `reel-expression`, `hand-action`, `continuity-check`, `reel-qa`.

## What to do
1. **H-01, her line** ("Sourabh? Aayi beta, aayi!", 0.68 to 3.42 s): lip sync from the line's loudness/words with
   4 clear mouths in H-01b's face (closed, slight, aa, o), head locked, only the mouth changes. The turn from H-01a to
   H-01b becomes real in-betweens (no crossfade ghost): head and shoulders turn together toward the door, eyes lead.
   One blink at most, only at the change.
2. **H-02, the run and the slip**: GIF approach (one 4x4 guide sheet from H-02a, then in-place edits of our plate per
   frame, only the moving figure pasted, room still), so she really runs a few steps and her foot slides out on the
   slip mark (3.5 s). Old woman: quick for her, not athletic.
3. **H-03, the fall and the glasses**: the glasses bounce and skid as real frames (a small sprite move is fine),
   her body settling once; no ghosting.
4. **H-04**: still, except a tiny alive touch only if it does not shake (her fingers relax once). No camera shake
   anywhere (he calls it vibration).
5. Output: `anim/H/H-step2-v1.mp4` (same 6.0 s, same audio), `STEP2-NOTES.md`, watch.html updated (v2 and step 2 side
   by side). Run `reel-qa` on it (every frame of the talking and fall shots, hands, faces, no ghost frames) and fix
   what fails before reporting. Report in under 8 lines with the URL. Then stop.
No em-dashes.
