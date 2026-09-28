# State

Updated 2026-09-28 (end of session three). **Read this first.**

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

## Session three recap (2026-09-28)

- Script rewritten from his hook ("aaj phir se wahi dikkat"): research on viral Hindi hooks
  (`docs/research/hooks-and-length.md`), four critic rounds (final 8.5 and 7 of 10), then his edits
  (jugaad tease, asking by voice, follow line). Now v8, 114 words.
- Voice moved from Aman to ElevenLabs Chinku (below). Aman stays installed for later experiments.
- Terminal: Hindi text made Ghostty jump. Fixed with `grapheme-width-method = legacy` in his
  Ghostty config; it applies to new tabs and windows. Hindi still never goes through the main thread.
- **Next session starts with the visual brainstorm** (animated characters telling the story).

## Voice: changed to ElevenLabs Chinku (session three)

Aman sounded robotic to him. Chinku (ElevenLabs Voice Library, Eleven v3, audio tags) chosen: take
`hindi-audio-test/script-hi-v8-chinku-v3-gen2.mp3` (48.5 s, Whisper 0.93, listen for "egg" heard as
"ek"). Paid plan before posting. `brand/voice/README.md` has the details.

## Hindi script: v8 with audio, waiting on Sourabh (session three)

- v8 = v7 + his changes: tease "par aaj maine ek jugaad lagaya", asks ChatGPT by voice ("bol ke
  poocha"), follow line last ("roz ek naya AI jugaad, follow karo!"; B and C variants in
  `hindi-audio-test/endings-hi.txt`). 114 words, Aman take 48.6 s (`script-hi-v8-aman.wav`, pause
  scale 0.7), 13/13 lines pass Whisper after re-rendering line 6 (first take said "trej" for fridge).
- `parler_hi.py` now takes `[speaker] [seed] [script] [pause]`, output named after the script.
- Download steps: skipped on purpose (would repeat in every reel). Animated characters for the
  story: Sourabh wants to brainstorm the visual style later.


- `projects/everyday-ai-fridge-dinner/script-hi.txt` (= `hindi-audio-test/script-hi-v7.txt`), 105 words,
  about 43 s, 12 segments. Opens on his line "aaj phir se wahi dikkat yaar!", then mummy's "khane mein
  kya banau?"; jokes on the routine (mom predicts "tu hi bolega ye kya bana diya", doubts "phone khana
  banayega?", ends "phone tujhse samajhdaar nikla"); send line loops to the hook.
- Four rounds, fresh critics each round (rubric critic, native Hindi comedy writer): final 8.5 and 7.
  Rubric and critiques in the session scratchpad; the rubric's rules are in this file's research docs.
- Review page (private): https://claude.ai/artifact/V9MmEAei1bCb1jsUjMkvsB
- New research: `docs/research/hooks-and-length.md` (hook 4 to 6 words by 2 s, wry not whiny; Aman
  2.45 words/s so 85 to 105 words; beat timing; send-line ending).
- Frame 1 must show "khane mein kya banau?" as text: the voice line alone does not name the problem.
- Lines 8 to 10 wait on the fresh Hindi ChatGPT run (type segment 8 without "maine likha").
- Hindi is never written from the main thread: subagents write Hindi files, pages are built by
  python reading the file. Ghostty set to `grapheme-width-method = legacy` (new tabs) to stop the
  jumping screen.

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

1. Sourabh: follow line (A/B/C), length (48.5 s), ElevenLabs paid plan + API key in `.env`.
   Visual style (animated characters for the story) is his next brainstorm.
2. Fresh real ChatGPT run (asked by voice) with the Hindi prompt and a real fridge photo from his kitchen.
3. Wire an `"engine": "eleven"` path into `scripts/build_voice.py` (word timings via Whisper) (per-segment cache, word timings), then
   rebuild the fridge reel in Hindi with Aman.
4. Remaining open questions above (account, face, look, chat naming).
