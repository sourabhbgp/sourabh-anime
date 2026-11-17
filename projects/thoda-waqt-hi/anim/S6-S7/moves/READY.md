# S6-S7 moves: READY (worker moves67, 2026-11-17 19:20 IST)

**No move is ready. The builder keeps v1 as is for all five** (walk = dip through the empty lane, feet = held drawing,
turn = cut inside a blink, reach = cut on the action, lean = the S7-02 > S7-03a cut). Do not call `hook.install`.

Why: the Modal run was stopped on the orchestrator's order (deadline) after 6 of 10 clips (walk x2, feet x2, turn x2).
`moves_i2v.py` (like the S3 scripts) returns all clips only when the container finishes, so stopping it lost them all:
`raw/` is empty. The reach clip had not started. The walk/reach compares seen earlier were pipeline tests on fake
crossfade clips. They are deleted and were never real moves.

Cost: one container, 18:53 to 19:20 IST (about 27 min), about $1.5 on an A100-80GB ($3.27/h) or about $2.1 if Modal
gave an H100. The log does not name the GPU.

Ready to run later (all built, tested on fakes): `prep.py` (inputs + `runs/run1.json`), `moves_i2v.py`, `composite.py`,
`faces.py`, `hook.py`, `compare.py`. Fix first: write each clip to the volume or return it as it finishes, so a stop
keeps the clips that are done.
