# Brief: a continuity process for our storyboard image generation

You are an independent advisor (film production and AI image pipelines). Text only: do not generate images, do not
edit any file except your output. Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`.

## The problem (Sourabh)
We draw the Scene 1 e-konte (104 rough anime panels in 4x2 and 2x2 grids) with Codex/ChatGPT image generation
(`scripts/codex_image.py`). Sourabh keeps catching continuity and logic errors by eye:
- S1-01 P3 and S1-02 P1 to P3: Amma carries the two plates OUT past the post, away from the mats, toward camera; the
  mats are beside her door, so she "goes nowhere".
- S1-18 P3: the night look-back shows his plate already EMPTY (gives away the morning reveal).
- The first S1-03 grid (per-panel prompts): plates appeared and vanished panel to panel; fixed by describing the
  action as ONE continuous sequence and letting ChatGPT split it.
- Earlier rounds: a plate far out in the yard; neighbour houses where there should be none; Amma's face drifting from
  her master; wrong roof.
He asks: how do we make sure errors are caught, and better, how do we stop the wrong image being made in the first
place (a QA after generation means paying for the image twice)? Should we add a QA agent? What is the process?

## Read
`director/EKONTE-S1.md`, `board/konte.json`, `board/CHANGES.md`, `director/PLACE-ISOLATION.md`,
`board/reviews/expressions-s1.md`, `.claude/skills/reel-art/SKILL.md`, `.claude/skills/rough-board/SKILL.md`,
`.claude/skills/reel-qa/SKILL.md` (render QA), and look at `board/frames-ek/` and `board/chatgpt/` images, especially
the flagged panels. Note our constraints: Sourabh approves images himself (no heavy review agents redrawing tiny
details: "needed 10 images, you will create 50"); images cost weekly Codex quota; the Mac has 16 GB; the Anthropic API
credit for automated image review is used up until 2026-12-01 (Claude agents can still look at images themselves).

## Answer (write `director/CONTINUITY-PROCESS.md`, under 120 lines, plain English, no em-dashes)
1. Root causes of each error type above (what in the prompt or method allowed it).
2. PREVENTION before generating (ranked by value per effort): e.g. a fixed set map / blocking image attached to every
   prompt; a per-cut continuity ledger (where she is, what each plate holds, door state, light) written into each
   prompt; one-sequence prompts; chaining the previous approved panel; fewer people/props per panel; a pre-flight text
   check of each prompt against the ledger by an agent before any image is made. Say which you would adopt.
3. CATCHING after generating, cheaply: what a checker should test (a short fixed checklist per panel from the ledger),
   who does it (the drawing agent itself, a separate checker agent, Codex), and how to redraw only the failed panel
   (edit of the single panel vs a new grid).
4. The process you recommend, step by step, with roles (orchestrator, drawer, checker), and what Sourabh still sees.
5. Concretely for the 104-panel Scene 1 board now in progress: what to do next.
When done, print one line: DONE director/CONTINUITY-PROCESS.md
