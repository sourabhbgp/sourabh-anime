# Fix brief: ep 02 step 1, v1 to v2 (both QA reports)

Do not call the advisor. You are the fixer (art + build). Read `reviews/QA-STEP1-CONTINUITY.md` and
`reviews/QA-STEP1-VISUAL.md` in full; fix everything below, nothing else. Load `reel-art`, `reel-expression`,
`continuity-check`, `studio` (+ `studio/CONTRACT.md`). Board = `board`, build = `step1/build.py`.

## Art fixes (edit each frame as ref 1, features or the one object only; `codex_image.py` with `"board"` and `--force`)
1. **S1-03Wr2**: redraw on the S1-03Wr1 plate (same camera, set, brush centre-front, barber pose): only the boy's head
   tilts up and his eyes go UP to the barber's face; mouth small and closed, no smile.
2. **S1-04Wr2**: mouth only: flat and sealed, no smile; keep the wide hopeful eyes.
3. **S1-06r1**: the hand and cuff carrying the brush in the barber's skin tone (the same tan as his forearm), pale blue
   check cuff.
4. **S1-07r1**: the brush lands centre-front of the boy, the same spot as S1-02 / S1-03Wr1.
5. **S1-01e**: irises only: both slide to the LOWER-LEFT corners (the brush is at picture-left/front). Nothing else.
6. **Safe zone**: the brush must sit above y 1500 of 1920 (Instagram caption zone) in S1-03r1, S1-03Wr1/04Wr1,
   S1-06r2, S1-07r1: first try the build's focus (lift the frame, fy and zoom); redraw S1-06r2 so the brush passes at
   about y 1150 to 1450 if framing cannot do it.
After each art fix run the blind check and keep its answer in `step1/CHECKS.md`:
`codex exec -m gpt-6-astra -s read-only --skip-git-repo-check --ephemeral -i <frame> -o <out> "One line each: what is
the boy looking at; does he smile; anything physically wrong, a duplicate brush, odd sizes?" </dev/null`.
The boy must not smile from the brush onward; no hair on his upper lip after the opening; one brush.

## Build fixes (`step1/build.py`)
7. Hard cuts (no dissolve) at the same-face pose changes in the opening (0.8, 1.6, 2.3, 3.1) and at 27.7; at 13.1 and
   18.9 a hard cut; at 24.1 a 10-frame dissolve. Keep the snaps into S1-05r1 and S1-06r1.
8. Safe zones as item 6; scissors grip out of the right button zone in the opening (focus x about 0.47).
9. Pacing: S1-03r1 1.5 s, S1-03Wr1 1.2 s; S1-06r1 1.8 s; S1-08r1 2.6 s, S1-08r2 2.2 s.
10. Sound: pickup cue at the frame the brush is lifted, set-down knock on the frame it lands; room bed down 8 dB,
    snips and strokes up 3 dB, then re-gain (if it ends near -20 LUFS, accept: the song goes on top in Edits); move the
    off-screen snip at 26.5 to 27.0.
11. Sharpness: upscale the board frames to at least 1188x2112 before the build (Lanczos is fine for step 1).
12. Scissors on the counter in S1-05r1 only if the continuity report says it is the same counter stretch.

## Output
`step1/out/step1-v2.mp4`, `step1-v2-silent.mp4`, `step1-v2-sheet.jpg`. Check every cut yourself at full size (no two
heads at a dissolve, brush above the caption zone, no smile). Append "v2 changes" to `step1/SOUNDS.md` or a
`step1/CHANGES.md`. Reply with one line. Time box about 45 minutes.
