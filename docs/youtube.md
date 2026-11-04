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

## 2026-11-04: Nani vs Mummy part 1 compared; part 2 published

Studio numbers on 2026-11-04 (detail reports run through Nov 3). Full reading of why below; research on hiding weak
videos is in `docs/research/youtube-hiding-weak-videos.md`.

| | Nani (_Y3Nknv5CTI) | Mummy part 1 (oOBNoHsPHxQ) |
|---|---|---|
| Views | 832,770 | 1,332 |
| Non-subscriber share of views | 99.9% | 12.2% (159 views) |
| Stayed to watch | 64.3% | 75.5% |
| Still watching at 0:30 | 74% | 72% |
| Average viewed, all | 66.2% | 59.4% |
| Average viewed, non-subscribers | 66.2% | 66.3% |
| Average viewed, subscribers | 57.0% | 58.3% |
| Likes per 100 views | 3.2 | 9.6 |
| Shares per 1,000 views | 3.2 | 6.1 |
| Subscribers gained | +4.2K | 0 |
| Views, first two days | 536,622, then 261,122 | 1,105, then 196 |

Reading: the feed never widened Mummy to strangers (1,014 feed views, at least 855 of them subscribers). Retention ties
once split by audience; the lower all-viewer figure is the subscriber mix. Mummy's stayed, likes and shares are higher
on a small sample, and its 159 strangers are too few to judge. Studio does not show why it stalled. Candidates, none
proven: Nani is the exception (other Shorts 804, 997, 1,166, 1,332); length (2:21 vs 2:03, same watch time); Diwali
timing (Nani went up 8 days before Diwali; it still faded by Nov 3).

Copies check: old part 1 (tUDuV2YWA8k) is deleted, not private. 8 title searches found no copies of Mummy by others
(a retitled copy would not show). The re-upload is unlikely to be the main cause: the first upload also stalled (804)
and AC 16 and fridge, never re-uploaded, stalled at the same level. Not ruled out. Do not re-upload Mummy again.

Part 2 published by Sourabh 2026-11-04: https://youtube.com/shorts/retOcpCHRiM (`out/p2-final.mp4`, 2:11, from HF,
sha256 matches MEDIA.json). Title "Mummy ka birthday bhool gaye, aur ek ghanta bacha ho, toh kya karoge? 🎂 Part 2
#shorts"; Instagram caption with a part 1 link, full credits (Sad Trio, Heartwarming, Unraveling), Instagram handle;
cover as JPEG; not for kids, no paid promotion, AI use Yes, 10 tags, Hindi, Film & Animation. Checks: no issues. Parts 1
and 2 link each other (related video); part 1's description now links part 2. End card shows the Instagram handle
(burned in; left). Expect about 1K, mostly subscribers: it is an ending for part 1 viewers, not a reach test. Read it
at about 48 h. The real test is the next new standalone Short, under about 2:05, not already big on Instagram.

Monetization correction: only engaged views on public Shorts in the Shorts feed count, not total views. About 486K
through Nov 3, not 834K. The help page lists 10M views + 1,000 subscribers; our 3M + 500 subscribers + 3 uploads figure is
a lower tier seen on the en-GB page. Check Studio > Earn for which applies. YPP terms update from 2027-02-01.

Method: the Studio detail report URL is `/video/<id>/analytics/tab-overview/period-default/explore?entity_type=VIDEO&entity_id=<id>&time_period=4_weeks&explore_type=TABLE_AND_CHART&metric=EXTERNAL_VIEWS&granularity=DAY&t_metrics=EXTERNAL_VIEWS&t_metrics=ENGAGED_VIEWS&t_metrics=AVERAGE_WATCH_PERCENTAGE&dimension=SUBSCRIBED_TO_UPLOADER_STATE&o_column=EXTERNAL_VIEWS&o_direction=ANALYTICS_ORDER_DIRECTION_DESC`.
Swap `dimension` for `DAY` or `TRAFFIC_SOURCE_TYPE`; add `t_metrics=RATINGS_LIKES`, `COMMENTS`, `SHARINGS`. Read the table with
`document.querySelector('yta-explore-table').innerText`. The related video picker lists public videos only.
