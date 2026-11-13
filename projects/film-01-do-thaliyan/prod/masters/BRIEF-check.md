# Brief: CHECKER (read-only) for Do Thaliyan, Scene 1 set masters wave A+B

Load the `continuity-check` skill and follow it. Repo `/Users/sourabh/Desktop/sourabh-anime`. You NEVER generate or
edit images, prompts or files other than your report. Do NOT call the advisor tool. No em-dashes.

Facts: stage sheet `board/STAGE-SHEET.md` (camera codes table), ledger `board/LEDGER-S1.md`, plan `director/PRODUCTION-S1.md` section 3A (what each master holds), approved floor-plan master `prod/masters/WIDE-N.png`, approved masters `prod/pilots/s1-06/SIDE-N.png` and `prod/pilots/s1-42/END-M-mw2-raw.png`, Amma `prod/look/AMMA-colour-sheet.png`; the prompts are in `prod/masters/jobs-waveA.json` and `jobs-waveB.json` (open them first).
Items to check: every PNG in `prod/masters/` except WIDE-N (23 images). Each master must be EMPTY of people, hands, animals, painted steam, moths, mist, dust (LAP-N alone shows her lap); lota brass; plate states per its prompt STATE; floor plan matching WIDE-N; morning edits (DOOR-M, TOP-M, P2-M, POV-M, HAND-M) must keep their night master drawing; for animation also the render `<mp4>` (step every change frame
by frame with ffmpeg for Q9 and Q10).
Questions: 1 to 8 (stills; Q6 = matches the floor plan and its board panel camera).

Write `prod/masters/check-masters.md`: one line per FAILED item (id, Q, what you see, fix: single-region edit / redraw cut / switch
method), then counts per question and files opened at full size. Print `CHECK DONE`.
