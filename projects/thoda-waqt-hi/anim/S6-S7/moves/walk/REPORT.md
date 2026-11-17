# S6-01 walk + gate opening, video model (worker vmwalk, 2026-11-17)

- Model: AniSora V3.2 (Wan 2.2 i2v-A14B, 8 steps), first/last frame = S6-01a / S6-01b, 41 frames @16 fps, 768x1152 crop.
- GPU: H100 only, 3 seeds (4096, 1234, 777) in 3 parallel containers (`moves_i2v.py::parallel`, runs/walk.json).
  Each container ~250-280 s (load ~90 s, generate ~160 s). Wall 5 min. **Cost $1.01** (0.32 + 0.32 + 0.37).
- Fix done: each clip is saved to the Modal volume (`/w/moves-out/`) as it finishes and returned by its own container,
  so a stop keeps every finished clip.
- Prompt now spells the gait (left, right, left, right, the planted foot while the other swings) and the hand pushing
  the gate open.

## Verdict: seed 777 picked
- Legs: one continuous motion, the stride legs swap through each passing position (no repeated pose, no same-leg-twice
  as in v2's held poses). Feet stay on the road, no sliding or extra limbs seen in the leg strips (work/legs-s*.png).
- Gate: he turns toward it, the right hand reaches the gate, the leaf swings open, last drawing lands on S6-01b.
- Reflection: 777 keeps his reflection on the wet road through the middle drawings; 4096 loses it mid-walk; 1234 close to 777.
- Watch for: the face in the early profile drawings is the model's own (tiny in this wide, no paste set for the walk);
  the gate leaf settles in the last 2 drawings into the plate's open position (small step).

## Delivered
- `walk/frames/` walk-00..20.png + mattes + chart.json (drawings 0.08 to 2.00 s, on twos, latch 1.95).
- `hook.py`: for walk it now replaces v2's held IB:walk poses entirely (INNER[1] = one hard swap to S6-01b at the end).
  Builder use: `hook.install(B, only=["walk"])`.
- `walk/compare-walk.mp4` (+ `-phone.mp4`): v2 held poses | video model, whole S6-01 window with sound, 3 passes.
  Drawn-cycle slot dropped (walk67 closed, per the 19:50 update).
- Not rendered: the full scene or film. Nothing committed.
