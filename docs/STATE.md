# State

Updated 2026-09-28 (session two). **Read this first.**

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

## Direction set by Sourabh (2026-09-28, end of session one)

- **Hindi audience.** Reels target Hindi-speaking, non-technical people from his own community
  (social-media users, not developers). Few quality AI reels exist in Hindi. Tell it as a
  relatable story (e.g. his mother's daily "aaj kya banau?"), not English-style tips.
- **Pronunciation is a hard gate.** He rejected the English voice's "paneer". Hindi must sound
  native, not robotic.
- **His verdict on reel one:** fine for version one, can be improved.
- **His verdict on the Hindi test:** audio sounds robotic, and the script reads robotic too
  (too literal a translation). He will give detailed feedback next session.

## Hindi voice: decided (session two)

**Aman, Indic Parler-TTS**, chosen by Sourabh ("pronunciation and everything Aman is using is
very good"). Recipe, env and gate: `brand/voice/README.md`. Takes and scripts live in
`projects/everyday-ai-fridge-dinner/hindi-audio-test/` (`script-hi-v3.txt`, `parler_hi.py`,
`check_hi.py`; wavs gitignored). Listening page (private):
https://claude.ai/artifact/TocMjYnmcYZS1rTkwbpECy

Tried and dropped: Edge hi-IN (flat), VoxCPM2 Hindi (babbles), Rumik-oss-1 (female only, NC
licence, deleted). Parler cannot clone; his own voice later means IndicF5 (free) or ElevenLabs
(paid). He asked about both, undecided.

## Hindi script: in progress

- `script-hi-v3.txt`: male narrator, story told from a family moment (back from office, mom's
  "aaj kya banau?", dal chawal every day, full fridge, ChatGPT photo, paneer bhurji, dal chawal ki
  chhutti). An emotion and pace tag per line. Aman read it well; Sourabh has **not** approved the
  script, and **next session starts with the script.**
- Tone he set: friendly, casual, funny, never corporate. Research with the checklist:
  `docs/research/hindi-reel-scripts.md` (the Hindi mom-plus-AI story space is nearly empty).
- The take ran 56 s; target 35 to 45 s.
- The spoken prompt is Hindi but the real ChatGPT run (run 02) was English. A Hindi reel needs a
  fresh real run with the Hindi prompt before anything is posted.

## Open questions (Sourabh's to answer)

1. **Which Instagram account:** new, or existing (`@theaceai` pipeline at
   `/Users/sourabh/Desktop/ace-short-video-pipeline`)?
2. **Language:** Hindi (decided). How much English mixed in is still open.
3. **Face and voice:** voice is Aman for now. His own cloned voice (IndicF5 free, or ElevenLabs
   paid) and on-camera are still open.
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

1. **Script first:** rework `script-hi-v3.txt` with Sourabh (the office scene should be true for
   him; tighten to 35 to 45 s). Use the research checklist.
2. Fresh real ChatGPT run with the Hindi prompt and a real fridge photo from his kitchen.
3. Wire `"engine": "parler"` into `scripts/build_voice.py` (per-segment cache, word timings), then
   rebuild the fridge reel in Hindi with Aman.
4. Remaining open questions above (account, face, look, chat naming).
