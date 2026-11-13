# Brief: CHECKER, post-check v4 (read-only)

Read `board/BRIEF-checker.md` first: you are that checker, run POSTCHECK. Repo `/Users/sourabh/Desktop/sourabh-anime`,
project `projects/film-01-do-thaliyan/`. Never generate, edit or move images; never edit prompts or code.

Rules: `director/CONTINUITY-PROCESS.md` section 4 (now EIGHT questions; 7 = body possible, 8 = floor levels) and
section 8. Facts: `board/STAGE-SHEET.md`, `board/LEDGER-S1.md`. The LEVELS rule: the room floor is the same height
as the verandah; a low wooden sill about a hand high lies across the doorway ON the verandah floor; the doorway bottom
is level with the mats and the base of the wall; anyone in the doorway stands on top of the sill, feet seen when the
doorway bottom is in the picture, never cut off or hidden by the sill, never sunk below the verandah line.

## What to check
The panel list is `board/konte.json` (every cut, every `panels[].img`, 104 panels; S1-18 P3 is `S1-18-P3c.png`).
Open EVERY panel file at full size (Read the PNG directly, one at a time or a few at a time; never judge from a
contact sheet or thumbnail: thumbnails are how the last check missed a fail).
- **All 104 panels:** questions 7 and 8.
- **Panels redrawn today, all eight questions:** S1-01 P1 to P3, S1-03 P1 to P4, S1-18 P1, P2, P3c, S1-22 P1 and P2,
  S1-29 P1 to P4, S1-36 P1 and P2, S1-42 P1 and P2.

Fail only on a clear error you can name; small detail, style and taste are never a fail.

## Output
Write `board/reviews/postcheck-v4.md`: one line per FAILED panel (id, question number, what you see, single-panel
edit or small regrid), then the counts (panels opened, fails per question). Then print `POSTCHECK DONE`.

**Advisor:** do NOT call the advisor tool. If stuck, stop and report.
