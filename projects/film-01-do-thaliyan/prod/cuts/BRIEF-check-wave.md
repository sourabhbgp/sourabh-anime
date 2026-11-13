# Brief: CHECKER (read-only) for Do Thaliyan Scene 1, wave 1 cut groups

Load the `continuity-check` skill and follow it. Repo `/Users/sourabh/Desktop/sourabh-anime`. You NEVER generate or
edit images, prompts or files other than your report. Do NOT call the advisor tool. Do NOT start other agents. No
em-dashes. Never `rm -rf` a variable path: make scratch folders with literal paths under /private/tmp/.

Facts: `board/STAGE-SHEET.md` (lota lines 14 and 15), `board/LEDGER-S1.md`, `director/PRODUCTION-S1.md` (sections 0,
1, 2 and "Notes from the pilots": no cloth or hair flutter without wind, parallax only with a real foreground object,
one base drawing per character per camera), approved masters `prod/masters/`, Amma `prod/look/AMMA-colour-sheet.png`.
Items: the group named in your prompt: its `prod/cuts/<GROUP>-NOTES.md` lists every image used and every MP4 in
`render/cuts/`. All 10 questions: stills at full size, every render stepped frame by frame at every change (Q9 no double
head or ghost, Q10 plate pixel-identical, no seam, no flutter) and its length against the plan.
Write `prod/cuts/check-<GROUP>.md`: one line per FAILED item (cut, Q, what you see, fix), counts per question, files
opened. Print `CHECK DONE <GROUP>`. Further groups come as later prompts in the same session.
