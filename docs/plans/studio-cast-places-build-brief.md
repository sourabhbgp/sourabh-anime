# Build brief: Studio characters and places, gate, one project, drawer

You are the builder. Worktree `~/Desktop/sourabh-anime-studio`, branch `tool/studio`. NEVER touch
`~/Desktop/sourabh-anime` (Sourabh's live Studio on port 4747). Test on fixtures only, port 4848 or other free ports.

Read: `docs/plans/studio-cast-places-brief.md` (what he asked, parts A to F), `docs/plans/studio-cast-places-ux.md`
(the design: build exactly this, in its section 10 order), `studio/README.md`, `studio/CONTRACT.md`,
`docs/plans/studio-ux.md`. Load the `ui-testing` skill before any browser check (never disturb his screen).

- Run `studio/tools/test-*.mjs` first and note what passes. Fixture pictures are git-ignored: if missing, regenerate
  with `studio/tools/make-fixtures.mjs`. Real ref pictures to use in a new fixture: `docs/plans/cast-places/*.png`.
- Build in the order of the UX spec section 10. Keep changes small and in the existing style.
- Done = everything in the brief's "Done means" and the UX spec's section 10 checks: all tests pass (say which tests
  changed and why), new tests for refs layout, gate, `wait` refs_approved, `codex_image.py` exit 4, one project in
  `/api/boards`; screenshots at 1280 and 1440, drawer open and closed, dark and light, Review on a ref, saved in
  `docs/plans/cast-places/shots/` and LOOKED AT by you (no grey bands, faces readable, scenes as before).
- Update `studio/README.md`, `studio/CONTRACT.md` and `.claude/skills/studio/SKILL.md` (step 0: refs cut, gate,
  exit code 4, `cli.mjs open`, no Add board). Add `.wait-state` to `.gitignore`.
- No em-dashes anywhere. Commit on `tool/studio` (several commits fine). Do not push, do not merge.
- Write `docs/plans/cast-places/BUILD-REPORT.md` (what was built, test results, screenshot list, anything left) and
  reply with one line pointing to it.
