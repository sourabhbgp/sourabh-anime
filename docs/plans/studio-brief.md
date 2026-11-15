# Brief: plan the Studio (live pipeline UI), step 1 = storyboard

You are the planner. Write a plan only, no code. Output: `docs/plans/studio-plan.md` (this repo, branch `tool/studio`,
already checked out). Keep it readable in 10 minutes; put UI mockups as ASCII in it.

## What Sourabh wants (his words, condensed)

A local web app (localhost) where he watches the video pipeline work live and reacts mid-way, instead of waiting for a
whole batch and finding it wrong at the end. Many agents work at once (Claude sessions in terminal panes, ChatGPT image
jobs, scripts); each drops results on disk. Over time the app shows every pipeline step; NOW only step 1:

**Step 1, storyboard frames.** Script and direction are already done when this step starts. Agents generate the board
frames. In the app:
- The board is shown as a proper Japanese e-konte (storyboard sheet): rows per cut, several panels per cut, cut id,
  seconds, picture/action text, dialogue, sound. Big pictures (about 420 px wide or more; he rejected small ones).
- **Hot updates:** when any agent adds or replaces a frame, it appears in place within a second or two. No page
  reload, no flicker, no scroll jump. (Today's pages, e.g. `projects/film-02-mummy-birthday/copy/live/`, poll and re-render
  everything, and older ones reload the whole page: it flickers. That is the pain.)
- **Review per frame:** Approve, or Reject with a reason (the reason goes back to the agent that fixes it). A frame
  redrawn after a reject needs his approval again.
- **Filters:** "Needs my approval" (new or redrawn and not yet judged), Approved, Rejected (waiting for redraw), All.
  Counts on each. Example: 50 frames come in, he rejects 5; when the 5 are redrawn, the filter shows just those 5.
- **Multi-select:** select many frames (click, shift-click range, select all in view) and approve all at once; bulk
  reject with one shared reason too. Keyboard shortcuts for speed.
- Clean, calm UI. Most days 90% of projects use the storyboard step; if one does not, he will say.
- Step 1 is done when every frame is approved; then step 2 (later, not planned now) starts.
- Several projects (one reel or film each): a project switcher.

## Reference to read

- UI look to reuse: `~/Desktop/sourabh-community/` (read `web/README.md`, `web/src/` structure, `package.json`):
  Vite + React 19 + Tailwind v4 + shadcn/ui (radix) + Geist + lucide + sonner. He calls that UI very clean. Reuse
  its stack, tokens and component style; do not import from that repo at runtime (separate project), copy what you need.
- The live page that worked best so far: `projects/film-02-mummy-birthday/copy/live/live.py` + `index.html`
  (approve/reject per frame, "needs your approval" filter, verdicts written as files the fixer agent reads).
- Board data today: `.claude/skills/rough-board/SKILL.md` (cuts.json, ids S1-01, frames/<id>.png, sources.json,
  CHANGES.md), `.claude/skills/rough-board/scripts/ekonte.py` (current e-konte page), an example
  `projects/everyday-ai-totli-zabaan-hi/board/konte.json`.
- Repo rules: `CLAUDE.md` (no em-dashes in any UI text; free/open-source tools; local only, nothing posts).
- Memory notes on the live page (paths under `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime/memory/`):
  `live-work-page.md`, `ekonte-only.md`, `board-density-ekonte.md`, `one-result-at-a-time.md`.

## Constraints

- Mac with 16 GB RAM that hangs under heavy parallel jobs: the server and watcher must be light (fs events, not scanning
  thousands of files every second; no heavy DB server). SQLite or plain JSON files are both fine; argue for one.
- Agents are not web clients. The contract for agents must be dead simple: write a file to a folder (and optionally a
  small JSON line), read his verdicts from files. Define that contract exactly (paths, file names, JSON shapes), so any
  agent brief can say "follow the studio contract". Versioning: a redraw must not lose the old image or the reject
  reason (history per frame).
- Heavy media stays out of git (it goes to the HF dataset later); the app code and the contract live in git.
- Where in the repo the app lives (suggest e.g. `studio/`), how it is started (one command), port.

## The plan must cover

1. Architecture: server (Node/Express like sourabh-community, or other: decide), file watcher, push channel
   (SSE vs WebSocket: decide), how the client patches one frame without re-rendering the board, image caching
   and cache-busting on redraw (versioned URLs, thumbnails?).
2. Data model: project, step, cut, panel/frame, version, verdict (status machine: new -> needs approval ->
   approved | rejected -> redrawn -> needs approval ...), reasons, who/when.
3. Agent contract (exact).
4. UI: layout (project switcher, step rail showing step 1 active and later steps greyed), the e-konte board, the
   review controls, filters with counts, multi-select + bulk actions, a frame detail view (big image, version
   history side by side, reasons), a STATUS line of what agents are doing now, keyboard shortcuts. ASCII mockups.
5. Build order in small phases, each something he can see and judge (phase 1 = read-only live board?). Each phase
   with a check that proves it works (no flicker when 20 frames land in a burst; filter counts right; bulk approve).
6. Risks and what you would NOT build now.

Push back where the request is weak or risky; say what you would do instead. Decide routine calls yourself and state
the assumption. When done, end with one line: `PLAN DONE: docs/plans/studio-plan.md`.
