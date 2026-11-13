# Scene 1 wave 1: the production pipeline, what it cost, where the waste is

Written by the orchestrator (Opus 5.5), 2026-11-13, after `render/s1-wave1.mp4` (0 to 73.5 s, 22 night cuts + the S1-06
pilot, full sound). Sourabh's rating: about 7.5 to 8. Goal of this review: same or better quality for fewer tokens.

## 1. The steps, in order

| # | Step | Who | Skills / tools | Output |
|---|---|---|---|---|
| 0 | Story, director plan, greyscale e-konte board (104 panels), animatic + sound v2 (earlier sessions) | orchestrator + workers | rough-board, reel-direction, reel-expression, reel-art, continuity process | `board/`, `director/EKONTE-S1.md`, `render/s1-ek-animatic-v2-sound.mp4` |
| 1 | Taste review of the animatic | 1 worker (fable) | reel `review-prompts.md` | `board/reviews/taste-v1.md` |
| 2 | Look test: same 3 shots in 2 styles; Sourabh picked "cel characters on painted backgrounds" | orchestrator, Codex | reel-art | `prod/look/` (6 images) |
| 3 | Colour Amma model sheet, approved | orchestrator, Codex | reel-art | `prod/look/AMMA-colour-sheet.png` (1 image) |
| 4 | Production plan: locked timeline (41 shots, 132.2 s), method per cut (CAM, LAYERS, FACE, KEY, GIF), 27 set masters, image budget, sound changes | 1 director worker | reel-direction, memories | `director/PRODUCTION-S1.md` |
| 5 | Three pilots through the whole pipeline (night wide S1-06, title wide S1-42, face cut S1-38+40); each fixed after an independent check; all approved | 3 builder workers + 1 checker | reel-art, reel-expression, new `continuity-check` skill, HyperFrames, Real-ESRGAN, align_patch | `render/pilot-*.mp4`, `prod/pilots/*/NOTES.md` |
| 6 | Floor-plan master WIDE-N, approved | orchestrator, Codex | | `prod/masters/WIDE-N.png` |
| 7 | 23 set masters in 2 parallel waves (orchestrator-written prompt script) | orchestrator, Codex | `make_waveA.py` | `prod/masters/` |
| 8 | Master check: 19 of 23 failed; 3 fix rounds by a fixer worker; approved | 1 checker + 1 fixer | continuity-check | `check-masters.md`, `FIX-r1.md` |
| 9 | Sound mix v3 on the locked timeline | 1 sound worker | reel-sound, sound-ambience, sound-mix, sound-sfx-comedy | `media/sound/s1/s1-mix-v3.wav` |
| 10 | Wave 1: 3 builder workers (G1 verandah row 7 cuts, G2 door 8 cuts, G3 close and lane 7 cuts), each: character states as in-place edits on the masters, in-between sheets, mattes, comp per cut, render | 3 builders | reel-art, reel-expression, continuity-check, HyperFrames | `render/cuts/*.mp4` |
| 11 | Independent check per group, fix rounds: G1 4 rounds, G2 2 rounds, G3 1 round | 1 checker | continuity-check | `prod/cuts/check-G*.md` |
| 12 | Assembly on the locked timeline + sound, start-frame and hit check | 1 assembler worker (script), then re-run by orchestrator | reel-qa | `render/s1-wave1.mp4`, `video/s1-prod/assemble.py` |

## 2. What it cost (from the session logs)

**Time:** 01:40 to about 13:45 IST, with about 5 hours of laptop sleep in between: about 7 hours of active work.

**Codex images: 321** (about 10% of the weekly limit): look 7, pilots 62, masters 56 (23 first draws + 33 fixes),
wave 1 cuts 196. For 26 shots on screen (22 cuts + S1-06 + the 3 earlier pilot shots are separate).

**Claude tokens** (14 worker sessions + the orchestrator, from 01:40):

| Who | Output tokens | Cache read | Cache write |
|---|---|---|---|
| 3 wave-1 builders | 1.75 M | 351 M | 9.2 M |
| Wave checker (all wave 1 checks) | 0.36 M | 128 M | 7.1 M |
| 3 pilots (incl. fix rounds) | 1.26 M | 210 M | 3.6 M |
| Master fixer + master checker | 0.51 M | 59 M | 2.4 M |
| Director, sound, taste, assembler, others | 0.66 M | 83 M | 3.2 M |
| Orchestrator (this session) | 0.28 M | 148 M | 1.0 M |
| **Total** | **about 4.8 M** | **about 980 M** | **about 26 M** |

Cache reads dominate: every turn of a long-lived agent re-reads its whole context. A builder at 450k context that
takes 300 turns reads about 100 M tokens.

## 3. Where the tokens and images went (my own analysis)

1. **Rework, not first-pass work, is the biggest cost.** First check results: pilots 12 errors; masters 19 of 23
   failed; G1 4 of 7 failed (then 3, 2, 1 new fails over 4 rounds); G2 5 of 8 (then 2); G3 3 of 7. Every fix round runs
   inside an agent that already carries 300k to 470k tokens of context, so each round is expensive.
2. **Most fails were machine-detectable.** Body not registered on one drawing (head centre jumping 60 to 150 px), plate
   size jumping, matte edges, holes, half-transparent feet, plate not pixel-identical, mask cutting into the plate. A
   script can measure all of these (centroid drift, edge seams, diff outside the mask). We paid an LLM to look at
   frames at 3 to 8x to find them, then another LLM round to fix them.
3. **My prompts caused most master fails** (attaching the whole-house WIDE-N to close-ups; board panels carrying old
   prop states; no single morning lota rule). Prevention in the prompt script is cheaper than any check.
4. **The method that worked was found late.** Composing a figure from separate parts (arms, plates) failed repeatedly;
   the whole-figure in-place edit from ONE base drawing is what passed. Builders re-discovered this per group.
5. **Each builder wrote its own tooling.** Three groups wrote three sets of matte, register, comp and frame-check code
   (`g3tools.py`, `framecheck.py`, per-cut `build.py`), re-reading the pilots' code first. One shared library would be
   written once.
6. **Agents read big images at full size many times** (self-checks, crops at 3 to 8x, contact sheets), and each image
   read sits in context for the rest of the session.
7. **Long sessions with no reset.** Builders reached 450k+ context; fix rounds were sent into those sessions.
8. **Orchestration overhead:** watcher scripts, status messages and re-prompts in my own session (148 M cache reads).

## 4. Ideas I would test (before the independent review)

- One shared `prod/lib/` (matte, register, paste, comp, render, framecheck) written once from the pilots, used by all.
- A machine pre-check script run by every builder before it says done (registration drift, seams, plate diff,
  transparency holes); the LLM checker then only judges what a script cannot (person, state, story).
- Whole-figure edits from one base drawing as THE default method (no composed body parts).
- Fresh, small sessions for fix rounds: a fixer gets only the failed rows and the cut's files, not a 450k context.
- Prompt script with state and "not in picture" lines per camera (done for masters after the fails) for every image.
- Fewer, smaller image reads: downscaled strips for overview, full size only on flagged regions.

## Correction (after the independent review)
My token table double-counted: the logs repeat one message's usage on every content block. Counted once per message:
about 374 M cache read, 9.9 M cache write, 1.62 M output (the shares hold). See `PIPELINE-REVIEW-independent.md`.
