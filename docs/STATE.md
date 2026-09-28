# State

Updated 2026-09-28 (project started). **Read this first.**

## What exists

- The video pipeline, copied from `scrapeforge-videos` and re-laid for 9:16: voice, mix, host
  with burned-in captions, scene harness, design system, agent and review prompts, and the
  `reel` skill (version zero). Host builder smoke-tested at 1080x1920; nothing rendered yet.
- Voice and music are **borrowed** from Scrapemill as stand-ins (`brand/`).
- Campaign one written up as an idea: `campaigns/everyday-ai/README.md`.

## Open questions (Sourabh's to answer)

1. **Which Instagram account:** a new one, or an existing one? An older reel pipeline for an AI
   account `@theaceai` exists at `/Users/sourabh/Desktop/ace-short-video-pipeline` (comic-panel
   reels with karaoke captions). Is that account part of this?
2. **Language:** English, Hindi or Hinglish?
3. **Face and voice:** a personal brand usually shows the person. Faceless with a cloned voice,
   his own recorded voice, or his face on camera? The borrowed voice is Scrapemill's.
4. **Look:** the brand's own colours and fonts (the design system's are placeholders).

## Next

1. Get answers to the open questions (ask once, briefly).
2. One-time setup (`docs/PIPELINE.md`): `npm install` in `scripts/`, the `.venv-voice` venv.
3. Research for campaign one: existing reels on everyday AI use, their hooks, what performs;
   write it to `campaigns/everyday-ai/research/`. Glance at the `ace-short-video-pipeline`
   learnings (its `CLAUDE.md` and `memory/`) for what already worked or failed on reels.
4. Build the chat engine (the `reel` skill, phase 5), then reel one end to end.
5. Check Instagram's current Reels safe zones and replace the placeholders in `DESIGN.md` and
   `scene_snap.sh`.
