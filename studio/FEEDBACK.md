# Studio feedback log

Sourabh's notes on Studio from real projects, collected while he works (2026-11-15: "collect all the feedback in
parallel, we improve it later, maybe in a separate workspace"). Do NOT change Studio mid-project for these unless
something blocks the work; log them here and fix them later on a `tool/studio-*` branch.

One line each: date, project, what he said (his words where possible), what it would take. Newest at the bottom.

| Date | Project | Feedback | Idea for the fix |
|---|---|---|---|
| 2026-11-15 | (build) | Overview map (`M`) not built; build only if he scrolls to find rejects on a real board | spec in docs/plans/studio-ux.md section 7 |
| 2026-11-15 | thoda-waqt-hi | "Before scenes we have to finalize the character and the environment... this is missing from the pipeline"; wide character sheets squeezed into 9:16 tiles ("the character should be in a bigger, better frame") | Building now: docs/plans/studio-cast-places-brief.md |
| 2026-11-15 | thoda-waqt-hi | "When I'm working on one project, why am I seeing the other board, other sample boards? Remove all that." | Building now (part C); hot fix: boards.json trimmed to the one project |
| 2026-11-16 | thoda-waqt-hi | "Add a navigation drawer on the left side, closable, similar to the Sourabh community project... navigation between scenes, drafts, sound... later we will use this to run all the pipeline"; both themes | Building now (brief part E) |
| 2026-11-16 | thoda-waqt-hi | "What is this add board and previous project shown here?" (Add board dialog offered the reel 8 board) | Building now (brief part F): no Add board or switcher in his page |
| 2026-11-16 | thoda-waqt-hi | Drawer: "section and sub section is not clearly defined" (Boards group, then "Scenes" and its rows look the same level; screenshot with the options board open) | Done on tool/studio: uppercase headings, one row style, tree guide lines with chevrons, open board with a bar, short board names (ux spec 12) |
| 2026-11-16 | thoda-waqt-hi | "Remove all the images which are not selected": deleting option pictures left 43 "unplaced" ghosts in Studio (rebuilt from events.jsonl) | Studio should drop frames whose file is gone and have a "delete unpicked" action for option boards |
- 2026-11-16, Thoda Waqt: 'there are lots of things to approve on the dashboards, I get confused' (3 boards, old options and discarded sequences still counted as to review). Fix idea: one 'Needs you now' view across all boards of the project, listing only the current round; discarded/option cuts auto-hidden once a pick is made.
- 2026-11-26, chhota-sourabh: "When I open the studio I am seeing like hundreds of images in different sheets, so I am little confused." Old option boards stayed visible after a pick, and deleted board folders stayed in Studio until a server restart. Fix idea: archive/hide superseded boards in one click; drop boards whose folder is gone without a restart.
- 2026-11-26, chhota-sourabh: he said "approved all three" (character board) but events.jsonl has no verdict events; likely approved in a stale tab after the server restart. Fix idea: a tab whose server restarted should reload or warn before accepting keys.
- 2026-11-27, ep02 barber: "I can't judge image in isolation": he approved the refs in chat as 'mostly right' (only note: brush too large) without clicking in Studio. Fix idea: show each ref next to one rough frame of the scene that uses it (context), so a ref can be judged in place.
- 2026-11-27, ep02 barber: "In the studio we have sequence also, and frames also. What should we look in the studio?" Planning sheets (SEQ) shown beside refs and frames confused him. Fix idea: a separate 'Planning' section, hidden by default, or never put sequence sheets in a review board.
