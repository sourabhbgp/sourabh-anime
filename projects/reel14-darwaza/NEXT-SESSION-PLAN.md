# Darwaza (reel 14): plan for the next session (written 2026-12-09 ~00:40, session end at his call, context 85 %)

## Where it stands
- Latest finished cut: `~/Desktop/darwaza-r14g.mp4` (164.1 s). In it, vs r13: trolley reverted (0:19), shoe shot v2
  (0:13-0:18, superseded by v3), one contrast look for hook + scene 2 + S6 echo, scene 5 aged 55 > 62, the 0:48 chair
  shot redrawn (phone at ear, age 48, drawn hand moves), scene 9 line "Mummy, office mein hoon. Kaisi ho?" (tired,
  flat take r14v4-s09b-a), the 2:05 door-lean shot cut. Every step verified (`video/r14/SPLICE-*.md`).
- Being finished by agent `finish14` (herdr pane, BUILD-R14H-FINAL-BRIEF.md): waits for s10lost-a / s10lost-b (scene 10
  Mummy redrawn in the approved lost-mind look `S0-mummy68-lost`) and s8art (scene 8 shoe beat LIFT/POLISH/SET, 7.8 s,
  approved plan `director/R14-S8-PLAN.md`, prop `S0-schoolshoes-old` approved), then builds the candidate
  `~/Desktop/darwaza-r14h.mp4` with shoes v3 + scene 10 + scene 8 (+4.5 s). Report `video/r14/R14H-REPORT.md`.

## Step 1 next session
Check `finish14`'s report (head -10). Sourabh reviews r14h whole, plus the sheets he has NOT approved yet (built as a
candidate at his request): `board/reviews/r14-shoes-v3.png` (true size 1.6x), `r14-s10-lost-A.png`, `r14-s10-lost-B.png`,
`r14-s8-frames.png`. Post Studio verdicts for what he okays (curl, see memory chat-approvals-into-studio). Take ALL his
notes first.

## Step 2
His cut list: the reel grows with scene 8 (+4.5 s); he will pick cuts. An agent lists safe cuts (set-up, repeats, long
transitions; never emotional holds) with seconds each. Then the QA loop to 7.5 (QA-R13-* briefs, copy to R14).

## How to work (learned this session, all in memory `fix-only-the-shot`)
- r14g (or the last approved) is the MASTER; every fix = only its shot via `video/shot_splice.py` + `--verify`
  (0 frames/packets outside, audio equal or PCM proof). Never re-render the whole reel; never chain build overrides.
- A wrong drawing is redrawn FROM SCRATCH, never patched; a moved object is a whole-frame redraw.
- Measure scale (shoe child vs adult ~1.5x); check level/gravity; one steady tone per line (gate f0/loudness);
  never time-stretch a voice (cut words instead); dementia = lost mind shown in eyes/neglect/bump, never caricature.
