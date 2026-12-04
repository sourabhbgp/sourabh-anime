# Reel 14 Darwaza: scene 2 frames (Studio), lean

Never call the advisor. Time box: 60 minutes for all 8. Sourabh: "don't over-engineer". Per drawing: draw, look at
it once at full size (hands and faces zoomed), at most ONE fix, then move on. No review agents.
Sourabh approved the plan `director/PLAN-scene2.md` and every ref it uses (S0-mummy30, S0-beta7, S0-hall-young,
S0-porch-young, S0-door-inside-young, S0-schoolshoes) on 2026-12-04.

Load skills: `studio`, `reel-art`, `reel-expression` (faces only), `hand-action` (the finger on the switch),
`continuity-check`. Follow `studio/CONTRACT.md`. Board `projects/reel14-darwaza/board` (Studio running; never start or
stop it). Draw with `scripts/codex_image.py` (jobs carry "board" and "out" = the slot). Add an S2 scene cut to
`board/konte.json` with the 8 panel ids from the plan (S2-01-plate, S2-01a, S2-01b, S2-02a, S2-02b, S2-03-plate,
S2-03a, S2-03b) plus S2-04 = a copy of S0-schoolshoes. 9:16, same size as the hook frames (941x1672).

**What to draw:** the plan's "Drawings (8)" exactly, with the plan's shot text and the ledger column in every prompt.
- Locked plates: the first image of a camera is drawn whole; the others are in-place edits (only the person or hand
  changes; the room pixel-identical; paste the changed region back onto the plate if Codex drifts).
- S2-01-plate must register with `board/frames/S1-H1b.png` (same camera; the young-era state from S0-hall-young).
- Beta 7 never changes look: copy `S0-beta7` (gold/yellow eye on his right eye = picture left, same hair, white
  half-sleeve shirt, navy shorts, school bag). Mummy 30 = `S0-mummy30` exactly (face, hair, clothes).
- Finger and switch (03a/03b): one small hand, 5 fingers, index on the round button; 03b the finger clearly lifted
  (a visible gap) and nothing else changed.
- Nothing important in the bottom 20 % or the right 13 % (caption and buttons).
Order: S2-01-plate, 01a, 01b, 02a, 02b, 03-plate, 03a, 03b. After each one, it goes into Studio as needs_approval.

## Done
Reply in the pane: the 8 slot ids, one line each (pass, or the one doubt left). Do not build video.
