# State

Updated 2026-10-02 (session twelve: reel four part 1 rebuilt; script and audio approved, video next;
branch `reel/04-mummy-birthday`, NOT merged to main). **Read this first.**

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
  uploaded UNLISTED 2026-10-02 (youtube.com/shorts/tUDuV2YWA8k), verified; Sourabh makes it Public. Instagram ready
  (cover/cover.png poster, publish.md), to stage on 2026-10-03 at his chosen time; S5 and S6 art in progress (fresh ChatGPT art chat per batch, link in `media/art/ART-MAP.md`); S7, S8 next.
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

## Next session

0. **Reel four part 1:** video scene by scene from S1 (branch `reel/04-mummy-birthday`; do not merge).
1. **Analytics:** first reading done 2026-10-01 in `docs/analytics.md` (reel three: 58k views,
   2,016 shares). Read it before picking reel four; ask Sourabh for watch time and skip rate (app
   only) and add a 7-day reading. Sourabh's read of why reel three worked: the rule-maker (Mummy)
   gets caught by her own rule at the end, it is funny, and it happens in every Indian home.
2. **Reel four:** pick from `docs/ideas.md` (fake news busting, or another family argument). New
   branch `reel/04-<slug>`, follow the `reel` skill from step 0.
3. **YouTube flow:** take his notes and rework step 13 of the reel skill.
4. **DMs:** first fan DM (a small creator asking which apps we use) answered 2026-10-01. Rules: show
   Sourabh the reply first, never follow anyone, fans and creators go to General (phone app only).
5. Unconfirmed: the Instagram safe-zone numbers are research numbers; confirm once on his phone.
