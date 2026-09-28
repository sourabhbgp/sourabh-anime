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

## Direction set by Sourabh (2026-09-28, end of session one)

- **Hindi audience.** Reels target Hindi-speaking, non-technical people from his own community
  (social-media users, not developers). Few quality AI reels exist in Hindi. Tell it as a
  relatable story (e.g. his mother's daily "aaj kya banau?"), not English-style tips.
- **Pronunciation is a hard gate.** He rejected the English voice's "paneer". Hindi must sound
  native, not robotic.
- **His verdict on reel one:** fine for version one, can be improved.
- **His verdict on the Hindi test:** audio sounds robotic, and the script reads robotic too
  (too literal a translation). He will give detailed feedback next session.

## Hindi audio test (session one)

`projects/everyday-ai-fridge-dinner/hindi-audio-test/`: `script-hi.txt` (literal translation of
reel one), three takes (mp3s are gitignored, still on disk):
- Edge `hi-IN-SwaraNeural` / `hi-IN-MadhurNeural`: correct pronunciation (Whisper `hi` check),
  but robotic/newsreader, about 61 s (slow), and a hosted Microsoft service, not open source.
- VoxCPM2 clone (`vox_hi.py`): unusable, babbles a nonsense phrase mid-take.
- Not tried yet: AI4Bharat **IndicF5** (open source, Indian-speech trained, clones from a 10 to
  15 s clip; about 1.5 GB download, needs his OK), Indic Parler-TTS, or **his own recorded voice**
  (recommended for a personal brand).

## Open questions (Sourabh's to answer)

1. **Which Instagram account:** new, or existing (`@theaceai` pipeline at
   `/Users/sourabh/Desktop/ace-short-video-pipeline`)?
2. **Language:** Hindi (decided). How much English mixed in is still open.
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

1. Take Sourabh's feedback on the Hindi audio and script.
2. Rewrite the script as natural spoken Hindi storytelling (a person and a moment, not a
   translation), then test voices: IndicF5 (ask before the download), his own recording.
3. Pick the Hindi voice, then rebuild the fridge reel in Hindi with the improvements.
4. Remaining open questions below (account, face/voice, look, chat naming, real inputs).
