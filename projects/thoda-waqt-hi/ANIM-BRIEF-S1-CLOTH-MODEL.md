# Pilot brief: her hair and skirt in the wind with a video model on Modal (Scene 1, two close shots)

Worker (new-method pilot). Never call the advisor. Do not commit. Load `hair-wind` and `reel-qa` first. Work in
`anim/S1/clothmodel/`. GPU = Modal only (logged in; client and pattern in memory `modal-training`; stay well inside
the free $30/month: log the $ of every run).

## Sourabh's idea (2026-11-16)

Close hair and cloth moving in the wind were rejected as a code "wave". Drawing them is slow. Try an open video model
on a cloud GPU for ONLY the hair and the skirt: they are objects, no face, so the model's usual damage (faces drift,
quality drops) matters less. Knees/body moves are NOT part of this (the model degrades the person).

## Shots (pick the two where her hair and skirt are close and big; start with these)

1. Shot 2, `board/frames/S1-01.png` (over her shoulder: her long wet hair and her floral skirt in the foreground).
2. Shot 5, `board/frames/S1-03ha.png` (her skirt near the fence).
Times and pushes: `anim/S1/S1-TIMING-vA.md`; the current scene render `anim/S1/S1-motion-v4.mp4` (do not edit v4;
another agent owns it).

## Method

- Existing code to start from: `lab/anime-video/anisora_i2v.py`, `lab/anime-video/wan22_i2v.py` (Modal),
  `lab/hair-wind-test/wan_composite.py` (masked composite). Past results to beat (memory `no-video-models`,
  hair-wind skill table): Wan hair-only gave little motion for $0.66 a try; AniSora clips were soft at 832x480 and
  drifted. Learn from them; do not repeat a failed setting.
- Image-to-video from the plate at the highest resolution the model handles well, 2 to 3 s, prompt: heavy rain,
  wet hair and wet skirt sway gently in a light gust, wet fabric is heavy (slow, small, weighted motion, no flutter),
  camera locked, nothing else moves. Wet cloth and wet hair move LESS and SLOWER than dry ones.
- Use the model ONLY inside a soft mask of her hair and her skirt: everything else (faces, hands, bodies, the
  background, him) stays the original plate pixels. Match the masked region's sharpness and colour to the plate
  (upscale + sharpen as needed so it does not read soft next to the drawing). Loop or ping-pong only if invisible.
- Then put the result under the same camera push as v4 for that shot and make a side by side:
  `clothmodel/S1-01-compare.mp4`, `clothmodel/S1-03ha-compare.mp4` (left v4 as is, right with the model's motion)
  at phone size and full size.

## Judge it yourself before reporting (fail = say so plainly)

Does the motion read on a phone? Weighted wet cloth, not a wave, not jelly, no boiling texture, no flicker of the
floral print, no edge seam at the mask, sharpness equal to the plate? If a try fails, change one thing and try again;
stop after about 4 tries per shot or $6 total. Report to the orchestrator in 4 lines: which model and setting, what
it cost, does it pass, file paths. Then stop.
