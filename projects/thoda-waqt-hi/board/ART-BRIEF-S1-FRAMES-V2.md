# Scene 1 full-size frames from the version 2 sequences (Sourabh 2026-11-16: "sequence is ok now, work on the scene")

Follow `studio/CONTRACT.md`. Board: `projects/thoda-waqt-hi/board` (konte.json now = Scene 1 version 2, 34 slots).
The sequences SEQ2-P1..P5 in `projects/thoda-waqt-hi/lead-options/frames/` are the approved plan. No more splitting.

For every Scene 1 panel in konte.json: one full-size 9:16 picture into its slot `frames/<id>.png`, via
`scripts/codex_image.py` with `"board"` set (Hold is checked for you). Per section, RESUME that section's Codex chat
(sessions in `work/s1/SECTIONS.md`) so faces, place and light stay as in its sequence, and attach that panel's cell
crop from the SEQ2 image as the composition reference. Attach the approved refs (S0-lead-wet, S0-girl-back, S0-gate,
S0-street, brand/characters/lead/master-face.png and body.png). Up to 5 jobs at once (different sections).

Apply everything decided since the sequences, at full size: her LEFT hand in her LEFT pocket on picture LEFT, umbrella
in her RIGHT hand (from behind); the dry patch under her umbrella natural (no circle, no ring of drops); light wind
from picture LEFT to RIGHT (her hair and hem, leaves); no falling rain streaks; no tear before S1-08da (rain drips must
not run from his eyes); her face never visible; gold eye on picture LEFT; the far wides S1-00w and S1-06w drawn from
S0-street. Pairs in SECTIONS-v2.md "Pairs that must match": draw the first, then EDIT it for the second.
Feature-only panels (same shot, only eyes, mouth or hand change) are edits of the first panel of that cut.

Check each picture at full size before it counts (hands and sides, eyes, tears, her face hidden, wind, outfit);
fix once with a fresh job if wrong. Report progress with `node studio/cli.mjs agent projects/thoda-waqt-hi/board
drawer-s1 "<doing>"`. Reply with one line when all 34 have landed.
