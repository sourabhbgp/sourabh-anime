# State

Updated 2026-09-28 (end of session six). **Read this first.**

**Reel one is POSTED** on **@sourabh.anime** (2026-09-28, evening). Session six chose reel two's
topic and researched animation (nothing adopted). Next: reel two in the reel-one comic style.

## What exists

- **Account @sourabh.anime:** new account, made by Sourabh inside the app under his main login
  (same Accounts Center, sourabhbgp1994). Name "Sourabh Kumar", Creator, category Digital
  creator, bio in English: "Making AI simple for everyday life / Short animated stories in Hindi,
  for everyone". Profile picture is temporary: `brand/profile/profile-temp.png` (Beta's face from
  the character sheet) until his own avatar is drawn. Old `@theaceai` left untouched.
- **Reel one, posted:** `projects/everyday-ai-fridge-dinner-hi/` (`out/final.mp4`, 42.6 s;
  caption as posted in `publish.md`: Hinglish, 5 hashtags, music credit; AI label on; cover
  `cover/cover.png`). Cartoon story (Mummy and Beta), real ChatGPT run, Chinku voice, stickers.
- **Characters:** `brand/characters/`. **Voice:** ElevenLabs Chinku, `brand/voice/README.md`.
- The English test reel (`projects/everyday-ai-fridge-dinner/`) is reference only.
- Research: `docs/research/reel-craft.md`, `docs/research/hooks-and-length.md`,
  `campaigns/everyday-ai/research/fridge-reel.md`.

## Direction (Sourabh)

- **The brand is Sourabh himself as an animated avatar** (his look, later his own voice), not a
  topic. Teaching AI to middle-class people is the current role and may change. Handle, bio and
  profile stay about him.
- Hindi, non-technical audience, funny family storytelling; pronunciation is a hard gate.
- **Look:** animated cartoon, never realistic photos. Claude makes the art and the AI run.
- **No subtitles.** Short Hinglish stickers in Latin letters. Captions in Hinglish; bio English.
- **Target:** at least 8/10 from a fresh-eyes reviewer.

## Session six (research only, nothing finalized)

- **Reel two topic: fake news busting.** A viral fake (from a relative, WhatsApp, a neighbour or
  social media) that Mummy believes; Beta checks it with ChatGPT; ends "AI bhi galat ho sakta hai,
  asli news pe check karo". Could become a series inside everyday-ai. Needs a real, already
  debunked fake and a real ChatGPT run.
- **Animation (talking mouths, gestures, walking): tried and rejected.** Stay on the reel-one
  comic workflow. Summary, costs and what to test if reopened: `docs/research/animation/README.md`
  (read only if the question comes back). Test code and clips: `lab/animation-tests/`.
- **Hard rule from Sourabh:** same character look and same voice in every reel; any future
  animation tool must animate our exact drawing and take our own audio (his cloned voice later).
- ChatGPT: his plan changed (shows "Go"); the free plan ran out of images mid-session.

## Learned in session five (already in the `reel` skill)

- **Safe zones failed on reel one** (Sourabh saw it on the posted reel): hook sticker off the left
  edge, "Samajhdar phone" cut at the right, chat panels and "+ Follow" under the right-side
  buttons. New gate: `.claude/skills/reel/scripts/safe_zone_sheet.sh` on every draft.
- **The caption read like a subtitle** (retold the whole video). Research what a caption should do
  before writing reel two's.
- Posting works only from the phone: web login for the new account fails. Files go by AirDrop
  (phone unlocked, mirroring off), then Claude stages the post via iPhone Mirroring and Sourabh
  taps Share. Instagram allows 5 hashtags. Long pastes through mirroring get cut: paste in chunks.

## Open questions (Sourabh's)

1. His own avatar: a cartoon of him drawn from a photo (replaces the temp picture and becomes
   Beta?), and his own cloned voice (ElevenLabs cloning is on his plan).
2. Brand colours and fonts beyond reel one's look.

## Unresolved pipeline notes

- Lint warns on ids starting with a digit (about 230 warnings, 0 errors). Harmless so far.
- Safe-zone numbers are research numbers; confirm once against the posted reel on his phone.
- The chat engine lives, restyled light, inside reel one's scenes; promote a light version to
  `.claude/skills/reel/templates/video/lib/` when reel two reuses it.

## Next session

1. **Results of reel one:** ask Sourabh for views, watch time, shares, saves and follows (24 h,
   then 7 days, from Professional dashboard) and log them in `campaigns/everyday-ai/README.md`.
2. **Caption research** into `docs/research/captions.md`: what top Hindi and Hinglish reel
   creators put in captions (hook line, a question for comments, keywords for search, length),
   so the caption adds to the video instead of repeating it.
3. **Reel two: fake news busting** (`reel` skill, reel-one comic style), safe-zone gate on every
   draft, new caption style.
4. Later: his own avatar and voice (open question 1); YouTube Shorts with the same MP4.
