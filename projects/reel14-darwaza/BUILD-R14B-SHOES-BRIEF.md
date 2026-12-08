# Reel 14 Darwaza r14b: splice the new sneaker shot (ONE shot), then STOP

Never call the advisor. Time box 60 min. Do not touch r8-r13 files, r14a, or any other shot.
Master = `video/r14/darwaza-r14a.mp4` (r13 + the trolley revert; `video/r14/SPLICE-r14a-trolley.md`). Tool =
`video/shot_splice.py` (GOP splice, `--verify`), render helper `video/r14/render_r14.py` (read both first).

Sourabh APPROVED (2026-12-08 23:02) `S2S3-c1`, `c2`, `c3` (`video/r14/art/`, notes `art/r14v2/NOTES.md`): drawn from
scratch on S2-04b's camera to replace S2S3-b1 > b2 > b3r > b4 (r8 build_r8.py ~line 215-230; r12 build_r12.py ~line
510-555 `jump12` / `legs_enter`).
1. Find the exact r14a frame range of the shoe sequence (the S2-04b > b1 dissolve through b4, up to the hard cut into
   S3-01a at frame 553). Keep the range's length and every cut frame the same (the audio is copied untouched).
2. New timing inside that range: S2-04b > c1 the SAME dissolve as now (same frames, same push); c1 holds where b1 held;
   HARD CUT c1 > c2 where b2 appeared (NO legs_enter slide, no dissolve between c1 and c2); c2 holds through b2+b3r;
   hard cut c2 > c3 where b4 appeared; c3 to the cut. Same camera push rate as the shot has now, centred (the trolley's
   right edge sits near 99 % width: push centred or slightly left, never right). Upscale c1-c3 to the plates' -hd size
   the way the build does for the others.
3. Render only that range (render_r14.py pattern), splice > `video/r14/darwaza-r14b.mp4`, `--verify` (0 frames and 0
   packets differ outside the range, audio equal). Check every frame of the range yourself at full size: no ghost, no
   double shoe, no swim at the S2-04b > c1 dissolve, the c2/c3 cuts clean, the S3-01a cut after it matches (same
   sneakers, jeans). Strip `reviews/r14/r14b-shoes-strip.png`. Copy to `~/Desktop/darwaza-r14b.mp4`.
Reply in 5 lines: path, range, verify result, strip path, anything odd. STOP.
