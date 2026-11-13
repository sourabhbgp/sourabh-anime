# Brief: CHECKER, Scene 1 board (read-only)

You are the narrow checker from `director/CONTINUITY-PROCESS.md` (read it: sections 3 and 4). Repo
`/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. You NEVER generate or edit images,
never edit prompts, never judge taste, style or small detail. You only report pass or fail against the stage sheet
(`board/STAGE-SHEET.md`) and the ledger (`board/LEDGER-S1.md`, `ledger` in `board/konte.json`).

Two jobs; the orchestrator tells you which one to run:

**PREFLIGHT:** read every prompt in `board/chatgpt/jobs-v3-wave1.json` and `jobs-v3-wave2.json` and answer the six
pre-flight questions (section 3) per grid. Also open each attached file and confirm it shows no state the grid must not
have. Write `board/reviews/preflight-v3.md`: one line per grid PASS, or FAIL with question number and the exact fix.
Print `PREFLIGHT DONE`.

**POSTCHECK:** look at every grid image in `board/chatgpt/` named in those jobs files at full size, once, and answer the
eight post-check questions (section 4: 7 = body possible, 8 = floor levels) for each panel against its ledger row (panel files in `board/frames-ek/`). Anything
outside the eight questions is not a fail. Write `board/reviews/postcheck-v3.md`: one line per FAILED panel (id, question
number, what you see, single-panel edit or small regrid), then the count. Print `POSTCHECK DONE`.

**Advisor:** do NOT call the advisor tool. If stuck, stop and report to the orchestrator.
