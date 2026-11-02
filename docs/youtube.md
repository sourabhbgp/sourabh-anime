# YouTube @thesourabhanime

Brand Account "Sourabh Kumar" (ID UC6JqCn5_hmCc8SjBTrWXadA) under his Google login. Switch to it
at youtube.com/channel_switcher before opening Studio (Chrome may be on another channel).

## 2026-10-22: reset for the new lead

- The 3 Shorts (AC 16, fridge dinner, Mummy birthday; 804 to 1,166 views) set to **Private**, not
  deleted, so they can come back. No long videos existed.
- Profile picture = `brand/characters/lead/profile/pfp-final-dusk-violet.png` (local only, 1254 px): the
  lead's mischief grin in his LOCKED outfit (navy ringer tee, mustard crew collar; an earlier version wrongly had a
  collared shirt), redrawn in ChatGPT from a head-only crop + the outfit fit ref
  (`lab/open-image/train/lead/data-v2/39.png`), background recoloured locally (`recolor2.py`) to a violet-to-pink
  dusk gradient matching the banner sky. Rejected: glow behind the head (halo), orange/mustard (same tone as skin),
  cool grey (dull). YouTube only; Instagram unchanged. Upload as made: cropping in cuts the hair.
- Banner = `banner-rooftop-2560.png` (ChatGPT `banner-A2.png`, anime-upscaled with ~/tools/realesrgan, 2560x1440):
  the lead sitting on a rooftop parapet at dusk, kites, no text, no other people (his call: claim nothing yet).
  Phones, tablets and computers show only the middle 1546x423 (phone) strip, so his face must sit in the vertical
  middle; check every banner with `screens.py` (four-screen mock) before uploading. A lying-along-the-wall
  version fit fully in the strip; he chose sitting (cut at the hips on phones, face visible).
- Name "Sourabh" (character only; was "Sourabh Kumar"; name changes are limited to two per 14 days). Handle
  stays @thesourabhanime (he tried, no other handle is available). Description (English, mystery, he wrote the
  idea): "Who is Sourabh? / Subscribe to find out. / Also on Instagram: @sourabh.anime". Never spell out the
  gold eye or the birthmark: viewers should notice them. Instagram untouched.

- Instagram @sourabh.anime: YouTube link added to the bio links (title "YouTube") by Sourabh in the app on
  2026-10-22. Instagram web cannot edit links ("only available on mobile"), and Chrome may be signed into his
  personal account (sourabh.kr__): check before any Instagram action. Nothing else on Instagram changed.

Open: no videos are public, so the channel is empty for Instagram visitors. Next: a short teaser of Sourabh as
the channel trailer, then long-form when ready. Merge this branch into main when he decides.

## 2026-10-31: reel six as a Short (draft)

Sourabh's call (a test of how a story reel does on YouTube): reel six "Nani ke diye" uploaded by Claude in Chrome as a
draft, saved as private, NOT published (he publishes himself). https://youtube.com/shorts/_Y3Nknv5CTI . Title "Har
Diwali Nani ka ek hi sawaal 🪔 #shorts", description = the Instagram caption + music credit + Instagram handle, custom
thumbnail = cover B (`cover/cover-yt.jpg`), not made for kids, no paid promotion, AI use = Yes (label, same as the
Instagram AI label), 10 tags, language Hindi, category Film & Animation, no related video, no subtitles. Checks: no
issues. Visibility set to Public; stopped at the Publish button for him.

## 2026-11-02: Nani Short went viral; why (Studio, since publish)

Nani (published 2026-10-31): 799,003 views, +4.1K subscribers, 567 comments in about 48 h. Traffic: Shorts feed 95.8%,
YouTube search 3.1% (generic terms only: "shorts", "short video"), channel pages 0.3%, external 0.3% (mostly WhatsApp),
other 0.5%. Stayed to watch 65.3%, average view 1:22 of 2:03; Studio flags the intro as holding viewers longer than usual.
Reading: the feed's test audience stayed, so the feed kept widening it. Tags and search were not the cause. The three
old Shorts (~1K each) differed in setup too (no `#shorts`, AI label No, category Education, empty channel), but those
fields do not explain a 95.8% feed share; the opening seconds and the story do. One video: no rule yet.

## 2026-11-02: Mummy ka birthday part 1 re-uploaded with the new hook

Sourabh deleted the old part 1 Short himself (tUDuV2YWA8k, calendar plus narrator opening, 804 views, weak hook).
New upload = Instagram version C, spoon-drop hook and rewind (`out/final-instagram-c.mp4`, 2:21, pulled from HF into a
scratch folder, sha256 matches MEDIA.json): https://youtube.com/shorts/oOBNoHsPHxQ . Saved as Private; Sourabh checks
and publishes. Title "Mummy ka birthday yaad hai, ya phone se fursat nahi? 💔 Part 1 #shorts"; description = Instagram
caption + full Kevin MacLeod CC BY credit + "Instagram: @sourabh.anime" + hashtags; thumbnail = `cover/cover-youtube.png`
as JPEG (the PNG is 2.28 MB, over YouTube's 2 MB cap); not for kids, no paid promotion, AI use Yes, 10 tags, Hindi,
Film & Animation. Checks: no issues. Same setup as Nani, so if it stays low the difference is content, not settings.

How to upload a big file by Claude in Chrome: the extension's file_upload caps at 10 MB. Serve the folder on
127.0.0.1 with `Access-Control-Allow-Origin: https://studio.youtube.com` and `Access-Control-Allow-Private-Network:
true`, open Create > Upload videos, then in page JS fetch the file, wrap it in a File, find the `input[type=file]`
(search shadow roots too), set `.files` from a DataTransfer and dispatch `change`. Same for the thumbnail input
(`accept` image/jpeg,image/png). Type the description after the title's hashtag suggestions close, and check it landed.
