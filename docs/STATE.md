# State

Updated 2026-10-06 (session fifteen: part 2 S1 to S4 built; see Next session). Earlier: 2026-10-03 afternoon (end of session thirteen: reel four part 1 LIVE on Instagram and YouTube; next is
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
