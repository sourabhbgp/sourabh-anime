# STATE

Read at every session start, so keep it under about 8 KB: newest entries only. When a new entry goes in, move finished ones to `docs/STATE-ARCHIVE.md` (search it, never read it whole).

- 2026-12-22 ~20:00 (housekeeping, on `main`): old notes moved to `docs/STATE-ARCHIVE.md`; all MCP apps switched off for this folder to keep context light. **Reel work needs Chrome: ask Sourabh to turn on `claude-in-chrome` and `chrome-devtools` in `/mcp`** (Blender too if used). Reel 16 at 9 h (provisional): 18.3M views, reach 11.7M, skip 22.3 %, avg watch 59.0 s, saves 8.0/1k, shares 11.6/1k; account audience does not show a male or teen lean yet (7 days: women 42 %, men 30 %, unknown 28 %, 13-17 12 %). OPEN: his app screenshot of the reel's Audience tab (plus Darwaza's); the 24 h read ~10:00 on 2026-12-23; his yes on finding distressed comments and drafting replies with 14416; his yes on saving the old daily account numbers and on shortening the memory list.
- 2026-12-22 (eighth session): **Reel 16 "Kitne aaye?" POSTED as a TRIAL (~10:10 IST) from Edits, closed.** `projects/reel16-kitne-aaye/video/film/film-r6.mp4` (2:21.8), cover push-A "Jao yahan se!", caption 1 (`cover/CAPTIONS.md`) without #AIjugaad, helpline 14416 in the caption. NEXT: read the trial at ~24 h (reel-analytics skill; look at 31 to 50 s first), add a Reading to `docs/analytics.md`, then graduate ("Share to everyone" on the same trial) or not. YouTube Short uploaded PRIVATE (https://youtube.com/shorts/6z3Un5GTRQs), he publishes. Media on HF: `.venv-voice/bin/python scripts/media.py pull projects/reel16-kitne-aaye` restores it. HF was full, so on his yes 14.8 GB of old drafts were deleted there for good (intro v1 to v10 and its hook frames, old Darwaza `seg-*.mov`, Blender walk frames); it now holds about 92 of 100 GB: **clear space before the next reel's push** (biggest: Do Thaliyan 13 GB, parked). Learnings: its `LEARNINGS.md`. Branch `reel/16-kitne-aaye`, merged to main.
- 2026-12-11 ~17:40: **Two Telugu dubs made and closed (branch `dub/telugu`, merged to main): reel 14 Darwaza (`projects/reel14-darwaza-te/`, v1b, 133.97 s) and reel 13 Poora, the jala hua roti (`projects/reel13-story-copy-te/`, v1, 129.5 s).** Both MP4s are on his Desktop ("Darwaza Telugu v1b.mp4", "Poora Telugu v1.mp4"); neither is posted. He gave no notes before closing. No Telugu speaker has checked acting or accent. Poora's mouths follow the Telugu; Darwaza's are still on Hindi timing (fix list: its `MOUTHS.md`, est. 1-2 h). Media on HF (`media.py pull` both `-te` folders; also pull `projects/reel13-story-copy` before re-timing a Poora mouth, ~15 min re-render; Darwaza's bed script reads `~/Desktop/darwaza-r14p.mp4`). Poora details: `REPORT-A.md`, `REPORT-B.md`.
- 2026-12-11 ~11:00: **100K thank-you CLOSED, branch `reel/15-100k-thank-you` merged to main.** Poster (auto with the whole cast, "THANK YOU 100K FOLLOWERS") made and downloaded by him: `projects/100k-thank-you/poster/100k-poster-FINAL.png`; video v4 (31.4 s) approved, in Edits as "100K thank you v4". Claude posted nothing. Media on HF (`.venv-voice/bin/python scripts/media.py pull projects/100k-thank-you`). READ `projects/100k-thank-you/HANDOFF.md` only if he reopens it. NEXT: the next reel, on a new branch from main; Darwaza's full reading.
- 2026-12-09 ~16:40 IST: **reel 14 Darwaza POSTED as a TRIAL** from Edits: `video/r14p/darwaza-r14p.mp4` (2:13.97), cover A (`cover/cover-A-final.png`), caption 3 (`projects/reel14-darwaza/CAPTION.md`). Branch `reel/14-darwaza` MERGED into main 2026-12-09 at his ask (a re-cut, if the trial says so, starts a new branch from main). NEXT: read the trial at ~24 h (reel-analytics skill: skip, completion, shares, follows; add a Reading to `docs/analytics.md`), then graduate or re-cut. YouTube Short PUBLIC (he published it 2026-12-09): https://youtube.com/shorts/9SMLkU35q0k. Closed: drafts deleted (29 > 9.6 GB, `projects/reel14-darwaza/CLEANUP-R14.md`), media on HF (`.venv-voice/bin/python scripts/media.py pull projects/reel14-darwaza` to restore before any re-cut).

**2026-12-03 side work (not a reel):** (1) Telugu DUB of reel 4 part 1 "Mummy ka Birthday": done, he liked it; lives
on branch `dub/te-mummy-birthday` only (never merged), read its `projects/everyday-ai-mummy-birthday-te/HANDOFF.md`;
not posted (where is his call, not @sourabh.anime; needs a native Telugu listener first). (2) New profile picture:
`brand/profile-pics/pfp-2026-12-orange-brown-eyes.png` (phase 2 lead, both eyes brown at his ask), README there;
setting it on Instagram is his action.

**Ep 02 "barber brush" PARKED (2026-12-03): blind panel stuck at 6.5 to 7.0 (gate 7.5). Everything lives on branch
`reel/12-barber-brush` (not merged, not posted): `projects/chhota-sourabh/ep02-barber/PARKED.md` has the restart notes;
media on HF (`git switch reel/12-barber-brush`, then `media.py pull projects/chhota-sourabh/ep02-barber`).**


**Three reels posted on @sourabh.anime, two on YouTube @thesourabhanime.** Reel three ("Kuch bhi ki
saza", 80 s) is the new standard: only the characters the story needs (Mummy, Beta, narrator), emotion
written into every line, anime-style lip flap on every talking shot, a motivated opening, no panel
held for long. Everything learned is in the `reel` skill (version three); ideas and scripts now have their own
skills, `reel-idea` and `reel-script` (2026-10-12).

## Dates to watch

- Meta deletes account daily numbers after 90 days: ours from 2026-09-28 start going about 2026-12-27. Save them first (`~/Desktop/sourabh-community/`).
- Instagram API data access runs to 2027-01-06: renew before then (`insta-upload` skill).

## What exists

- **Account @sourabh.anime** (Creator, "Sourabh Kumar"; bio set 2026-10-04: "Learn AI through stories / Roz ke kaam, AI se aasaan / New Hindi episode every week /
  Original stories & characters", with emojis; name field still "Sourabh | Animated Stories"). Profile picture is temporary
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


