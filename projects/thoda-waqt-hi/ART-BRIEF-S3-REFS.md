# Art brief: Scene 3 characters and places (the 7 ref slots), Sourabh approved the plan 2026-11-16

Worker (art). Never call the advisor. Do not commit. Follow `studio/CONTRACT.md`; load `studio`, `reel-art`,
`reel-expression`, `continuity-check`. Images via `scripts/codex_image.py --board` (FRESH chat per ref).

- The 7 slots are in `board/konte.json`, refs cut `S0-REF`, `"scenes": ["S3"]`: S0-lead-days, S0-friends, S0-stall,
  S0-stall-view, S0-bedroom-afternoon, S0-bedroom-night, S0-props-s3. Each slot's `note` is the full brief (written by
  the director, `board/S3-PLAN.md`, `DETAILS.md` "Scene 3", `S3-CAMERAS.md`). Draw exactly what the note says.
- Style: one style with the approved Scene 1 and 2 frames and refs (rich illustrated anime, natural colours,
  characters and places in the same style). The lead's face = `refs/lead-s2-master.png`, build =
  `brand/characters/lead/body.png`; never mirror him (eye colours). Adults look adult. No text, names or numbers
  anywhere (the phone screen is our own design).
- Order: S0-lead-days and S0-friends first, then S0-stall, then S0-stall-view (an edit/view of the APPROVED-or-latest
  stall master, the map), then the two bedroom edits, then the props. Put each into its slot as soon as it passes your
  full-size check (faces, hands, finger counts, sizes against him, nothing invented against the note) so Sourabh can
  review while you work. If he rejects one (`node studio/cli.mjs rejects projects/thoda-waqt-hi/board`), fix it next
  in a fresh chat. Report to the orchestrator in 3 lines when all 7 are in, then stop.
