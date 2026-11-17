# Brief: Scene 3, the WALK pilot on S3-06 with AniSora (worker "walk", Opus). Never call the advisor. Do not commit.

Read `anim/S3/INBETWEEN-PLAN-v6.md` section 1 (the plan Sourabh asked for), `anim/S1/clothmodel/REPORT.md` and its
code (`cloth_i2v.py`, `prep.py`, `masks.py`, `composite.py`: the Modal AniSora V3.2 setup that works), and look at
`board/frames/S3-06.png` (him mid-stride left of the bench) and `S3-07a.png` (where he sits next).

Goal: in S3-06 (scene time 19.6 to 22.6, 3.0 s incl. the dissolve in 19.25 to 19.95) he really WALKS 3 to 4 steps left to
right toward the bench, instead of a held stride. Only his figure comes from the model.
1. Clean plate: paint him out of S3-06 (`scripts/codex_image.py` edit or local inpaint), so the wall/bench/pavement
   behind him exist when he moves. Check it at full size against the plate (nothing else changed: diff outside his
   area = 0 after compositing back).
2. Clip: a crop around his path (upscaled, like the cloth recipe), first frame = the plate crop, prompt: a calm walk,
   head down, hands in pockets/at sides as drawn, steady camera, nothing else moves. 2 to 3 variants (motion score,
   with/without a last frame: an edit of the plate with him 3 steps further, same pose family). Batch them in one
   container. Budget: stop and report past $5 of Modal.
3. Composite: per-frame matte of him only (SAM2/rembg or the model's difference against the clean plate), over the
   clean plate; the friends, stall, tree, road = plate pixels. Feet on the ground, a soft contact shadow.
4. Checks: no foot sliding, outfit kept (denim jacket open, mustard cuffs, navy tee, black shorts, white flip-flops,
   his hair shape), no melting limbs, sharp like the plate, no matte seam, motion even (re-time on twos if bursty).
   Output `anim/S3/walk/` with a side-by-side compare (v4 shot left, walk right) + a phone-size copy + `REPORT.md`.
Do not edit `board/frames/`, `layers_s3.py` or the builders (others are working there). Report in 3 lines, stop.
