# Brief: INDEPENDENT PIPELINE REVIEW, Scene 1 wave 1 (read-only, text only)

Repo `/Users/sourabh/Desktop/sourabh-anime`, project `projects/film-01-do-thaliyan/`. You change NO project file except
your report. No images generated. Do NOT call the advisor tool. Do NOT start agents. No em-dashes.

Sourabh (the creator) wants the same or BETTER quality for FEWER tokens (Claude tokens first, Codex images second).
"Faster" means less token, not more parallel agents. Quality may not drop. If nothing can be cut, say so.

Work in this order, so your view is your own:
1. Read the evidence first: `director/PRODUCTION-S1.md`, the briefs (`prod/pilots/BRIEF-pilot.md`,
   `prod/cuts/BRIEF-wave.md`, `prod/cuts/BRIEF-check-wave.md`, `prod/masters/BRIEF-fix.md`), the notes and checks
   (`prod/pilots/*/NOTES.md`, `prod/pilots/check-*.md`, `prod/masters/check-masters.md`, `prod/masters/FIX-r1.md`,
   `prod/cuts/G*-NOTES.md`, `prod/cuts/check-G*.md`), the code folders (`video/s1-prod/`, `prod/cuts/*.py`,
   `prod/pilots/*/*.py`), the skill `.claude/skills/continuity-check/SKILL.md`. Token use per session is in
   `~/.claude/projects/-Users-sourabh-Desktop-sourabh-anime-projects-film-01-do-thaliyan/*.jsonl` (assistant `usage`
   fields; sessions from 2026-11-12T20:10Z on). Image logs: `prod/**/codex-images.jsonl`.
2. Form your own diagnosis: where the tokens and images really went, what caused the rework, which steps are
   unnecessary, duplicated, or done by an LLM that a script could do, which steps protect quality and must stay.
3. Only then read the orchestrator's self-analysis `director/PIPELINE-S1-WAVE1.md`, and say where you agree, disagree
   or see something it missed.

Write `director/PIPELINE-REVIEW-independent.md` (under 1200 words): (a) your diagnosis with numbers; (b) a ranked list
of concrete changes for wave 2 (morning, 13 cuts) and later scenes, each with the expected saving (tokens and images,
rough) and the quality risk; (c) what must NOT be cut; (d) a proposed leaner pipeline as numbered steps. Print
`REVIEW DONE`.
