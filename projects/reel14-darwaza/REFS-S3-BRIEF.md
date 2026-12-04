# Reel 14 Darwaza: scene 3 characters and places (Studio refs), lean

Never call the advisor. Time box: 40 minutes. Sourabh: "don't over-engineer". One image per ref, at most one fix,
look once at full size, then into Studio. No review agents. Another agent (s2frames) is drawing scene 2 on the same
board at the same time: only ADD your refs to the S0-REF cut in `board/konte.json` (re-read it right before writing,
change nothing else).

Load: `studio`, `reel-art`, `continuity-check`, `reel-expression` (Mummy 48's face). Follow `studio/CONTRACT.md`.
Read `director/CAST-PLACES.md` (rows Mummy 48, Beta 25, door from inside, porch, lane master) and `REFS-S2-BRIEF.md`
(how scene 2's refs were made). Thoda Waqt media is on HF if a source is missing locally
(`.venv-voice/bin/python scripts/media.py pull <project>` or single files; read scripts/media.py).

## Scene 3 in one line
Morning, about 18 years after scene 2. Beta (25) leaves for abroad: trolley bag over the doorstep, a cab honking in
the lane; Mummy (48) at the door opens her arms for a hug he has no time for; he waves from the cab window; she looks
at the bell switch and smiles.

## Refs to add (all `"scenes": ["S3"]`)
1. `S0-mummy48`: EDIT of `projects/thoda-waqt-hi/board/frames/S0-mother.png` (40 to 45): aged to 48: a few grey
   strands at the temples, the same face, a plain home cotton saree. Check side by side with S0-mummy30 and
   S0-mummy68 that she is the SAME woman between them.
2. `S0-beta25-travel`: our LEAD, never restyled (memory: his approved look wins). Source
   `projects/thoda-waqt-hi/board/frames/S0-lead-jacket.png` (approved lead in a jacket) + `S0-lead.png`; gold/yellow
   eye on his right eye (picture left), same hair and face. Travel day: the same jacket, dark jeans, sneakers, a
   backpack strap, a medium trolley bag beside him. Costume edit only, face and hair untouched.
3. `S0-door-inside-day`: STATE EDIT of the approved `S0-door-inside-young` (same camera): morning, about 18 years on
   (paint a little older, not shabby), door OPEN, a white cab waiting in the lane outside (no logo, no number plate
   text), the doorstep clear.
4. `S0-porch-day`: STATE EDIT of the approved `S0-porch-young` (same camera): morning, 18 years on, the bell switch
   on the right jamb a little yellowed, door open, plants still alive, gate open, the cab's back visible in the lane
   if the frame allows.
5. `S0-lane-cab`: STATE EDIT of `projects/thoda-waqt-hi/board/frames/S0-street.png` (row of linked houses, ours on
   the left; NOT S0-house-dusk): morning, a white cab parked in front of our gate, rear door open.

Images via `scripts/codex_image.py` (jobs carry "board" and "out" = the slot). Then
`node studio/cli.mjs open projects/reel14-darwaza/board`. Reply in the pane: the 5 ids, one line each (what you
did, any doubt). Do not draw scene frames.
