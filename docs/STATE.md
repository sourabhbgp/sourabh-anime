# State

Updated 2026-10-02 night (end of session twelve: reel four part 1 v8 finished, LIVE on YouTube, Instagram ready but not
posted; branch `reel/04-mummy-birthday`, NOT merged to main). Start at "Next session" below. **Read this first.**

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
  PUBLISHED on YouTube 2026-10-02 (youtube.com/shorts/tUDuV2YWA8k), comment question pinned. Instagram ready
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

## Next session (written 2026-10-02 night, end of session twelve; branch `reel/04-mummy-birthday`, NOT merged)

0. **Reel four part 1 is LIVE on YouTube** (youtube.com/shorts/tUDuV2YWA8k, comment pinned). **Instagram is NOT posted yet.**
   Everything for it is ready locally: `out/final-instagram.mp4` (133.6 s, approved), `cover/cover.png` (poster: him on
   the sofa on top, her in the dark room below, "Mummy ka Birthday" / "Sabko yaad tha... bete ko nahi." / Part 1, bold
   Baloo 2), `publish.md` (caption, music credit last line).
1. **First: the hook.** Sourabh: "we missed a strong hook in the first 3 seconds." Plan (in `docs/analytics.md`):
   build an Instagram-only opening with a 2 to 3 s flash-forward of the S6 moment (her sad face in the dark, the class
   2 "Happy Birthday Mummy" photo on her phone) plus the cover line, then cut to the morning; YouTube keeps the
   calendar opening; compare 3 s hold / swipe-away after 1 to 2 days. Ask him first, then build via agents (builder +
   fresh reviewer, 8.5+), render a new Instagram master (never overwrite `final-instagram.mp4`: new file), stage the post
   at his time and stop at Share.
2. **Read the numbers** of the YouTube Short after 1 to 2 days (stayed-to-watch, average % viewed) into `docs/analytics.md`.
3. **Part 2** (script exists from v5 in `projects/everyday-ai-mummy-birthday-2-hi/`, needs a rethink to match part 1 v8:
   he finds the class 2 card his mother kept in the cupboard and recreates the photo; the card from her saved things;
   the payoff warm music). Same agent pipeline.
4. After Instagram is posted and learnings are written: merge the branch to main (fast-forward), only when Sourabh says.
5. Open: where to store heavy media (art, audio, renders) since GitHub is code only; it is local only, not backed up.
   Older items: DMs rules (show reply first), the Instagram safe-zone numbers unconfirmed on his phone.

### How part 1 v8 was built (reuse for part 2)
- Agents do the work (`video-v8/SCENE-BRIEF.md` is the builder brief): art agent (Chrome, fresh ChatGPT chat per batch,
  time cap, 2 to 3 tries per image), a builder per scene (no Chrome), a fresh reviewer per scene (show Sourabh only 8.5+),
  Sonnet for mechanical steps. Scene timing source: `video-v8/assemble.py` (edit gaps only) -> assembly.json.
- One reel-wide mix (`video-v8/mix/`: music.sh light "Touching Moments Two - Higher" crossfading into "Sad Trio";
  duck_expr.py; light_fill.py; foley.txt; mix.sh; slice.sh; always take the `.lock`). Final join lays one continuous
  mix-full.wav under the trimmed scene videos (HyperFrames changes per-scene audio levels).
- YouTube variant in `video-v8/yt/` (subscribe line, s8-yt.html) -> `out/final-youtube.mp4`.
