# State

Updated 2026-10-02 (end of session eleven: reel four, part 1, rendered and REJECTED by Sourabh at 2/10;
work continues on branch `reel/04-mummy-birthday`, NOT merged to main). **Read this first.**

## Reel four, where it stands (branch `reel/04-mummy-birthday`)

- **Story:** "Mummy ka birthday", split in two reels with a cliffhanger. Part 1 (`projects/everyday-ai-mummy-birthday-hi/`):
  Beta forgets, Mausi's text, Mummy's drawer ("kuch nahi phenkti"), soan papdi joke, his class 2 crayon card, ChatGPT
  step by step from a real run (`media/runs/2026-10-01-card.md`), the knock, "Haan. So gayi.", cliffhanger. Part 2
  (`projects/everyday-ai-mummy-birthday-2-hi/`): card given, Beta's line, "Pagal...", bad song, "gaana mat gaaya karo".
- **Approved by Sourabh:** both scripts and both audios (Eleven v4; ChatGPT steps voiced by Neha P, `brand/voice/cast.json`).
- **Part 1 video:** storyboard, art (fresh art chat, sheets copied to `brand/characters/`), 17 lip-flap mouth sets, SFX and
  music, 19 scenes, 3 drafts and a high-quality `out/final.mp4` (local). Sourabh rated it **2/10, "worst"**.
  He did not say why yet. **Next session: ask him first what is wrong** before touching anything, then rework on this branch.
  Known weaknesses (from reviews and his notes): framing (characters 70 to 80 percent of the frame on the drawer, hook and
  bed shots; he said do not redraw art without asking), the opening, the ChatGPT middle, a long narrator ending; reviewers
  scored drafts 6 and 6.5.
- **New this session:** framing gate `scripts/check_framing.py` (must pass before every render; in the reel skill);
  `scripts/revoice_line.py` (re-record one line, keep the best try); fresh ChatGPT art chat per reel; mood "plain" and
  tag-only-when-needed in `scripts/eleven_dialogue.py`; script rules (natural lines, length secondary, guilt must make sense,
  not poor, joke props stay jokes).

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

1. His own avatar (a cartoon of him) and his own cloned voice.
2. Brand colours and fonts beyond the current cover style.
3. Reel one and reel three share a plot: archive reel one? (His call; suggested once.)
4. The YouTube publish flow needs work; he will explain what to change.

## Next session

0. **Reel four part 1:** ask Sourabh what made it 2/10, then rework (branch `reel/04-mummy-birthday`; do not merge).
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
