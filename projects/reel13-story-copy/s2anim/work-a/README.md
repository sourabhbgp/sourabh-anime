# Agent A work folder (Scene 2 shots 01, 03, 05, 06)
Codex jobs: `jobs.py wave1|wave1b|wave2|wave3` -> `jobs-*.json` (logs `wave*.log`), outputs in `out01`, `out03`,
`out05`, `out06` (face crops for the edits in `in/`). Tools (venv `.venv-parler`): `tools/a.py` (helpers, write_shot,
preview), `tools/s01.py mask|build`, `tools/s03.py check|build`, `tools/s05.py check|build`, `tools/s06.py check|build`.
Each build writes `../shots/<id>/*.png` + `seq.json`. Previews (plate size, mix, no camera): `preview/<id>.mp4`.
