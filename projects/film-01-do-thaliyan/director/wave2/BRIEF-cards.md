# Brief: CUT CARDS for Scene 1 wave 2 (text only, no images made)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/` (branch film/01-do-thaliyan: do
not commit). Do NOT call the advisor tool. Do NOT start other agents. No em-dashes. No Devanagari in the terminal.

## Why
In wave 1, 58% of first-round fails were facts not locked in screen terms before drawing (mat row, lota and ring
place, pallu side, plate side, kneel spot, hot or cold food, door swing). A card per cut, written before any image,
removes that class. You write the cards; a fresh checker reads them against the sheets after you.

## Cuts (14): S1-26, S1-27, S1-28, S1-29, S1-30, S1-31, S1-32, S1-33, S1-34, S1-35, S1-36, S1-37, S1-39, S1-41

## Read
- `director/PRODUCTION-S1.md`: section 0 rules, the timeline rows and method rows for these cuts, kit, fallbacks,
  sound timings, and "Notes from the pilots" at the end (they override older lines).
- `board/STAGE-SHEET.md` (all of it; lines 14 and 15 lota and ring), `board/LEDGER-S1.md` rows S1-25 to S1-42,
  `director/EKONTE-S1.md` panels for these cuts (text), `prod/pilots/s1-38-40/NOTES.md` (S1-36 smile must match the
  approved S1-38 base; S1-37 is cut against S1-38), `media/sound/s1/_line_words-v3.json` (S1-37 word times),
  memory-style rules in `prod/lib/METHOD.md` if it exists yet.
- Images: look ONLY at the set master each card crops from (`prod/masters/*.png`, `prod/pilots/s1-38-40/CU-M.png`,
  `prod/pilots/s1-42/END-M-mw2-raw.png`) and the milkman sheet `prod/look/MILKMAN-colour-sheet.png` if it exists.
  One look per master, at full size, to place things in screen terms. No board panels unless a card cannot be
  written without one.

## Write `prod/cards/<cut>.md`, one per cut, about 15 lines, exactly these fields
1. **Time:** locked start and length in seconds and frames at 24 fps (say which timeline column you used: the locked
   one, not the board one), the transition in and out.
2. **Frame:** the master, the crop box on it in pixels (x, y, w, h on the master), the camera move (from to, easing).
   If the board framed closer than the master (S1-03 in wave 1 lost 4 rounds to this), crop to the board's framing.
3. **Who and where, in screen terms:** each person: picture left or right, which way they face, what is visible
   (head out of frame etc.), which hand does what, where the eyes point (picture left or right, up or down).
4. **Props and states:** both mats (row, side), both plates (which mat, clean or used, which side of the plate), lota
   (brass, where), ring, door (open or shut, which way it swings in screen terms), bulb, food hot or cold, the
   milkman's cans, bicycle, gamchha side. Copy the stage sheet and ledger lines; never invent a new state.
5. **Moves:** the timing list from the plan in frames (start frame, length), and for each moving part: the method
   (CAM, LAYERS, FACE, KEY, GIF) and how many drawings.
6. **Base drawing:** the ONE base drawing every pose of each character in this cut is an edit of (a path that exists,
   or "to draw first", and which cuts share it: S1-30 and S1-33 share the FACE-LOW base; S1-34, S1-35, S1-39 share
   the milkman walk drawings; S1-41 reuses S1-26's plate).
7. **Links:** what must match the cut before and after (pose, push value at the joint, eyes, light).
8. **Image budget:** the number from the plan row; total for the wave around 34 to 40.
9. **Fallback:** named now, from the plan's fallbacks (S1-34: three held mid-step poses, mist dissolves, layer slide;
   walk physics: body calm, only the legs and the arm on the handlebar move by set amounts, feet never skate).
10. **Not in picture:** what must NOT appear (from the ledger: e.g. no sparrow in S1-41, no far walker in S1-36, no
   tears, no flutter without wind, no parallax behind a building).

Also write `prod/cards/INDEX.md`: one table, cut, family (F1 S1-26+41, F2 S1-27+28, F3 S1-29, F4 S1-30+33, F5
S1-31+32, F6 S1-34+35+39, F7 S1-36+37), master, base drawing, budget, and every place where the stage sheet, ledger
and plan disagree (list them; pick the stage sheet unless it breaks a "Notes from the pilots" line; say which).

## Done
Print `CARDS DONE` with the number of cards, the image budget total and the disagreements list.
