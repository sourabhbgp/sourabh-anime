# Scenes 6 + 7 video prep (worker vid67, 2026-11-17)

Built on the PLAN's clock (no audio yet). Render: `work/S6S7-prep.mp4` (24 fps, silent).

- `build_s6s7.py`: 8 shots, joins, camera moves, Scene 5 v2's out-handle dissolve, inner swaps, faces, motion layers.
  The clock is the `PLAN` dict (written to `timing-plan.json`); `--audio-clock` reads `timing-audio.json` (same keys:
  cuts, swaps, dissolve_03a_x, wide, end, lines, laugh, puddle_step, eave_drip_x), to be made from
  `audio/S6-S7/timing.json` once Sourabh approves the audio. Then: lip charts from the voice stem (syllables, as Scene 5
  v2 `HIM02`), laugh pulses from the laugh takes' envelopes (`laugh_env` in `anim/S5/build_s5_v2.py`), the end = cadence + 1.8.
- `faces/`: 25 drawn states on 11 faces (Codex in-place edits of tight crops, one fixed mask per face; `crops.py`,
  `make_jobs.py`, `fit.py`, `composite.py`; checks in `faces/work/zoom-*.png`).
  him63 (S6-03) closed/slight/o/ee/smile (+plate aa); him71a (S7-01a) closed/slight/o/ee (+aa); mum71b (S7-01b)
  slight/aa/ee/smile (+pressed smile); him71b half/wide laugh (+grin); him72a, mum72a, him72b, mum72b half/smile
  (+wide laugh); two73a half/smile (+wide); blink lids him64a/him64b half/closed (the S6-04 smile swap at 7.3).
- Layers: S6-01 drips (eave, gate bars), road rings, the kneel-spot ring (t 0.95, to re-time to his step), reflections
  shimmer (people masked by their clean plates), porch lamp, two birds settling into the tree; S6-02 porch drips with
  rings, lamp; S6-03 lamp; S7-01/S7-03a flame flicker + kadhai steam; S7-02 steam; X drips (one at 19.6), road rings,
  reflections, lamp, the window breathing.

## Placeholders (need in-betweens, the plan's animation step)
- S6-01 walk a > b (4-frame cross at 1.4) and the step through the puddle; S6-02 feet (held drawing);
  S6-04 turn b > c (5-frame cross at 8.4, the camera follows him right); S7-01 reach and ladle tap a > b (5-frame cross
  at 10.4); the lean onto his shoulder (now the S7-02 > S7-03a cut).
