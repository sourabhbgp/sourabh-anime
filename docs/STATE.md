# State

Updated 2026-09-28 (end of session four). **Read this first.**

**Reel one is DONE.** Sourabh watched the final and is satisfied ("the real part is done, we will
keep improving it"). **Next session: Instagram setup, then post reel one.**

## What exists

- **Reel one, Hindi, approved by Sourabh, not yet posted:** `projects/everyday-ai-fridge-dinner-hi/`
  (`out/final.mp4`, 42.6 s; caption `publish.md`; sources `facts.md`). Cartoon story (Mummy and
  Beta), real ChatGPT run, Chinku voice, no subtitles, Hinglish stickers. Fresh-eyes reviews:
  draft 1 and 2 scored 6, draft 3 6.5 (shorter v10 script), then one visual pass (see its
  review notes at the bottom of `publish.md`). Not posted: posting is his action.
- The English test reel (`projects/everyday-ai-fridge-dinner/`) is kept for reference only; its
  `hindi-audio-test/` holds the voice experiments (Aman/Parler recipe kept on his request).
- **Characters:** `brand/characters/` (sheet + how to make more scenes consistently).
- **Voice:** ElevenLabs Chinku, Eleven v3, Starter plan (38,758 credits a month, about 600 to 700 a
  take). Key in `.env` (gitignored, key "instagram-brand", restricted to TTS, voices read,
  alignment, user). `brand/voice/README.md`.
- **Pipeline additions (session four):**
  - `scripts/eleven_take.py`: the whole Hindi script to one ElevenLabs take (Chinku, v3 tags).
  - `scripts/split_take.py`: one whole-script ElevenLabs take to per-line beats + `timing.json`
    (Whisper word times, Hindi gate per line, pauses capped at 0.6 s).
  - `scripts/crop_grid.py`: cuts a ChatGPT 2x2 grid image into panels (run with `.venv-parler`,
    which has Pillow).
  - `build_video.py`: `"fonts"` and `"captionFont"` in narration.json ship woff2 fonts (the
    render machine has no system fonts; Devanagari needs this). Baloo 2 is in the Hindi reel.
- Research: `docs/research/reel-craft.md`, `docs/research/hooks-and-length.md`,
  `campaigns/everyday-ai/research/fridge-reel.md`.

## Direction (Sourabh)

- Hindi, non-technical audience, funny family storytelling; pronunciation is a hard gate.
- **Look:** animated cartoon, never realistic photos. Art from ChatGPT image in his Chrome, 2x2
  grids, about two images per line, animated in HyperFrames. Claude makes the art and the AI run.
- **No subtitles.** Short Hinglish stickers in Latin letters, his spelling ("Kuch v").
- **Target:** at least 8/10 from a fresh-eyes reviewer; Claude may change the script to get there.
- **From reel two:** character stories (Mummy "aaj kya banau?", son "nahi mom..."), same two
  characters.

## Learned in session four (apply to reel two)

- Reviewers' biggest costs, in order: slow setup (AI must appear by about 8 to 10 s), the how-to
  step too fast to copy (tap "+", Camera, photo), a long flat chat block (cut to character
  reactions every ~2 s), a chat UI that looks nothing like the real app (keep it plain, light).
- Keep 35 to 40 s. Hook: the problem face-close in frame one, the payoff flashed by 1 s.
- Scene agents: one per 3 to 4 beats, resumable with SendMessage for fixes and retimes.
- Chrome: chatgpt.com is allowed for the extension and for multiple downloads. Save images with a
  page `fetch` + `<a download>` into ~/Downloads, then move them.

## Open questions (Sourabh's)

1. Which Instagram account: new, or `@theaceai`?
2. His own face or voice later (ElevenLabs cloning is now possible on his plan).
3. Brand colours and fonts beyond this reel's look.

## Unresolved pipeline notes

- Lint warns on ids starting with a digit (about 230 warnings, 0 errors). Harmless so far.
- Instagram safe zones are research numbers, not checked on a real phone yet.
- The chat engine now lives, restyled light, inside the Hindi reel's scenes; promote a light
  version to `.claude/skills/reel/templates/video/lib/` when reel two reuses it.

## Next session: Instagram setup and first post

1. **Account:** decide new account vs `@theaceai` (open question 1). Handle, name, bio (Hindi,
   "roz ek naya AI jugaad"), profile picture (Mummy and Beta from `brand/characters/`), a
   Creator or Business account for insights. Logging in, creating the account and posting are
   Sourabh's actions; Claude prepares every text and image and guides him step by step.
2. **Post reel one:** `projects/everyday-ai-fridge-dinner-hi/out/final.mp4`, cover
   `cover/cover.png`, caption from `publish.md` (includes the music credit; tick "AI info").
   Optional before posting: ask the ChatGPT question once by voice so "bol ke poocha" is literal
   (`publish.md`, review point 2).
3. After posting: note the date, and check views, watch time and shares after 24 h and 7 days
   in `campaigns/everyday-ai/README.md`, to judge the campaign.
4. YouTube Shorts: later, same MP4, once Instagram is running.
5. If the setup becomes a repeatable process, write it as a skill (`.claude/skills/`).

Then reel two: next everyday AI use, same characters and pipeline (`reel` skill).
