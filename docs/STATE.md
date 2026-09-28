# State

Updated 2026-09-28 (session one). **Read this first.**

## What exists

- The video pipeline, copied from `scrapeforge-videos` and re-laid for 9:16, now proven end to
  end on one reel: voice, specs (`scripts/make_specs.py`, new), scene agents, mix, host with
  burned-in captions (68px, `captionTop` 1300), HyperFrames render (about 1 minute per 35 s).
- **Test reel one, rendered:** `projects/everyday-ai-fridge-dinner/out/final.mp4` (35.8 s),
  cover `cover/cover.png`, caption `publish.md`, sources `facts.md`. Not for posting as is: the
  fridge and dish photos are AI-generated stand-ins, voice and music are borrowed. Fresh-eyes
  review of draft one scored 6/10; draft two fixed the hook, frame fill and text size.
- **Chat engine v1** (our own chat UI) in that reel's `video/lib/`; promote to the template when
  reel two reuses it.
- Research: `docs/research/reel-craft.md` (length, hooks, safe zones, CTA),
  `campaigns/everyday-ai/research/fridge-reel.md` (plain fridge-to-recipe tutorials get few
  views; showing the food does better).

## Open questions (Sourabh's to answer)

1. **Which Instagram account:** new, or existing (`@theaceai` pipeline at
   `/Users/sourabh/Desktop/ace-short-video-pipeline`)?
2. **Language:** English, Hindi or Hinglish?
3. **Face and voice:** faceless with his cloned voice, his own recorded voice, or on camera? The
   current voice is Scrapemill's.
4. **Look:** brand colours and fonts (placeholders now).
5. **Chat UI naming:** the rebuilt chat says "ChatGPT" as plain text (no logo) so muted viewers
   know which app. Keep, or go fully generic?
6. **Real inputs:** for a posted reel, a real fridge photo from his kitchen and a fresh real run.

## Unresolved pipeline notes

- DESIGN.md's root rule `[id="<scene>-root"]`: one agent found it drops CSS once mounted and
  used `#\30 4-scan-root`; two others rendered fine without styling the root at all. Check
  before changing the contract.
- Lint warns on ids starting with a digit (160 warnings, 0 errors). Harmless so far.
- Instagram safe zones are research numbers, not checked on a real phone yet.

## Next

1. Sourabh watches `final.mp4` and answers the open questions.
2. Decide what reel two tests (a different use from the campaign list, or this one with real
   inputs and his voice).
