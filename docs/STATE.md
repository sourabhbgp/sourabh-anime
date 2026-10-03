# State

Updated 2026-10-03 afternoon (end of session thirteen: reel four part 1 LIVE on Instagram and YouTube; next is
part 2 on the SAME branch `reel/04-mummy-birthday`, NOT merged to main). Start at "Next session" below. **Read this first.**

## Reel four, where it stands (branch `reel/04-mummy-birthday`)

- **2026-10-02 (session twelve): rebuilt from scratch.** v5 was rated 2/10; why: `projects/everyday-ai-mummy-birthday-hi/POSTMORTEM.md`
  (comedy pace, pops and comic music on sad beats, no holds). Research: `docs/research/sad-emotion-visuals.md`,
  `sad-emotion-sound.md`, `emotional-shorts-pacing.md`.
- **Part 1 script v8 APPROVED** (`script-roman.txt`, Sourabh's own story: morning saree, Mummy half-asks him for help then asks
  Google Maps "Ask Maps" for the temple route with a sweet shop (real run `media/runs/2026-10-02-ask-maps.md`), sweets brush-off,
  wishes on her lock screen, harsh scold, food kept, dark room with the class 2 card photo, sister Neha's voice note, silent
  realisation, narrator cliffhanger). Critics scored it 8.6.
- **Part 1 audio APPROVED** (114 s): `media/voice/part1/part1-full.mp3`, beat map `assembly.json`; per-scene takes in
  `media/voice/s1..s8/`. New cast: ASKMAPS (Riya Rao), NEHA (Tara, his real sister, name approved on screen). Narrator calm,
  own take at STABILITY=0.5.
- **Video (v8), built by agents** (`projects/everyday-ai-mummy-birthday-hi/video-v8/SCENE-BRIEF.md` is the builders'
  brief; one builder per scene, a fresh reviewer scores, Sourabh sees only 8.5+). Status 2026-10-02 evening:
  ALL 8 scenes done; master APPROVED (`out/final-instagram.mp4`, 133.6 s); YouTube variant `out/final-youtube.mp4`
  PUBLISHED on YouTube 2026-10-02 (youtube.com/shorts/tUDuV2YWA8k), Instagram posted 2026-10-03 as version B (see Next session); S5 and S6 art in progress (fresh ChatGPT art chat per batch, link in `media/art/ART-MAP.md`); S7, S8 next.
  Timing source of truth: `video-v8/assemble.py` (only gaps editable) -> `media/voice/part1/assembly.json` (126.09 s).
  Audio: ONE reel-wide mix in `video-v8/mix/` (music.sh: Hand Trolley light, Sad Trio levelled, overlapping
  crossfades; duck_expr.py ducking; foley.txt; mix.sh; slice.sh). Scenes: `video/compositions/s1..s4.html`, renders
  in `video-v8/s<n>/render/`. Join: trim S1 to 575 and S3 to 266 frames, one continuous mix underneath.
  Open (Sourabh): replace "Hand Trolley" with something slow and wistful (storyboard.md, Open items); his game must
  read as BGMI/PUBG (our own art plus HTML HUD on his monitor). Backup music research: `docs/research/sad-music-backup.md`;
  Gemini Lyria allowed but shelved.

**Three reels posted on @sourabh.anime, two on YouTube @thesourabhanime.** Reel three ("Kuch bhi ki
saza", 80 s) is the new standard: only the characters the story needs (Mummy, Beta, narrator), emotion
written into every line, anime-style lip flap on every talking shot, a motivated opening, no panel
held for long. Everything learned is in the `reel` skill (version three) and
`references/script-rules.md`.

## What exists

- **Account @sourabh.anime** (Creator, "Sourabh Kumar"; bio "Making AI simple for everyday life /
  Short animated stories in Hindi, for everyone"). Profile picture is temporary
  (`brand/profile/profile-temp.png`). Instagram is logged in inside his Chrome with several accounts:
  check the account before staging; uploads go in through chrome-devtools (no drag needed).
- **YouTube @thesourabhanime** (Brand Account "Sourabh Kumar", ID UC6JqCn5_hmCc8SjBTrWXadA,
  phone-verified). Open: channel banner.
- **Reel one** (2026-09-28): `projects/everyday-ai-fridge-dinner-hi/`, single narrator, older style.
- **Reel two** (2026-09-29): `projects/everyday-ai-ac-16-hi/`, Papa, Mummy, Beta; YouTube
  https://youtube.com/shorts/cnbm72uws4U.
- **Reel three** (2026-09-30): `projects/everyday-ai-fridge-dinner-v2-hi/`, the fridge plot remade.
  Instagram https://www.instagram.com/sourabh.anime/reel/Dd6VjCxPx7D/ (music credit in the caption),
  YouTube https://youtube.com/shorts/ovDjyGCRS2A (comment question pinned).
- **Lip flap:** `scripts/align_mouths.py`, `scripts/lipflap.py`; test and reasoning in `lab/lip-flap/`.
- **Cast** (fixed): `brand/voice/cast.json`: Narrator Yatin (deep), Papa, Mummy Kahani, Beta Chinku.
  **Characters and home:** `brand/characters/`; the kitchen and dining sheet is reel three's
  `media/art/00-kitchen-sheet.png`.
- **Analytics:** `docs/analytics.md` (readings and learnings). **Ideas backlog:** `docs/ideas.md`. **Research:** `docs/research/` (read on demand).

## Direction (Sourabh)

- **Followers first:** funny family story first, one useful fact second.
- **The brand is Sourabh as an animated avatar** (Beta is the closest; his own voice may replace
  Beta's later).
- Hindi, non-technical audience; cartoon only; no subtitles (Hinglish stickers).
- **Target:** at least 8/10 from a fresh-eyes reviewer (reel three reached 7.5; the gap was a long
  chat stretch and a long last shot).

## Open questions (Sourabh's)

0. Where to store heavy media (art, audio, renders): not GitHub (2026-10-02). Until then it stays local only, not backed up.

1. His own avatar (a cartoon of him) and his own cloned voice.
2. Brand colours and fonts beyond the current cover style.
3. Reel one and reel three share a plot: archive reel one? (His call; suggested once.)
4. The YouTube publish flow needs work; he will explain what to change.

## Next session (written 2026-10-03, end of session thirteen; branch `reel/04-mummy-birthday`, NOT merged)

Part 1 is LIVE everywhere:
- Instagram 2026-10-03 about 3 pm IST: https://www.instagram.com/sourabh.anime/reel/DeBr2TXNRA2/ (version B,
  `out/final-instagram-b.mp4`, 2:07: version A with the ear fix and the short Ask Maps scene; `video-v9b/PLAN.md`).
- YouTube 2026-10-02: youtube.com/shorts/tUDuV2YWA8k (version A, still has the two-ear shots; left as is).
- No pinned comments on story reels, on either platform, unless Sourabh asks (2026-10-03).

1. **Part 2 of reel four, on the same branch** (Sourabh: do not merge, do not update skills yet, we are mid-reel).
   Script exists from v5 in `projects/everyday-ai-mummy-birthday-2-hi/` and needs a rethink to match part 1: he finds
   the class 2 card his mother kept in the cupboard and recreates the photo; the card from her saved things; warm
   payoff music. Same gates (script text, complete audio, finished MP4) and the same agent pipeline (below).
2. Read the numbers of both part 1 posts after 1 to 2 days into `docs/analytics.md` (Reading 2 is there; posting-time
   notes: Sourabh decided timing does not matter much while we experiment).
3. Only when reel four (both parts) is done and Sourabh says: fold the learnings below into the reel skill, then merge
   the branch to main (fast-forward).
4. Open: where to store heavy media (art, audio, renders); it is local only, not backed up. Older: DM rules, the
   Instagram safe-zone numbers unconfirmed on his phone.

### Session thirteen learnings (fold into the skill at the end of reel four, not before)
- **Hooks bolted on after the cut did not work.** Three hook openings for part 1 (his scold as a flash-forward; wishes
  then the scold; an evening-kitchen set with her hurt face) were rejected (Sourabh 6/10; strict reviewers 6.5 and
  7.0; a lenient reviewer had said 8.8). Plan the hook in the SCRIPT for part 2, and show him the opening early.
- **Art faults hide in contact sheets.** Beta's near headphone cup sat behind a bare ear ("two ears") through the art
  agent and four reviews, and is live on YouTube. Crop every face and hand at full size (ears, fingers, phone grip:
  screen toward the holder, never toward us, tears). Prompt "near cup ON his ear", not "headphones half on". The
  reel skill already got this one line this session (step 9).
- **Reviewer 8.5 is necessary, not sufficient**: I look at key frames myself before he sees anything.
- **Do not flip-flop on scope**: I cancelled art to save time and he wanted quality ("do not compromise").
- **Filler**: viewers read a long AI-chat scene as filler; keep the AI use short and on the story (S2 went 21 s -> 14 s).
- Caption entry on Instagram web: insert each paragraph with execCommand('insertText') and press Enter twice between
  them (one insertText with newlines drops the line breaks and glues "#AIjugaadMusic").

### How part 1 v8 was built (reuse for part 2)
- Agents do the work (`video-v8/SCENE-BRIEF.md` is the builder brief): art agent (Chrome, fresh ChatGPT chat per batch,
  time cap, 2 to 3 tries per image), a builder per scene (no Chrome), a fresh reviewer per scene (show Sourabh only 8.5+),
  Sonnet for mechanical steps. Scene timing source: `video-v8/assemble.py` (edit gaps only) -> assembly.json.
- One reel-wide mix (`video-v8/mix/`: music.sh light "Touching Moments Two - Higher" crossfading into "Sad Trio";
  duck_expr.py; light_fill.py; foley.txt; mix.sh; slice.sh; always take the `.lock`). Final join lays one continuous
  mix-full.wav under the trimmed scene videos (HyperFrames changes per-scene audio levels).
- YouTube variant in `video-v8/yt/` (subscribe line, s8-yt.html) -> `out/final-youtube.mp4`.
