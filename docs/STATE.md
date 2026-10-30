# State

## 2026-10-30: reel seven "Nani ghost" FINAL, posting this evening (Sourabh posts)

- Post file: `projects/everyday-ai-nani-ghost-hi/out/reel07-final.mp4` (2:35, 120 MB, 6 Mbps two-pass, -15.3 LUFS,
  -1.8 dBTP); master `out/full-v4-less.mp4`. Build: hook-test/v11/NOTES.md (full-v4) + build_full_v4.py.
- Final music: Ishikari Lore, Unseen Horrors, Gathering Darkness (Kevin MacLeod, CC BY 4.0: caption credit line).
- Last checks (reviews/): qa-final.md PASS (picture), sound-final.md PASS; fixes folded. Story ratings: Opus 7 / 6.5,
  Codex 6.5 / 5.5 (reviews/story-rating-*.md); Sourabh: no story changes. Cover and caption: later today.
- POSTED 2026-10-30 ~4:25 PM IST: https://www.instagram.com/reel/DfHabF9BgC8/ (Chrome; cover X). Next: fold LEARNINGS into the skills, merge reel/07 to main, clean_reel.sh.
- Last post: reel six Fri 23 Oct ~4:33 PM IST (live API). After posting: LEARNINGS -> skills, merge to main, clean_reel.sh.

## 2026-10-29 (night): reel seven "Nani ghost": feedback session done, FINAL full-v4 built and in QA

- Branch `reel/07-nani-ghost`, worktree ~/Desktop/sourabh-anime-reel07; project `projects/everyday-ai-nani-ghost-hi/`.
- Latest: `out/full-v4-less.mp4` and `out/full-v4-more.mp4` (same picture, 153.07 s; music LESS = 2 tracks, MORE = 4
  tracks: Sourabh picks). Build recipe: hook-test/v11/NOTES.md "full-v4" (audio_full_v4.py, audio_music_v4.py,
  render_s8v7.py, render_cta_v4.py, build_full_v4.py). QA: reviews/qa-full-v4-{A,B,C}.md.
- This session's changes (all approved): CTA "Bachcho...", S8 "Kaun...? ...Kaun...?", S4 smooth transitions, music
  (MUSIC-MAP.md), item list in FEEDBACK-NEXT-SESSION.md. Learnings in LEARNINGS.md.
- Next: fold QA, Sourabh watches the final and gives notes; then cover, caption (music credits: Nu Flute, Long Note
  Four, + Unseen Horrors and Gathering Darkness if MORE), post (his action).

## 2026-10-29 (evening): reel seven "Nani ghost": FULL REEL built (full-v3c/v3d, 2:33), session closed for feedback

- Branch `reel/07-nani-ghost`, worktree ~/Desktop/sourabh-anime-reel07; project `projects/everyday-ai-nani-ghost-hi/`.
- Latest render: `out/full-v3d.mp4` if present (= full-v3c + QA full-v3b fixes), else `out/full-v3c.mp4`. 152.7 s,
  -14.8 LUFS. Sourabh: "almost 80%"; NEXT SESSION he gives feedback on frames, dialogue, everything. Do NOT trim on
  my own (memory: story-over-length); he decides all cuts.
- Story (SCENES.md, many scene-by-scene changes; LEARNINGS.md has every note): hook = his dream (door gap, one
  shadow, footsteps, bangle, zoom to the gap, her dim face + the bell; J-cut ring into the morning; call log Mummy
  8:04 / Nani 3:12 AM); S2 "Sourabh, utho!"; S3 lights; S4 one tilt (garlanded photo -> charpai: diya lights, bag
  vanishes); S5 Mummy's diya false scare; time passing; S6 silent call (ghost never speaks); S7 knock, breaths,
  slams, complete silence; S8 three peeks (far, closer, empty + relief) -> one-eye reveal from behind the door;
  S9 she unzips the bag, he calls "Nani...?" twice, she snaps up + laugh, he faints; S10 morning, Mummy calls him out,
  the bag under the bed; S11 CTA over the frozen bag shot: narrator laughs "Aur mat bulao Nani ko...", "Nani kuch
  kehna chahti hain", Nani (ghost echo G1) "Beta... share karo. Comment karo... aur follow karo." holding a "Follow
  karo" card; SHARE/COMMENT/FOLLOW amber pills.
- Audio: `out/full-audio-v3.wav` (approved per scene; NOTES in media/voice/*/). Build: `hook-test/v11/` scripts +
  NOTES.md; art `media/art/hook11/` (ART-MAP "Hook v11"). Reviews: `reviews/qa-full-v3b.md` latest.
- ElevenLabs about 1,900 characters left. ChatGPT: about 120+ images used on 2026-10-29 (no cap hit).
- His feedback for next session: projects/everyday-ai-nani-ghost-hi/FEEDBACK-NEXT-SESSION.md (start there).
- Then: cover, caption, posting (insta-upload skill), learnings into skills, merge.

## 2026-10-29 (night): reel seven "Is Baar Aa Jaaun?" (Nani ghost): built through S8, PAUSED for the night

- Branch `reel/07-nani-ghost`, worktree ~/Desktop/sourabh-anime-reel07. Script: `projects/everyday-ai-nani-ghost-hi/SCENES.md`
  (v4 + many scene-by-scene changes; his notes in `LEARNINGS.md`). Story picked from 12 blind angles (`story/angles/`).
- Latest render: `out/s8-v2.mp4` (1:49, hook + S2 to S8). Sourabh: "better, we will improve tomorrow". QA on it:
  `reviews/qa-s8-v2.md` (was running at pause). Watch: her figure in peeks 1-2 may now be too dark on a phone.
- Hook = his dream (v11.9; old v10.2 hook replaced): one frame, door opens a hand's width, shadow flashes, footsteps,
  her eye in the gap, bell; J-cut ring into the morning; call log Mummy 8:04 / Nani 3:12 AM.
- Approved audio per scene (media/voice/*/NOTES.md, out/*-audio-*.wav): S2 v3 ("Sourabh, utho!" = the name's one use),
  S5 v8, S6+S7 v7b (the ghost does NOT speak; silent call, soft knock, breaths, 14 slams), S8 v2 (three peeks, relief,
  door closing, one-eye reveal from behind the door). ElevenLabs about 2,288 characters left.
- Build: `hook-test/v11/` (render_*.py, mix_*.py, NOTES.md), art `media/art/hook11/` (ART-MAP "Hook v11" results).
  Agents this session: art (ChatGPT, qyg7uh8ij), sound/voice, builder, QA (reel-qa) per render.
- Rules learned (also in LEARNINGS and the reel-art skill): same shot = edits of one master frame; never stretch
  padding (outpaint); real scale vs the door; close ChatGPT tabs; dark night grade; no words for the ghost.
- NEXT: Sourabh's notes on s8-v2 (darkness, readability), then S9 (the guest: "Aa... aa jaiye, Nani. Aaram se
  baithiye."; the diya relights), S10 (morning, Mummy's dream line), S11 (narrator), each script -> audio -> picture
  -> QA -> him; then full QA, cover, caption. The walking "follow" CTA idea is parked for a later test.

## 2026-10-27: reel seven "Nani ghost" (branch `reel/07-nani-ghost`, worktree ~/Desktop/sourabh-anime-reel07): HOOK LOCKED

- Horror experiment: the hook was built and tested before any script. LOCKED by Sourabh: `projects/everyday-ai-nani-ghost-hi/out/hook-test-v10.2.mp4`
  (11.3 s; QA pass, independent taste 6/10 on v9.8 before its fixes). Plan, timeline and rules: `hook-test/HOOK-TEST.md`;
  his notes: `LEARNINGS.md`; art: `ART-MAP.md`; sound: `hook-test/SOUND-v9.7.md`. Backup in ~/Movies/sourabh-anime/.
- No video models (drawn ChatGPT frames only). Thunder only ever on its flash.
- Next: Sourabh decides go or no-go on horror, then the story and script (reel-script skill). The hook ends on her
  laugh in black; the "3 din pehle" bridge was cut, so the script decides how the story picks up.

## 2026-10-23 (evening): reel six POSTED (De1Ztc8NJf2, ~4:35 PM IST, Sourabh chose to post early)

- Cover: `projects/everyday-ai-diwali-safai-hi/cover/cover.png` = option B ("Is Diwali aa jaaun?" / "Nani har saal
  poochti rahi...", Nani at night on the phone); options A to D kept in `cover/`. Caption approved in `publish.md`
  (no music credit needed: bansuri public domain, tanpura and SFX CC0; named as a courtesy).
- DONE 2026-10-23: learnings folded into the skills, branch merged to main (fast-forward), disk cleaned (8.2 GB to
  4.2 GB: drafts and frame dumps; final MP4, art, voices, music kept; backup in ~/Movies/sourabh-anime/).
- NEXT: a second Diwali reel (new branch from main). Reel six numbers after 24 to 48 h (reel-analytics skill).
- Character work (LoRA, anime video research) is paused on branch `character/main-character-development`.

## 2026-10-23: reel six "Agli Diwali" FINAL MP4 locked (QA postable); next: cover, caption, post

- Final: `projects/everyday-ai-diwali-safai-hi/out/final-instagram.mp4` (2:02, full-v14; parts v5-p1..p4 over
  `media/sfx/v5/radio-K.wav`). QA `reviews/qa-v5-final-2.md` postable; blind taste 7/10 (`reviews/taste-v5-final.md`).
- Story `SCENES-v5.md` + `STORYBOARD-v5.md` (sections M to O are the live clock). Music: bansuri raga Bhairav alap
  (public domain, no credit needed) + tanpura rise. Ending: last diya out, empty house, clock tick, sad narrator CTA
  "Jo ghar se door hain, unke saath ye video share karo. Aapki Nani ki kaunsi baat aaj bhi yaad hai? Comment karo,
  follow karo." New cast MAMA (voice only).
- Backup copy: ~/Movies/sourabh-anime/reel6-agli-diwali-final.mp4 (same file, checksum checked).
- NEXT SESSION (Sourabh, 2026-10-23 evening): on branch reel/06-diwali-safai: designed cover (cover/cover.html, show
  him first, Nani + one curiosity line, no repeat of earlier cover lines), caption (publish.md; bansuri is public
  domain, no credit needed; AI-disclosure line), stage the post (insta-upload skill, cover_url), he posts. Then fold
  LEARNINGS.md into the skills, merge to main, clean_reel.sh. Do not merge before it is posted.

## 2026-10-22 (later): reel six REPLOTTED to "Agli Diwali"; script APPROVED; full audio in progress

- Sourabh was unhappy with v4 (no hook, 16 s opening). New story (his theme: elders need only time; they keep hoping
  every festival until they are gone): Nani asks to come for Diwali and is refused; each year her ask shrinks (kuch din,
  ek din, video call, nothing) while the excuse passes through the family (Mummy, Mama, Beta, Papa); her lit diyas
  20, 10, 4, 1; the last one goes out in a breeze; an "Agli Diwali" card shows her empty step and the dusty bag.
  Early years cut between her world and theirs, later years stay only on her. No AI in this reel (his call).
- **Approved script:** `projects/everyday-ai-diwali-safai-hi/SCENES-v5.md` (story `STORY-v5.md`, brief
  `WRITER-BRIEF-v5.md`, writers `concepts/v5-writer-*.md`, reviews `reviews/v5-*-r1/r2.md`). CTA as written.
- Superseded by v5: v4 story, the S1 v3 render (call hook), the loft/notes/AI plan. The Nani voice, sheets, courtyard
  and faces carry over. New cast: MAMA (voice only, phone).
- Next: full audio (voice agent running: script-hi/roman, Mama voice design, takes, listening page) -> Sourabh
  approves audio -> storyboard (reel-direction) -> art -> sound -> scenes. Post window 1 to 5 Nov.

## 2026-10-22: reel six (branch `reel/06-diwali-safai`), scene 1 built, waiting on Sourabh's watch

- Story locked: "Nani ke diye" (`projects/everyday-ai-diwali-safai-hi/STORY-v4.md`, director's read `SCENES.md`).
  Post window 1 to 5 Nov (Diwali 8 Nov). Speaking cast Mummy, Nani (new voice v2, `brand/voice/cast.json`), Beta.
- **S1 v3** (16.1 s): `out/s1-v3-draft-4.mp4`, QA PASS (`reviews/qa-s1-v3-draft-4.md`), storyboard `STORYBOARD-S1-v3.md`,
  composition `video/compositions/s1-v3.html`, mix `media/sfx/make/s1_v3_mix.py`, art `ART-MAP.md` (last sections).
  Opened for Sourabh; his reaction is the next input. Open: 0.5 s still at 5.43 to 5.90, synthesized huff at 1.0,
  loudness set at reel level, Mummy without a guilt beat may read harder.
- Next: his notes on S1 v3, then S2 onward scene by scene (director, art, sound, scene, QA agents; I orchestrate),
  handwriting real-run test before the full audio, S5 change (Beta takes the parcel from beside the phone).
- New this reel: `reel-qa` skill (every render gets independent QA before he sees it), `scripts/align_patch.py`
  (fast patch aligner), `scripts/flicker_scan.py`, `scripts/dropout_scan.py`.
- Unanswered: delete the old rejected Nani voice from My Voices? Nani's white saree may read as widow.

## 2026-10-20: back to reels; lead character PAUSED

- Next: **reel six**. Pick the idea with the `reel-idea` skill, then `git switch -c reel/06-<slug>` from `main` and follow the `reel` skill.
- Reel six uses the existing cast (Papa, Mummy, Beta, narrator; `brand/voice/cast.json`) unless Sourabh decides otherwise:
  the new lead is not reel-ready (Mummy and Papa not restyled to match, birthmark not learned by the LoRA).
- Lead character work is on branch `character/main-character-development` (pushed, NOT merged). There: face and look
  locked, LoRA v2 trained on Modal; its STATE.md has the resume list (hand close-ups, train v3, back up v3,
  restyle Mummy/Papa). LoRA v1 and v2 (weights + datasets) are backed up on HF `sourabhbgp1994/sourabh-anime-characters`.

Updated 2026-10-15 (analytics session; branch analytics/setup merged into main). **Read "2026-10-15" below first.**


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
held for long. Everything learned is in the `reel` skill (version three); ideas and scripts now have their own
skills, `reel-idea` and `reel-script` (2026-10-12).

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


## 2026-10-15: analytics skill, monetization parked. START HERE.

- **`reel-analytics` skill:** live numbers from the official API when Sourabh asks (`scripts/ig_insights.py`
  reels / account / audience / comments / raw). Nothing stored or scheduled (his call). Meta app renamed
  **sourabh-anime** (one app per account, same tokens). Research: `docs/research/instagram-analytics-*.md`.
- **Numbers on 2026-10-15:** 8,645 followers; about 163K profile visits since launch; R4 p2 has the best completion
  (61%) and lowest skip (18.7%); part 1 has 3,123 comments.
- **Monetization: parked** in `monetization/` (README lists his own ideas: YouTube long films, more languages, AI
  Sourabh companion). He disagrees with the research directions; nothing decided.
- **Later:** storing daily numbers for his own dashboard (Meta keeps account data 90 days only).
- **Next:** something else (Sourabh's pick, new session). Still open from 2026-10-13: CTA skill, reel five read.

## 2026-10-13: reel five POSTED.

- **Live:** https://www.instagram.com/reel/DebxpeVD1oh/ (2026-10-13 5:40 PM IST, normal reel, designed cover, via API).
  Final `projects/everyday-ai-navratri-kurta-hi/out/reel-final-1.mp4` (64.0 s), audio v6.7, caption in `publish.md`.
  A first post (5:34 PM, sent as trial but went out normal, video-frame cover) was deleted.
- **New skill `reel-direction`** (shots, camera, staging) from YouTube caption + frame research
  (`docs/research/direction-learning/`). Learnings of this reel are folded into reel-script, reel-idea, reel-art,
  reel-direction, sound-mix, reel and insta-upload (with their EVIDENCE files).
- **Instagram API:** `trial_params` does NOT work on our route (trials via the phone app). Covers go by `--cover-url`
  (tmpfiles JPEG, method from ~/Desktop/personal-brand).
- **Next:** read reel five's numbers after 24 to 48 h (`reel-analytics` skill),
  shares per view is the number to watch; then the CTA skill from those numbers (analysis in `cta/`); confirm the
  audience split in the app's Audience tab.

## 2026-10-08 ~5 PM: END OF SESSION NINETEEN. START HERE.

**Part 2 FINAL = `projects/everyday-ai-mummy-birthday-2-hi/out/p2-final.mp4`** (= out/p2-v3d.mp4, 2:11.2, HQ). Cover
`cover/cover.png` (part 1's design, big Part 2 pill), caption + music credit in `publish.md` (Sad Trio, Heartwarming:
MacLeod; Unraveling: Scott Buckley). POSTED 2026-10-08 5:30 PM IST as a normal reel: https://www.instagram.com/reel/DeO4Y9MNYS-/ (Claude in Chrome, on his instruction). Build switches:
S3_HELD=1 S4_HELD=1 S7_HELD=1 FILLER=1 SINGLE=1 V3=1 V3B=1 GATE2=1 V3D=1 (see join notes in the builder reports).
Open: his thought-face shot at about 1:41 uses the wide-eyed `p2s9-panic-near` (a new drawing was offered, not asked).
**Instagram API is set up** (app sourabh-anime, one app for all uses, Page token in `.env.instagram`, never expires; data access to
2027-01-06): `scripts/ig_publish.py` (check, dry-run post, --post, trial), `scripts/ig_insights.py` (live numbers, `reel-analytics` skill), skill
`insta-upload`. Setup log: `docs/research/instagram-api-setup.md`. YouTube paused (Instagram only).
Next session (Sourabh): (1) read part 2 insights after 24 to 48 h (`reel-analytics` skill);
(2) turn the learnings into ROLE SKILLS (director, actor/animator, designer, artist, editor, sound) and keep improving
them; source: `projects/everyday-ai-mummy-birthday-2-hi/LEARNINGS.md` (session nineteen block) plus part 1's LEARNINGS.md.
Branch reel/04-mummy-birthday merged into main 2026-10-08.

## 2026-10-08 ~2 AM: END OF SESSION EIGHTEEN. START HERE.

**Part 2 "version one" = `projects/everyday-ai-mummy-birthday-2-hi/out/p2-version-one.mp4`** (copy of out/p2-full-v3.mp4,
2:58.30, A/V exact). Build: `video-p2/join_full_v3.sh` (sound pass v3, notes `video-p2/sound-v3/NOTES.md`). Scenes: S1 v13
draft10, S2 v8d (reflection emotions), S3 v7c (room search), S4 v5c, S5 v3c (headphones in 3 steps), S6 draft11 (tiptoe,
crash), S7 v9 (door, card section per `video-p2/card-rethink/PLAN.md` option B), S8 v2, S9 v7 (spoon, song). Shot lists and
swap notes: `video-p2/s6s8/SWAP.md`. New approved audio today: her "Beta? Kya hua?" (s1x take L), narrator "Ek ghanta pehle"
(s1n2 B, combo s1n3), Mummy "Khaana kha lo, beta." (s8k take B).

**Next session (Sourabh):** find the remaining issues, compare with part 1 (`projects/everyday-ai-mummy-birthday-hi/out/
final-instagram-c.mp4`, the pace benchmark), improve, and reduce the time. The low-risk trim list (about 10 s) is ready in
`video-p2/TRIM-10S.md` (re-check its reel times against version one: the card section grew). Then: high-quality render of
every scene (most are standard-quality drafts), cover, caption, YouTube variant.
Known leftovers: in S9 "side" shots Mummy shows only as an arm + card at the right edge (art, would need a redraw); the him
singles in S7/S9 stand a little down the hall (half-frame rule; Sourabh may want them closer).

**New process (all saved):** `.claude/skills/reel-art/SKILL.md` (load before any image: plan table, pack images, parallel
tabs, never upload a wrong image, place characters by giving ChatGPT the empty background + correct reference, pose in words,
one prop one place, full-size checks + seam audit). Memory: Codex second brain, speaker on screen, continuity + physics review,
QuickTime playback check, part 1 pace benchmark, medium shot for emotional peaks, image generation rule.
Accounts: Plus "qyg7uh8ij" (cap ~40/day), free "TheGetch Jobs" profile in Chrome (2 to 3/day).

## 2026-10-07 ~9:10 PM update. START HERE.
Sound pass v3 accepted by Sourabh ("fine"): baseline join is now `video-p2/join_full_v3.sh` -> `out/p2-full-v3.mp4`
(notes `video-p2/sound-v3/NOTES.md`; room-sound trial in; ROOM=0 removes it). In progress: S9 song re-cut (min shot 1.2 s,
him per lyric line, her 3 reactions); S2 v8 (stay on the reflection through the inner voice, 8 face expressions
p2s2-refl-e1..e8 from the 9:18 PM art batch; back-view shot removed). 9:18 PM art batch: see REDRAW-2116.md.

## 2026-10-07 ~8:30 PM (session eighteen, usage limit). START HERE.
Latest full reel: `out/p2-full-v2.mp4` 2:51.00 (S1 v13 draft10, S2 v7c, S3 v7c, S4 v5c, S5 v3b, S6 draft8, S7 v7 draft6,
S8 draft6, S9 v4 draft5), A/V exact, join re-encodes. Done since: S2 line without "Almari", ChatGPT line ends "Perfect
nahi chahiye", dark monitors, lid stays fallen and visible, one katli, one spoon, smooth S8->S9 and song music, levels,
small "Part 2" pill removed; title font kept as is (Sourabh). Review v3 7.0.
LEFT (all need new ChatGPT images; free account "Thegetch Jobs" and Plus both capped this evening; NEVER upload a wrong image):
1. Mummy doorway panels (p2s7-mum-hand-v4 + the -v4 family): missing left hand, arm from chest (on HOLD by Sourabh).
2. Him ~3 m down the hall in her-view shots (S7 ~1:39/1:47/1:55, S9 start ~2:22): redraw nearer her door.
3. p2s6-tiptoe (both hands on plate, card in waistband) is DROPPED for now; p2s9-spoon-up dropped.
Open choices (unanswered): S9 song re-cut, S3 slower holds, S2 trim. Then: sound pass, final review, cover, caption, YouTube.

## PAUSED 2026-10-07 ~4:55 PM (session eighteen, usage limit; resume after 5:40 PM). START HERE.

Part 2 STORY v7 "THE CRASH" (script-roman.txt top block). Done and approved by Sourabh: hook S1 v13 draft9
(13.3 s, no flashback, no gasp; her call take L `media/voice/s1x/approved/`; narrator "Part 1 nahi dekha? Toh pehle wo
dekhiye..." + 0.6 s + "Ek ghanta pehle" take B `media/voice/s1n3/approved/narr-combo.wav`; clang `media/sfx/clang/`
clang-near/-through-door approved; clang gain set so it is not crushed). Crash in the HALL (S6), S7 v6 new door opening,
S8 kaju katli, S2 v7 (no walk-in). Full join `out/p2-full-v2.mp4` 2:49.87 via `video-p2/join_full_v2.sh` (now RE-ENCODES:
stream copy froze QuickTime after S1). Full review `out/REVIEW-full-v2.md` 6.5/10.
IN FLIGHT when paused (agents may have stopped mid-task; check their outputs/files, re-brief if needed):
- Art (free ChatGPT account, Chrome profile "Thegetch Jobs"): S3 room-search grid (p2s3-search-bed/-mattress/-desk/-lost),
  p2s6-tiptoe fix (plate floats, both hands behind back), p2s6-desk fix (lifts plate by the lid knob), lid REMOVED from the
  plate in every later S7/S8/S9 panel (lid stays fallen), one katli on plate in p2s8-two-take, S4 "Class 1/3" labels off,
  S9 ear-pull head seam, PHYSICS check (who holds what, would it work) on every S3/S6-S9 panel.
- S7-S9 builder: lid stays fallen (remove lid-back-on), 1.0 s pause before "Arre, koi baat nahi... busy the na tum",
  card jump S7->S8 (grin before palm), payoff photo-pose shot 2.0 s, smooth S8->S9 (no dead air), S6 clang +4 dB, S9 head
  part-warp check, then rejoin.
- S3 builder: S3 v7 with the room-search frames before the almirah.
- S5 doctor: `video-p2/s5/DOCTOR.md` (every broken image, expression, abrupt music in/out) + rebuild plan. Sourabh: S5 has
  many broken images and music jumping in and out; rebuild it.
- AGENTS STOPPED at the pause (art, S7-S9 builder, S5 doctor; killed mid-task, resume by SendMessage or re-brief). S3 v7 DONE (15.40 s, 4 room-search placeholders until art lands; join now 2:54.07; S9 music.py reads S3 length live). Art agent rule added: never upload the broken panel as reference.
- My own frame-by-frame QC of v2: shot sheets in scratchpad myqc/ (110 shots) not yet reviewed.
Still to get from Sourabh: his images #2 ("hand is missing") and #4 (a frame/scene to remove) did not arrive.
Open after that: sound pass with the reel-sound skill (was `docs/research/sound-skill-draft.md`) (distance per line, gentle limiter, cue sheet,
varied room-sound trial, speech peaks squashed 9 to 14 dB); optional S9 song re-cut / S2-S3 tighten / S7-S9 framing (his
call, asked but unanswered). Rules added today (memory): Codex second brain, parallel art tabs, image packing (4 per
grid, 6 to 8 small items per image), continuity + hands + physics review, QuickTime playback check, part 1 = pace benchmark.

## PAUSED 2026-10-07 (end of session seventeen). START HERE.

Full part 2 reel joined: `projects/everyday-ai-mummy-birthday-2-hi/out/p2-full-v1.mp4`, 2:58 (177.97 s, under the 3:00
cap), by `video-p2/join_full.sh`. Scenes: S1 v12 (29.70, new cold-open hook), S2 v6, S3 v6 (smile fix), S4 v5 (photo,
B/W flashback, her handwriting, inner voice), S5 v2 (ChatGPT live camera, the copy), S7 v5 (her door, new flat card,
the grin), S9 v3 (the song with changing faces + S11 narrator + approved end card). S6, S8, S10 do not exist.

**Sourabh's verdict:** HAPPY with the last scenes, especially the singing part (S9). NOT satisfied with the starting
hook and the story overall (the beginning). Next session: rethink the hook and the story start from scratch with him
(script first, text approved before any voice), then fine-tune. Do not change branch.

Still open: the S9 bright music pick (Heartwarming placeholder; candidates in media/voice/s9/music/listen.html); the
fine-tuning list below (sound design pass over the whole reel, his falling face on the S1 split freeze, Mummy's S1
expressions, S5 materials and writing shots, the S4 to S5 headphones); per-platform narrator line for the PART 2 title
(IG "Link a reel" button bottom left; YouTube Related video). Trim plan (`video-p2/TRIM-PLAN.md`) no longer needed for
length but useful for pace.

## 2026-10-06 night (session seventeen): CARD REWORK under way. START HERE.

Done this session (branch `reel/04-mummy-birthday`, P2 = `projects/everyday-ai-mummy-birthday-2-hi`):
- S7 her reply APPROVED: "Thank you, thank you beta!" bright (take F1), `P2/media/voice/s7/approved/beats/07-reply.wav`
  after `06-hb-cut.wav` (-4 dB, cut 0.9 s after "Mummy."). Rule: a mother never adds to a guilty son's guilt.
- S7 v3 plan (`video-p2/s7/STORYBOARD-v3.md`), art, v4 render `video-p2/s7/render/s7-v4.mp4` (52.7 s), joined
  `out/p2-s1-s7.mp4`. Strict review `video-p2/s7/review-3.md`: 7.5. My continuity check `video-p2/s7/CONTINUITY-CHECK.md`.
- Sourabh then rejected the CARD itself (it did not match the lock-screen photo; ribbon and opening made no sense at
  her door; "SOURABH 2-B" read as a code). New direction = "CARD REWORK" block at the top of `P2/script-roman.txt`:
  one flat white card, the photo's drawing redrawn, no ribbon, no opening, no writing; he holds it up at his chest like
  the photo. The photo's FACE (the gap-tooth grin) is the point, not the drawing.
- S4 inner voice APPROVED: take 2, `P2/media/voice/s4i/approved/thought.wav` ("Mummy ne... sab kuch sambhaal ke rakha
  hai. [sighs] Meri har ek cheez.").
- S5 v2 APPROVED (ChatGPT voice mode with the LIVE CAMERA; lines written for the story, Sourabh: no verbatim run
  needed): `P2/media/voice/s5/v2/approved/s5-audio.mp3` (14.8 s). Sanity run `P2/media/runs/2026-10-06-camera-card.md`.
- Proposed S4 photo beats (photo comes alive, her handwriting on the back, inner voice, contrast, the idea) written in
  the script as "S4 v2, THE PHOTO": WAITING for his yes (the memory flash is strikeable; needs a younger Mummy).
- Before posting: final narrator line for the PART 2 title per platform (IG: "Link a reel" button bottom left, so maybe "...link neeche hai"; YouTube: Related video). Approved for now: "...link description mein hai" (s1n take A).
- S1 v11 ("better", Sourabh 2026-10-07): `video-p2/s1/render/s1-v11.mp4`, 43.1 s. Flashback removed; cinematic silent
  PART 2 title with the narrator (s1n take A); one ring; prep removed (tap to answer kept); the class 2 photo ONLY on
  the opening lock screen, call screens show just "Neha". "Subah subah, sabse pehle." kept (decide at the full join).
  Joined `out/p2-s1-s7.mp4` 2:37.
- S3 v6 ("better", 2026-10-07): his smile removed in `p2s3-see-alm` and `p2s3-hurry` (worried, urgent). S1 to S3 joined: `out/p2-s1-s3-v4.mp4` (1:06).
- 2026-10-07: S8 (kaju katli) DROPPED and S10 (12:00) REMOVED (length; both to the movie version). S9 song approved (audio "Short 1", 20.5 s). After S9 only the S11 narrator close.
- S11 narrator close APPROVED (take 1, 9.4 s, `media/voice/s11/approved/s11-audio.mp3`): "(soft laugh) Sourabh ki kahani abhi baaki hai... Comment mein batao, aapne apni Mummy ko last gift kya diya tha? Aur follow karo." Starts over S9's laughter.
- APPROVED (to see it): S7 ends on the grin beat: he looks up, holds the card at his chest like the photo, shy grown-up grin, about 2 s.
- S10 new lock screen (Sourabh, 2026-10-06): NOT in the reel for now (length). Keep for fine-tuning and for the planned
  MOVIE cut (part 1 + part 2 + everything, no time limit): she replaces the old lock-screen photo with a new one of
  grown-up him holding the new card, then goes to sleep smiling. That is the movie's ending.

Next: once he answers, ONE director brief for S4, S5, S7 (plan together, build S4 -> S5 -> S7 one at a time with his
gates). Art first, once: the old card = exactly the card in `brand/characters/beta-class2-photo.png`; the new card = a
wobblier copy; one file each, reused in S4, S5, S7, S10. Carry over review-3 issues that survive: #1 palm (wider,
his smile hidden), #2 door vs mum-hand (hand side and dupatta drape differ, confirmed), #4 recognition reads as alarm,
#5 audio (reply -2 dB, dead stretch 37 to 44 s, piano entry). S5's duration changes, so S7's music continuation and the
join scripts shift; fix the S4 to S5 headphones jump while S5 is rebuilt. Art cost note: ChatGPT Plus has a daily image
cap (hit tonight; Sourabh upgraded his plan); API/rented-GPU test idea in `docs/ideas.md`.

## PAUSED 2026-10-06 evening (session sixteen), S7 mid-rework. START HERE.

S7 (her door, the card) script approved (script-roman.txt S7; drafts/critics in `P2/concepts/s7/`; research
`docs/research/tearjerker-reunion-craft.md`, `tearjerker-ads-analysis.md`). Audio approved: `P2/media/voice/s7/approved/`
("Voice breaks on 'Mummy' B"; no whisper). Built: `video-p2/s7/` (STORYBOARD.md, make_art.py, make_s7.py, mix, render
`render/s7-v2.mp4` 52.4 s), joined `out/p2-s1-s7.mp4`. Reviews `review-1.md` (7), `review-2.md` (8, far too lenient).
Kaju katli (S8) decision postponed by Sourabh.

**Sourabh's v2 feedback, ALL to do (he called v2 rubbish at 8/10; reviewer and I missed these):**
1. SPATIAL CONTINUITY: after the handover they must stay CLOSE in one continuous space. Today the cuts go POV card insert
   -> wide over-shoulder with her back at the door and him far away -> card again -> apart again. Re-plan shots from the
   handover to the palm so positions never jump (new close two-shot / her face panels with him near, card in her hands).
2. BEFORE "ye peeche kya chhupa rahe ho?": she notices; push in / insert on his hand hiding the card behind his back,
   THEN she asks.
3. NEW LINE: after his "Happy birthday... Mummy" she REPLIES first, THEN opens the card. Needs his audio approval.
   Recorded options in `P2/media/voice/s7/reply/` (each after his approved line): a = "Tumhein... yaad tha?" (a1 clean),
   b = "Thank you, beta." (guard "haan" bleeds into b1/b3, trim at the pause ~1.32 s), c = "Arre... yaad tha tumhein?"
   (c2, c3 clean). Next: listening page with a1, c2, c3, b1-trimmed; he picks; splice after beat 06 at a matching level.
4. Frames "not aligning" around the card opening: check every cut for pose/position jumps.
5. All review-2 issues: palm too small (new closer waist-up two-shot art); her reading face must hold back tears (lids
   low, lips pressed, inner brows up, no smile); "Happy birthday" beat -4 dB; click at the S5/S7 join (5 ms crossfade);
   card-open sfx much quieter + low-pass; recognition silence back to 1.5 s (clock tick); her concern face held ~1.3 s
   (cut right after "Sab theek hai"); knocks need a soft wooden thump under the tap; push onto the door during his wait
   (her silhouette must show a braid, not a bun); slow the fast push on him at ~21.8 s.
Process for next session: me first check spatial continuity across EVERY cut myself (positions, who is where, card in
whose hands), then director re-plans the end of S7, art agent, builder, a STRICT fresh reviewer told to check geography
across cuts. Show Sourabh only after I have checked it myself.

## Next session (written 2026-10-06, end of session fifteen; branch `reel/04-mummy-birthday`, NOT merged)

**Part 1 numbers (2026-10-05):** 2.3M views, 181.6k likes, 30.5k shares, 5,314 follows; account 309 -> 5,188 (Reading 3
in `docs/analytics.md`). Part 2 script came from those comments.

**Part 2 is built scene by scene (Sourabh: one scene at a time, he confirms script, then audio, then visual).**
Project `projects/everyday-ai-mummy-birthday-2-hi/`. Script (romanized, the source of truth, LOCKED notes per scene):
`script-roman.txt`; Hindi voice lines `script-hi.txt`; real AI run `media/runs/2026-10-05-card-no-glue.md`.
- DONE and approved: S1 (`video-p2/s1/render/s1-v7.mp4`, 49.2 s: her photo moment, his knock, the ring + PART 2
  freeze, her slow preparation, the lie, the B/W scold flashback, he walks back), S2 (`s2-v6`, his face in the black
  screen + his inner voice), S3 (`s3-v5`, confusion, hurried almirah search, the Neha and Sourabh boxes), S4 (`s4-v4`,
  the box: boat, elephant, the class 2 photo print, "Sourabh ka pehla card, Class 2", his face; no photo hug).
  Joined S1 to S4: `out/p2-s1-s4.mp4` (1:29) by `video-p2/join_s1_s4.sh` (one continuous music bed: Sad Trio +
  Unraveling strings, S1's end fade dropped; piano swells on two cuts kept on purpose).
- DONE: S5 = ChatGPT whispered + the fast card montage + a close-up of the finished card (old S6 merged; no scissors
  fall): `video-p2/s5/render/s5-v1.mp4` (21.1 s), approved 2026-10-06. Joined S1 to S5: `out/p2-s1-s5.mp4` (about
  1:50) by `video-p2/join_s1_s5.sh`. Note for S7: the card inside reads in three lines ("MUMY" / "I LUV YOU." /
  "SOURABH 2-B"); keep that layout when she opens it.
- NEXT: S7 (her door: the sorry he cannot say, "Aur ye peeche kya chhupa rahe ho?", the card), S8 (kaju katli), S9 (the
  song: lyrics still to write together, sarcastic and funny), S10 (12:00, her lock screen, smiling), S11 (narrator
  close). Show Sourabh each scene's script first. Start the new session at S7 (session sixteen).
- FINE-TUNING LIST (Sourabh, 2026-10-06: revisit all at the end, once the whole reel is joined):
  - SOUND DESIGN pass over the whole joined reel (Sourabh, 2026-10-07): the music bed, transitions between scenes,
    foley and room sound designed as one piece and better (levels, where music enters/leaves, silences, the S4
    inner voice sitting too low, the S9 bright cue). Plan it with a sound-design agent before mixing.
  - S1 v12 (2026-10-07): his face on the split-frame freeze must FALL (he heard her lie): one new face edit on
    `p2s1-hall-up2`. Her expressions through the call need work (the lie smile, the tired eyes, the drop). She is
    on SPEAKER on purpose (that is why we hear Neha): keep it.
  - S1: the five trims (opening 0.5 s, the prep 1 s, the hello gap 1 s, the hold after the smile drop 1 s, his hall
    walk 1.5 s); her hope face when the phone first rings in her room.
  - S5 (1): the materials are not all clearly shown under his whisper (wedding card, gift paper, ribbon only half in
    frame): add one quick shot of them all laid out on the rug.
  - S5 (2): the first whisper shot holds 5 s on one drawing.
  - S5 (3): in the writing shot the words appear on the left page while his pen rests on the right page.
  - S4: LINE CHOSEN (Sourabh, 2026-10-06): "Mummy ne... sab kuch sambhaal ke rakha hai. Meri har ek cheez." (his
    inner voice, low and breaking, S2 inner-voice settings), on the photo/card beat. Record and place it in fine-tuning.
  - S4 to S5 cut: his headphones jump from his neck to his ears (the script says he puts them ON): add a short
    "headphones on" beat or start S5 on that action.
  - Music: the piano swells on the S2 to S3 and S3 to S4 cuts (kept for now); S4 music choice (kept the bed).
- Length: about 2:52 estimated; trim S1 at the end (my 5 cuts list), maybe drop the narrator's ChatGPT line.
- Music: keep the current bed; a "fast emotional" test for S4 is in `video-p2/s4/music-fast/` (he kept the bed).
- Credits for the caption: Sad Trio (Kevin MacLeod, CC BY 4.0), Unraveling (Scott Buckley, CC BY 4.0), phone ring
  (Work With Sounds / Technical Museum of Slovenia, CC BY 4.0).

**How Sourabh wants the work run (2026-10-05/06):** one level of agents only (I launch every agent; none launches
its own); I check every output myself at full size before passing it on; after every review he sees the video, the
score and the issues and only then says what to fix; scores are not the final word. Art: 2x2 grids for new whole
panels, single edits for face/pose; one Chrome user at a time; held cards/photos/phones face the holder.

### Learnings so far: `projects/everyday-ai-mummy-birthday-hi/LEARNINGS.md`
Every session on reel four ADDS its learnings there (dated). When part 2 is posted, fold the whole file into the reel
skill and docs (Sourabh, 2026-10-03), then merge. Nothing goes only into chat.

### How part 1 v8 was built (reuse for part 2)
- Agents do the work (`video-v8/SCENE-BRIEF.md` is the builder brief): art agent (Chrome, fresh ChatGPT chat per batch,
  time cap, 2 to 3 tries per image), a builder per scene (no Chrome), a fresh reviewer per scene (show Sourabh only 8.5+),
  Sonnet for mechanical steps. Scene timing source: `video-v8/assemble.py` (edit gaps only) -> assembly.json.
- One reel-wide mix (`video-v8/mix/`: music.sh light "Touching Moments Two - Higher" crossfading into "Sad Trio";
  duck_expr.py; light_fill.py; foley.txt; mix.sh; slice.sh; always take the `.lock`). Final join lays one continuous
  mix-full.wav under the trimmed scene videos (HyperFrames changes per-scene audio levels).
- YouTube variant in `video-v8/yt/` (subscribe line, s8-yt.html) -> `out/final-youtube.mp4`.
