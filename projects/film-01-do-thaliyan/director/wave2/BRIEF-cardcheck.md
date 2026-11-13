# Brief: CARD CHECK, Scene 1 wave 2 (read-only, text first)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. Read-only: do not edit any
card or sheet. Do NOT call the advisor tool. Do NOT start other agents. No em-dashes. No Devanagari in the terminal.

## Job
Fresh eyes on the 14 cut cards in `prod/cards/` (plus `INDEX.md` with its 24 disagreements) BEFORE any image is
drawn. In wave 1, 58% of fails were facts not locked in screen terms; a wrong card now costs images later.

Check every card against `board/STAGE-SHEET.md`, `board/LEDGER-S1.md` (rows S1-25 to S1-42),
`director/PRODUCTION-S1.md` (timeline, method rows, fallbacks, "Notes from the pilots" which override older lines),
`prod/pilots/s1-38-40/NOTES.md`, `media/sound/s1/_line_words-v3.json` for S1-37. Images: only where a card's crop box
or screen placement must be checked against its master (`prod/masters/*.png`, `prod/pilots/s1-38-40/CU-M.png`) or
the milkman sheet `prod/look/MILKMAN-colour-sheet.png` (APPROVED; gamchha on his LEFT shoulder). One look each.

For each card answer: (1) times and frames match the LOCKED timeline and add up to the scene; joints with the
neighbour cuts match (push values, eyes, poses, light); (2) every person's side, facing, hand and eye line is
consistent with the stage sheet and with the cut before and after (screen direction across cuts: the milkman walks
picture RIGHT to LEFT); (3) every prop state matches the ledger; nothing invented; (4) the crop box is inside the
master and frames what the board frames; (5) the method and drawing count can actually make the moves listed; the base
drawing is named and shared where it must be; (6) budget matches the plan; (7) fallback named; (8) "not in picture"
covers the ledger's absences and the pilot notes (no flutter without wind, no parallax behind a building, no tears).
Also judge each of the 24 disagreement resolutions in INDEX.md: agree or say what is right.

## Write `prod/cards/CHECK.md`
A table of FAILS only: card, field, what is wrong, the fix in one line, source line. Then one line per card: PASS or
FAIL. Then the disagreement verdicts. Print `CARDCHECK DONE <n fails>`.
