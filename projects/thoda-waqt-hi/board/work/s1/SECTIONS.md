# Scene 1 section sequences (Codex chats)

Round 3 (2026-11-16): revised cameras and inserts (konte), faces per FACES-S1 UPDATE (he holds it in, one small tear
at S1-04eb, quiet crying only in P5). Jobs: `jobs-sections-r3.json` (+ `jobs-p3-fix.json`). Output board:
`projects/thoda-waqt-hi/lead-options/frames/`. One chat per section; resume it when its panels are redrawn full size.

| Section | Frames | Size | Codex session |
|---|---|---|---|
| P1 | S1-01, S1-01i1a, S1-01i1b, S1-02a, S1-02b | 2172x724 | 01a1e0ed-51d8-7f02-bd38-f21edacfb6d5 |
| P2 | S1-03a, S1-03b, S1-03i1, S1-03c, S1-03d, S1-03i2 | 1024x1536 | 01a1e0ed-51d8-79b2-bdf0-131ba9806d8e |
| P3 | S1-04a, S1-04ea, S1-04eb | 1672x941 | 01a1e0f0-2c03-7e80-a2c4-f47b76922ff2 (fix chat; first try 01a1e0ed-51d8-7bb0-930f-b58d50b38eb0) |
| P4 | S1-05a, S1-05b, S1-05i1, S1-05ra, S1-05rb, S1-06a, S1-06b | 1024x1536 | 01a1e0ed-51d8-7141-a4da-0e84cd77e605 |
| P5 | S1-07a, S1-07b, S1-07i1, S1-07h, S1-08a, S1-08i1a, S1-08i1b, S1-08i2, S1-08b | 1024x1536 | 01a1e0ed-51d8-7601-8af8-514ddc91b99a |

## Drawer notes (self-check at full size)
- All: gold eye picture-left, her face never visible, no falling rain streaks, no text, five fingers.
- P3 first try FAILED: water streaks ran from under both eyes in S1-04ea (read as crying before the one tear) and the
  brows sat low and knitted (read intense). Fixed once with a fresh job: clear skin under the eyes, sad lifted brows.
- P1 S1-01: he is drawn full figure, not knees up; the low angle is mild.
- P2: rain streaks on his cheeks are many; mouths in S1-03b and S1-03c show a little teeth.
- P3 S1-04a: a rain drip runs near the gold eye (may read as a tear at full size).
- P4 S1-05b: the canopy covers her head but not her shoulders (no face visible).
- Codex ignored the asked aspect on P1, P2, P4, P5; panel order and count are right.

# Version 2 (2026-11-16): SEQ2-P1..P5 (konte-S1-v2.json, SECTIONS-v2.md)

Jobs and helper in `work/s1/v2/` (`gen.py` builds each prompt from the konte-S1-v2 notes; `v1ref-P*.png` are strips of
only the v1 panels that keep their camera, so no v1 tear or streak is ever attached).

| Section | Frames | Codex session |
|---|---|---|
| P1 | S1-00w, S1-01, S1-01f, S1-02a, S1-02b, S1-02c | 01a1e115-f9d8-7952-9d9d-a4b514d544c7 (S1-01 panel: 01a1e118-460c-7960-abb6-629591319ece) |
| P2 | S1-03c, S1-03d, S1-01f, S1-03fb, S1-03ha, S1-03hb | 01a1e10e-c465-7dd3-bae7-1ef54e4a058b |
| P3 | S1-04sa, S1-04sb, S1-04sc, S1-04ea, S1-04en | 01a1e10c-c484-7b53-a892-a60ae028ea56 |
| P4 | S1-05ta, S1-05tb, S1-05ja, S1-05jb, S1-05pa, S1-05pb, S1-05pc, S1-06a, S1-06b, S1-06w | 01a1e11a-024b-79a3-8ae8-a5d7c54ec6f4 |
| P5 | S1-07a, S1-07b, S1-07i1, S1-07t, S1-08da, S1-08db, S1-08dc, S1-08b | 01a1e11c-f355-7643-aa87-231b349fa1fa |

Drawer notes:
- P1 redone with Sourabh's fixes, the far wide S1-00w and wind. Its first redo drew falling rain lines (fixed with a
  fresh job). S1-01 still put her pocket hand on the right (second fail): the S1-01 panel was redrawn alone with a
  cleaner pose (left arm hangs down her picture-left side, hand in the front pocket, hidden; only the umbrella hand
  shows) and placed into the strip.
- P2: first draw had water lines from under the gold eye in S1-03c/d (read as tears; the v1 strip fed them). Fresh job
  without the v1 strip, then a local clean of one remaining thin line under the gold eye in both panels.
  P2 and P3 were drawn BEFORE the wind and dry-patch notes: no wind in them, and S1-01f/S1-03fb in P2 still show the
  old perfect dry circle with a ring of drops. Redo P2 if those must match.
- P4 redone with S1-06w (far frame, him alone) and wind. S1-06b: eyes closed more than lowered.
- P5: S1-07t is the same high camera idea as S1-05ta but the angle runs more along the lane (not a pixel match).
- Wind is light in all redone sections; at sequence size it shows mostly in her hair and skirt.
