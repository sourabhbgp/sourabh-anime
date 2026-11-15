# Brief: UX design for Studio (you are the designer, Fable)

Sourabh: "I need a better UX. Do not clutter it. Don't just copy, use your brain and make a better UX."
Write a design spec only, no code: `docs/plans/studio-ux.md`. A builder (Opus) implements it right after, so be exact
(layout, sizes, states, what is shown when, what is hidden until asked). Load the `frontend-design:frontend-design`
skill first.

## The job of the screen

Sourabh judges hundreds of storyboard frames (anime e-konte: a cut = 1 to 4 pictures showing the states of one
action, e.g. a dog barking in 4 states). He approves most, rejects a few with a reason, and must spot the ones that
need him. Agents redraw rejects; redrawn frames come back for approval. New frames land live while he works. His
eye must go to the pictures; everything else is quiet until needed. Speed by keyboard is the top priority
(`docs/plans/studio-keys.md`, keep that key map unless you have a clearly better one; say why).

## Read

- `docs/plans/studio-plan.md` (spec: states, filters, rounds, versions, detail view; sections 3 and 5)
- `docs/plans/studio-keys.md` (keys), `docs/plans/studio-ekonte-layout.md` (what the old e-konte showed, and the
  several-panels-per-cut need). The old e-konte page as a reference of CONTENT, not of look:
  `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/board/out/ekonte.html`, screenshot
  `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/3b185365-ea42-4983-b73b-88dff3649e8c/scratchpad/dt/shot.png`.
  Data: `git show film/01-do-thaliyan:projects/film-01-do-thaliyan/board/konte.json` (long camera/action/note texts:
  decide what shows by default and what folds away).
- The current Studio page: running at http://127.0.0.1:4748 (screenshot it headless per the `ui-testing` skill,
  never in his Chrome); `studio/fixtures/shots/look-intro-opening.png`. Look of the sister app to stay in family
  with: `~/Desktop/sourabh-community/web/src/index.css` and its components.

## Decide and specify

1. The page structure (what is always on screen, what appears only on selection or focus, what is behind a click).
   Cut the chrome: every line of text and every button must earn its place.
2. The cut card for 1 to 4 panels: how the states of one action read as a sequence; where the long texts go
   (default view vs expanded); the review state per panel without labels everywhere.
3. Focus, selection, verdict feedback: how he always knows where he is, what is selected, what he just did, without
   toasts piling up. How live arrivals show without moving anything.
4. The review flow: a "review mode" vs the "board view"? (e.g. a focused one-cut-at-a-time view for judging, the
   board for overview). Pick what is fastest for 100+ frames and say why.
5. Rejected and redrawn: how old vs new and the reason show.
6. Colour, type, density, dark or light (he works long sessions; pictures should pop), empty and loading states.
7. ASCII mockups of: the board, the review view, the reject box, the selection bar, a 4-panel cut.

Push back on anything in the plan or keys that adds clutter. No em-dashes, emojis or exclamation marks in UI text.
End with one line: `UX DONE: docs/plans/studio-ux.md`.
