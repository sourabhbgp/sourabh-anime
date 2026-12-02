# Agent A work folder (shots 01, 03, 06)
Codex jobs `jobs1-5.json` (edits and guides in `01/`, `03/`, `06/`), patches in `*/p/`, tools in `tools/`:
`comp.py` (crop/patch/frame, from ep01), `cells.py` (split guide sheets), `build01.py` (shot 01 composites),
`assemble.py` (writes `../shots/{01,03,06}` and their seq.json), `preview.py` (plate-size preview with the mix:
`preview/01.mp4`, `03.mp4`, `06.mp4`). Re-run: `.venv-parler/bin/python tools/build01.py && ... tools/assemble.py`.

## Fix round 1 (2026-12-02)
- 01: `tools/lid.py` (lid+hands+sleeves matte from the plate) and `tools/build01v2.py` (rigid lift over `01-open`,
  timeline `01/v2/timeline.json`). The old Codex lift drawings in `01/` are no longer used.
- 03: `tools/mouths03.py` (painted quiet mouth set, `03/v2/m-*.png`), `tools/down03.py` (hand lowering patches
  `03/v2/p-down1..3` from guide `03/v2/guide-down.png`).
- 06: `tools/build06v2.py` (torn base `06/v2/torn-base.png`, clean fill `06/v2/p-clean1.png`, hand matte
  `06/v2/hand.npy`, timeline `06/v2/timeline.json`). The old s1-s4 drawings are no longer used.
Re-run: build01.py, build01v2.py, mouths03.py, down03.py, build06v2.py, then assemble.py (venv `.venv-parler`).

## Fix round 2 (v3, 2026-12-02)
Codex jobs `jobs-v3a..e.json` (logs `v3a..d.log`), outputs in `01/v3`, `03/v3`, `06/v3`. Tools:
`tools/v3prep.py` (ref crops), `tools/build01v3.py mask|build`, `tools/base03v3.py` (03 base: straps off, new food),
`tools/build03v3.py patches|build` (mouth set, notches, lift/rest, writes shots/03 + seq.json),
`tools/build06v3.py`, then `tools/assemble.py` (seq.json for 01, 03, 06). Previews: `preview/0{1,3,6}-v3.mp4`.

## Fix round 3 (v4, shot 01 only, 2026-12-02)
`tools/build01v4.py build4`: full-cover closed lid (group 205 px lower, arms extended up), clips at 0.067, lift
0.133 to 0.867 on twos, open box held 0.933 to 1.70, no shadow (box and food pixel-locked). Writes shots/01 + seq.json.
Preview `preview/01-v4.mp4`.
