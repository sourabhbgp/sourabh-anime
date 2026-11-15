# Studio: characters and places first, one project only (brief, 2026-11-16)

Worktree `~/Desktop/sourabh-anime-studio`, branch `tool/studio`. Never touch `~/Desktop/sourabh-anime` (Sourabh's live
Studio runs there on port 4747 for the reel `projects/thoda-waqt-hi`). Test on fixtures only, on another port
(`STUDIO_PORT`, e.g. 4848). Read first: `studio/README.md`, `studio/CONTRACT.md`, `docs/plans/studio-ux.md`,
`docs/plans/studio-plan.md`, `.claude/skills/studio/SKILL.md`, and the `ui-testing` skill for any browser check.

## What Sourabh said (2026-11-15, first real project on Studio)

1. "Before moving forward with the story and scenes, we have to confirm the character and environment... finalize the
   character, finalize the environment, then only we move. This is missing from the pipeline." Per scene: before a
   scene's frames are drawn, every character and place that scene uses is approved.
2. "How we are showing the character is also off": character sheets are wide (16:9, 1672x941) but Studio squeezed
   them into the board's 9:16 tile, so they show as a thin strip with empty grey above and below, faces unreadable.
   "The scenes are fine in this frame (9:16, short video), but the character should be in a bigger, better frame...
   the character is something different."
3. "When I'm working on one project, why am I seeing the other board, other sample boards? Remove all that. If I'm
   working on one project, only that project's information should be visible in Studio." (The board switcher showed
   "Other boards: Reel 8 ..." and test fixtures.)
4. He wants the UI/UX to be good; a Fable designer may design it.

Example pictures (the real Scene 1 refs) in `docs/plans/cast-places/`: `S0-lead-wet.png` and `S0-girl-back.png`
(character sheets, 1672x941), `S0-gate.png` (place master, 941x1672).

## What to build (scope; do not add more)

A. **Characters and places step** in the board, shown first, before the scenes.
   - konte.json today has a cut `S0-REF` with three panels. Make refs ordinary slots so approve, reject, Send,
     rejects.json, versions and `wait` keep working unchanged. Suggested data: a cut with `"refs": true` (or a
     top-level `refs` list) where each panel has `name` ("Him, soaked"), `kind` (`character` | `place`), optional
     `scenes` (["S1", "S2"]) and optional `aspect`. Frame ids stay as they are (S0-lead-wet etc.: v2 history exists).
   - The page shows a "Characters and places" section first (not "Scene 0"), grouped Characters / Places, each
     picture LARGE in its own real shape, labelled by name and the scenes that use it. Faces on a wide sheet must be
     readable at his window (about 1200 to 1400 px wide) without pressing Space.
   - Real shape comes from the PNG's pixel size at ingest; the declared aspect is only the empty-slot placeholder.
     Today one board aspect drives `layoutBoard` and `Slot` (`BoardCtx`): refs need a per-slot aspect. Board-mode
     thumbnails (`server/derive.js` sizes) must be sharp at the large size. Review mode (Enter) sizes a ref by its
     own aspect. Keys, focus moves (J/K, arrows), Go to cut, filters and selection reach ref frames too.
B. **The gate.** A scene's frames are locked until the refs it uses are approved.
   - A ref with `scenes` gates only those scenes; a ref without `scenes` gates every scene. A board with no refs
     behaves exactly as today.
   - The page shows a gated scene as waiting ("Waits for: Him soaked, The gate"), clearly secondary, until open.
   - `node studio/cli.mjs wait` reports a new event when a scene's refs are all approved
     (`{"event":"refs_approved","scenes":["S1"]}`), recorded in `.wait-state` like the others; `status` shows refs.
   - `scripts/codex_image.py --board` refuses jobs whose slot belongs to a gated scene, with its own exit code
     (documented), unless `--force`.
C. **One project in view.** Studio shows only the boards of the project being worked on. No "Other boards" list, no
   fixtures, no sample boards in his switcher. Decide the simplest clean rule (for example: the switcher lists only
   boards under the same `projects/<project>/` as the open board; adding a board from another project switches the
   project; fixtures only with an explicit test flag/env). Tests still run on fixtures.
D. Add `.wait-state` to `.gitignore` (it got committed on the reel branch).

## Done means
- `studio/tools/test-*.mjs` pass before and after (fix or update tests that the new behaviour changes, say which).
- New fixture board mixing two 16:9 character sheets, one 9:16 place, and two scenes (one gated by a ref with
  `scenes`, one by a ref without): tests for layout, gate, wait event, codex_image refusal.
- Screenshots at 1280 and 1440 px wide of the board view and Review on a ref, saved in `docs/plans/cast-places/shots/`
  and looked at: no empty grey bands, faces readable, scenes look as before.
- `studio/README.md`, `studio/CONTRACT.md` updated (konte.json ref fields, gate, wait event, codex_image exit code).
- No em-dashes anywhere. Commit on `tool/studio` with a clear message; do not merge, do not push.

## E. Left navigation drawer (Sourabh, 2026-11-16, added while designing)

"Add a navigation drawer on the left side, closable, similar to the Sourabh community project. We will keep adding
more things: navigation between scenes, drafts, sound... a better snapshot of the whole project. Later we will use
this to run the whole pipeline. Both black and white themes."
- Reference: `~/Desktop/sourabh-community/web` (shadcn `web/src/components/ui/sidebar.jsx`, used in
  `web/src/App.jsx`; look at how it opens/closes, its sections, both themes). Studio already has shadcn
  (`studio/components.json`) and a dark default with a light choice (`studio/web/src/lib/theme.js`).
- Now: the project name at the top; "Characters and places" (with counts and a done mark when all approved); each
  scene (counts to review / approved, a lock when gated); click jumps there. Collapsible (keyboard shortcut too),
  state remembered. Both themes look right.
- Later items (sound, drafts, renders, pipeline steps) get added when they exist; design the structure so they fit
  (project steps as groups), but do not show empty placeholder items now.

## F. No "Add board" in his page (Sourabh, 2026-11-16)

He opened the board menu's "Add board" and saw `projects/everyday-ai-totli-zabaan-hi/board` (reel 8) offered:
"what is this add board and previous project shown here?" Remove "Add board" and the board switcher from his page.
Boards and the project are set by the orchestrator (`POST /api/boards`, `cli.mjs`, or a start flag/env naming the
project); the page shows only that project. The left drawer replaces the switcher.
