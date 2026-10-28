# YouTube intro opening: learnings

## 2026-10-28 (opening v3 to v7)
- Perspective: the nearer person is bigger. S1-02f drew Mummy's far head twice the size of his near head ("he is
  seeing mom on a theater screen"); I missed it checking only details. Check relative sizes on every depth shot.
- Confirm which frame a note means (his screenshot, the timecode) before redrawing: I redrew the approved eye
  reflection after misreading the note. Keep frames he liked; cut a broken redundant shot instead of redrawing it.
- Without fluid animation, transit shots read as "he stops every shot". Fix with film grammar: mid-step poses,
  camera travelling with him in one screen direction, cut on motion, 1 to 1.5 s holds, steps across cuts.
  It helps, but steps over static legs still read as standing (v7).
- Footsteps are mandatory whenever he walks; do not drop them for a QA "foot not visible" note.
- Head-only turns on a static body look like a ghost; the whole upper body turns (3 keys).
- Chained local region redraws for motion fail: the model snaps to stock angles, head size and hair drift, the
  body follows the head, old outlines leave ghosts and seams. ChatGPT draws a consistent multi-panel sequence
  in ONE image; use it as the keys when local fails.
- Hair breeze: peak 24 smeared the tips at 1:1; peak 10 is clean (hair-wind skill: breeze about 8).
- Live page: agents must save drafts into the project (art/wip/), not the scratchpad, or the page goes stale.
- loudnorm in dynamic mode changed step levels between rooms; use one static gain plus a true-peak limiter.
- QA rounds v3 7.0, v4 7.5, v6b 8.0 (all FAIL on continuity); every critical was continuity (old self's pose,
  chair, pot, ladle), so lock a state list for frozen props and people before drawing.
