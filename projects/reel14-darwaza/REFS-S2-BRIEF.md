# Reel 14 Darwaza: scene 2 characters and places (Studio step 1)

Never call the advisor. Time box: 40 minutes. Sourabh (2026-12-04): "don't over-engineer". Lean: one image per
ref, one fix at most, then hand to Sourabh in Studio. No review agents, no extra variants.

Load first: `studio`, `reel-art`, `continuity-check` (and `reel-expression` only for Mummy 30's face if you must edit it).
Follow `studio/CONTRACT.md`. Board `projects/reel14-darwaza/board` (konte.json exists, refs cut `S0-REF`). Studio runs
on 127.0.0.1:4747 (do not start or stop it). Read `REFS-HOOK-BRIEF.md` (how the hook refs were made: same rules) and
`director/CAST-PLACES.md`.

## Scene 2 in one line
Years earlier, bright afternoon: the same bell rings non-stop; young Mummy (30) hurries down the SAME hall to the
SAME front door, wiping her hands, half cross, half laughing; opens: Beta (7, school uniform, bag) still pressing the
switch, grinning; "Ghanti tod doge kya! Ungli hatao!"; his finger lifts; then his tiny school shoes kicked off by the
doorstep.

## Add these refs to S0-REF (all `"scenes": ["S2"]`), then open the board for Sourabh
1. `S0-mummy30`: EXISTS. Copy `brand/characters/chhota-sourabh/mummy.png` (MM-3, about 30). Put it next to
   `S0-mummy68` and check she reads as the same woman younger (face shape, nose, eyes). Only if she clearly does not,
   one face-only edit toward S0-mummy68's features (younger), never a new design.
2. `S0-beta7`: already approved: add `"S2"` to its scenes, nothing else.
3. `S0-hall-young`: STATE EDIT of the approved `S0-hall-old.png` (same camera, same room, same door, same window,
   pixel-close layout): years earlier, bright afternoon sun through the window, fresh paint, clean tidy floor, no dust,
   NO plastic chair, NO stool, NO pill strips, NO garlanded photo of Papa (he is alive then), no steel trunk, no curled
   runner (a neat runner lies flat), a family sofa in a warm colour where her chair was, a small shoe rack by the door
   with small black school shoes missing (he is out). Warm, alive, lived in. Front door SHUT.
4. `S0-porch-young`: STATE EDIT of the approved `S0-porch-old.png` (same camera, door, step, gate): bright afternoon,
   fresh paint, porch lamp OFF, gate ajar, plants alive, the SAME bell switch on the door's right jamb but newer
   (white plate, round button), clean step.
5. `S0-door-inside-young`: Use `projects/chhota-sourabh/character/frames/PL-door.png` (same house years earlier, from
   inside, child height). Check side by side that its door matches S0-hall-young's door (shape, colour, frame, side).
   If it does, copy it in unchanged; if not, ONE state edit to match the door (nothing else).
6. `S0-schoolshoes`: NEW prop, small: a pair of tiny black school shoes (age 7), kicked off, one on its side, white
   socks stuffed in one, on the inside doorstep tile by the open door's threshold, bright afternoon light. Same anime
   style as the hall. 9:16 close insert.

Same style as the approved hook refs. Images via `scripts/codex_image.py` (jobs carry "board" and "out" = the slot).
Look at each result at full size once before putting it in Studio.

## Done
Run `node studio/cli.mjs open projects/reel14-darwaza/board`. Reply in the pane with the six slot ids and one line
each (what you did, any doubt). Do not draw any scene 2 frames: Sourabh approves the refs first.
