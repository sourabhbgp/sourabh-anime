# S1-07fall: his fall in the S1-07 camera (version A, cut R-FALL), v4: the instant fall

Sourabh 2026-11-16: "a 1-second action, an instant fall"; the slow sink-back is removed (the next shot, the top view,
shows him kneeling). Keys + one in-between (`docs/research/inbetween-thirds-2026-11-16.md`), no GIF approach.
Plate = `board/frames/S1-07b.png`. 24 fps; preview frame k = 23.0 s + k/24. Splash: brief 24.57 s, measured onset
24.61 s; B lands at k 38 = 24.583 s.

| # | File | What | Position | Frames (k) | Time | Hold |
|---|---|---|---|---|---|---|
| 1 | f01 | KEY A: standing, head bowed, still (S1-07b's figure) | A | 0-36 | 23.000 | 37 |
| 2 | f02 | near landing: knees a few cm above the road, heels up, torso forward | about 0.9 of A to B (head drop 0.89) | 37 | 24.542 | 1 (ones) |
| 3 | f03 | KEY B: both knees on the road, torso forward, hands on thighs | B | 38 | 24.583 | 1, LANDS on the splash |
| 4 | f04 | impact: B squashed as a whole (x 1.012, y 0.965 about the knees) | B compressed | 39 | 24.625 | 1 |
| 3 | f03 | KEY B, still | B | 40-46 | 24.667 | 7 (0.29 s); cut to the top view at about 24.96 s |

The preview holds B to 26.0 s only so the clip keeps its length; in the film the cut comes after k 46.
Movement: A to B in 2 frames (0.08 s), B settled by 24.67 s: the whole action from the first move to stillness is
0.17 s, then 0.3 s of stillness. No easing into B: it hits.

## Sources
- f02 = Codex in-place edit of S1-07b from GIF guide frame g09 (`work/r09.png`); f03/f04 from g10 (`work/r10.png`).
- One background `work/bg.png` (S1-07b outside the move box, the clean empty plate `work/empty2.png` inside: no pillar,
  the wall runs to the gate); outside each figure matte every frame equals bg.png.
- Ground pass (`ground()` in fall_lib.py): soft contact shadow under every part touching the road, pushed toward the
  camera (porch lamp behind him), and a faint dark mirrored reflection. Splash and rain stay motion layers.
- Tools: `fall_lib.py` (run with `./py`, a uv env with rembg, opencv, scipy). Unused earlier drawings stay in `work/`
  (the slow give and sink-back poses) until Sourabh approves this version.

## Files
- `f01.png ... f04.png` (941x1672, plate size); `fall-preview.mp4` (1080x1920, 24 fps, 72 frames, audio 23.0 to
  26.0 s of `audio/S1/S1-FINAL-snehithane.wav`); Studio `s1-recut/frames/S1-07fall.png`.
- Use f01 instead of S1-07b for any hold before the fall (same figure, the shared background).
