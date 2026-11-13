---
name: continuity-check
description: Use when any generated image (storyboard panel, set master, character edit, in-between or patch sheet, final film frame) is about to be used or shown, when a prompt is about to be sent for a scene with props, people or a fixed set, or when frames show a wrong person or clothes, a prop in the wrong state, a jumping set, a door swinging the wrong way, a floating hand, sunk feet, a double head or a shimmering background.
---

# Continuity check

Big, obvious errors (wrong person, prop state, set, impossible body, floor level, double head, shimmering plate) are
caught by ONE narrow read-only checker agent against written facts, not by the agent that drew the image. Self-checks
and thumbnails missed them on the Do Thaliyan board (7, then 6 fails after the drawer had said "fixed").

## Needs (written before any image)
- **Stage sheet**: fixed set facts (floor plan in screen terms, door hinge side and swing, levels, never-list, one
  master picture per person). Example: `projects/film-01-do-thaliyan/board/STAGE-SHEET.md`.
- **State ledger**: one row per cut, fixed words (where each person is, each prop's state, door, light).
  Example: `board/LEDGER-S1.md`.
- Prevention lives in the prompt script (stage facts + ledger row + BODY and LEVELS lines in every prompt), not in
  extra checks.

## Pre-flight (text only, before generating; any "no" = rewrite the prompt)
1. Every visible prop and the door have their ledger state written? 2. Each person's place named, destination in
frame? 3. One camera, one time span per image? 4. Nothing contradicts the ledger rows before and after? 5. No attached
file shows a state this image must not have? 6. Panel count fixed, end state per panel?

## Post-check (one look per image at FULL size; yes or no only)
| Q | Question |
|---|---|
| 1 | Right person, matching the master in every visible PART (face, hair, clothes print, blouse, build); same size and clothes across one camera |
| 2 | Each person where the ledger says, facing the right way |
| 3 | Each prop (plates, lota, steam) in its ledger state |
| 4 | Door in its ledger state, swinging the way the stage sheet says |
| 5 | Nothing the stage sheet forbids; nothing the row lists missing |
| 6 | Same set and framing as the master / other panels of the camera (nothing jumps or squashes) |
| 7 | Body possible: every hand joined to a body in frame or hidden behind something solid; head at most to profile unless the body turns; nothing floats |
| 8 | Floor levels: feet on the floor they stand on, nobody sunk |
| 9 | (animation) No double head or ghost at any change: all states of one camera registered on one locked head/body |
| 10 | (animation) The plate is pixel-identical under every edit and layer: no shimmer, drift, seam or mask edge |

Anything outside these questions is NOT a fail (taste is the creator's).

## Running it
- **Two roles, same questions.** The agent that DRAWS uses the questions as a self-check while it works (cheap
  prevention). The GATE is a separate fresh checker agent, started by the orchestrator (main session) only, never by
  a worker: a maker checking its own work misses errors (S1-42 pilot: self-check passed, the checker found 4 fails).
- Spawn ONE fresh read-only checker (herdr pane in this repo) with `checker-brief.md` filled in. It never generates,
  edits images or prompts. Output: one line per FAILED item (id, Q number, what it sees, fix), then counts.
- Redraws: a state fail on a correct picture = single-region edit; a space or pose fail = fix the text, redraw that
  cut. Second fail on the same item = switch method (one key frame -> whole cut in one image; KEY -> GIF), never a
  third edit; mark it RED for the creator.
- Re-check only the fixed items, all questions, before saying fixed.

## Common mistakes
| Mistake | Fix |
|---|---|
| The drawer checks its own images | Always a separate fresh checker |
| Checking a contact sheet or thumbnail | Open each file at full size, crops at 3 to 5x for hands, feet, doors, borders |
| Adding a new check pass for a new error type | Add a question to the one post-check look |
| Edit after edit on one panel | Second fail switches method |
