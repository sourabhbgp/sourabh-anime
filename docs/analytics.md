# Analytics

What the numbers say about our reels, and what we learn from them. A living document: every
check adds a dated reading, and the learnings get sharper (or get crossed out) as more reels come
in. Read it when picking or writing the next reel.

**Rule: no conclusions until we have many reels.** Everything below is a guess to test, not a law.

**Dates on everything:** every reading carries the date it was taken and each reel's posting date
and age; every learning carries the date it was written (and the date it was changed or dropped).

## How to read the numbers

- Source (since 2026-10-15): the official API, live, through the `reel-analytics` skill
  (`scripts/ig_insights.py`). It gives skip rate, average watch time, completion, rates per reach,
  daily non-follower share and audience. The retention curve and per-reel follows, profile visits
  and traffic source are only in the phone app: ask Sourabh for a screenshot.
- Compare reels by **rates per view** (shares per view, likes per view), not raw counts: a reel
  that is pushed further gets bigger counts on everything.
- Note the reel's age at each reading (19 h and 7 days are not comparable).

## Readings

### Reading 1: 2026-10-01 (three reels, account three days old)

| | Reel 1: fridge, old style | Reel 2: AC 16 | Reel 3: fridge remake, "Kuch bhi ki saza" |
|---|---|---|---|
| Posted | 2026-09-28 | 2026-09-29 | 2026-09-30 |
| Code | Dd1YqObzf8E | Dd4Av1eB_ID | Dd6VjCxPx7D |
| Age at reading | 3 days | 2 days | 19 hours |
| Views | 903 | 1,924 | 58,470 |
| Viewers | 806 | 1,673 | 47,295 |
| Non-followers | 97.1% | 98.3% | 99.9% |
| Likes | 27 (3.0%) | 48 (2.5%) | 1,781 (3.0%) |
| Shares | 16 (1.8%) | 13 (0.7%) | 2,016 (3.4%) |
| Saves | 3 | 1 | 269 (0.46%) |
| Comments | 0 | 0 | 18 |
| Profile visits | 2 | 1 | 63 |
| Follows | 2 | 1 | 63 |

Account on 2026-10-01: 79 followers. Watch time and skip rate: not yet collected (app only).

Comments on reel three (2026-10-01): almost all laughing emojis, plus "My mummy & me". Nobody answered the
comment question, and nobody asked about AI.

### Reading 2: 2026-10-03 about 2 pm IST (Instagram web; posting times from the reel pages)

| | Reel 1 | Reel 2 | Reel 3 |
|---|---|---|---|
| Posted (IST) | 28 Sep 19:54 | 29 Sep 20:20 | 30 Sep 18:00 |
| Views (account dashboard, 30 days) | 1.1k | 2.4k | 164,475 (138,856 viewers, 99.3% non-followers) |
| Reel 3 detail | | | 5,404 likes, 48 comments, 955 saves, 9,398 shares (5.7% per view), 331 follows |

Account: 309 followers, 165,716 views and 486 profile visits in 30 days. Reel 3 grew from 58,470 views at 19 h to
164,475 at about 68 h, so it kept being pushed for days 2 and 3 (web has no hour-by-hour views curve; the app may).

"Most active times" (followers, web) has data for Thursday 1 Oct only, in 3-hour slots labelled 12a to 9p: 136, 145,
136, 140, 66, 32, 66, 95. Read in IST that peaks at 3 to 6 am, which is not believable for an Indian audience; read as
Pacific time (IST = PT + 12.5 h) the slots become 12:30 pm to 12:30 am IST high (136 to 145), 12:30 to 9:30 am IST low
(32 to 95). The PT reading is my inference, not confirmed. Reel 3's visible comments (a sample) cluster at
11 am to 4:30 pm and 10:30 pm to 1:40 am IST, which fits the PT reading. The first comments came 4.5 h after posting.

### Reading 3: 2026-10-05 about 6 pm IST (reel four part 1, version C, about 48 h old; Instagram web)

| | Reel 4 part 1 (v C, DeCEQO_u4qh, 2:21) | Reel 3 (Reading 2, 68 h) |
|---|---|---|
| Views | 2,296,089 (1,791,863 viewers, 99.9% non-followers) | 164,475 |
| Likes | 181,590 (**7.9%** per view) | 5,404 (3.3%) |
| Shares | 30,553 (**1.3%**) | 9,398 (5.7%) |
| Saves | 11,414 (0.50%) | 955 (0.58%) |
| Comments | 2,244 (1,096 top-level read in full) | 48 |
| Follows | 5,314 (0.30% of viewers) | 331 (0.24%) |

Account: 309 followers (2026-10-03) to **5,188** (2026-10-05). 4 posts.

Comment timing (IST): first at 20:18 on 10-03 (2 h after posting), steady through the night, a big wave 10-04 07:00
to 13:00 (about 720 of 1,096), then almost none after 13:00 on 10-04. Watch whether views also flattened then.

What the 1,096 comments say (counts are keyword matches, rough):
- **"Main kabhi Saurabh nahi hoti/hota"** is the main reply (about 240 name him; top: "we are not Saurabh and we
  wouldn't want to be", 2.7k likes). People answered the reel's question by saying it is not them.
- **Anger at Saurabh** (about 110): slap him, chappal, "chullu bhar paani mein doob maro", plenty of abuse words. The
  character is hated, and he carries Sourabh's own name.
- **Sad** (about 320 with crying emojis, "rula diya", "I have only tears"). Many from people whose mother has died
  (1.7k likes on one), and mothers saying "mera beta bhi aisa hai".
- **Most liked comment (5.4k, 65 replies): "Phir bhi mummy ko beta hi pyara hota hai"**: the wallpaper shows only
  the son while the daughter (Neha) remembered. About a dozen more on son favouritism, and some on the husband
  ("pati kahan hai").
- **What they would do in the hour**: hug and say sorry (about 55), Blinkit/Zepto cake (about 35), feed her the kheer
  and kaju katli. One: "Kis kis ko laga Blinkit ka ad hai".
- **Part 2 asks** (about 50, "Iska part 2 aana chahiye warna unfollow"); one asks for downloads to be allowed.
- Laughs: "my mom is Saurabh" (216 likes), with replies saying it made them laugh mid-cry.
- Others: Gen Z and phone blame (about 20); Delhi viewers recognise the route ("Birla mandir ke paas rehti hu");
  narrator compared to Neelesh Misra; "What kind of grown man still plays video games".
- **AI: almost nothing.** One asks which tools made the video; no comment mentions Ask Maps or Google Maps.

### Reading 4: 2026-10-13 about 4 pm IST (Graph API, 5 reels)

| | DeO4Y9MNYS- | DeCEQO_u4qh | Dd6VjCxPx7D | Dd4Av1eB_ID | Dd1YqObzf8E |
|---|---|---|---|---|---|
| Caption first line | Mummy ka birthday bhool gaye, aur ek ghanta bacha ho, toh ky | Mummy ka birthday yaad hai, ya phone se fursat nahi? 💔 | Aaj dinner mein kya banega? Fridge ki photo ChatGPT ko dikha | AC 16 pe chalane se kamra jaldi thanda hota hai? 🥵 | Roz shaam ka sawaal: “aaj khane mein kya banau?” 😅 |
| Posted (IST) | 2026-10-08 17:30 | 2026-10-03 18:05 | 2026-09-30 18:00 | 2026-09-29 20:20 | 2026-09-28 19:54 |
| Age at reading | 4.9 days | 9.9 days | 12.9 days | 13.8 days | 14.8 days |
| Views | 214,673 | 3,223,416 | 313,948 | 41,680 | 26,026 |
| Reach | 161,219 | 2,536,640 | 259,924 | 37,744 | 21,640 |
| Likes (per view) | 29,317 (13.7%) | 248,219 (7.7%) | 11,640 (3.7%) | 1,168 (2.8%) | 620 (2.4%) |
| Shares (per view) | 1,714 (0.8%) | 42,782 (1.3%) | 17,641 (5.6%) | 480 (1.2%) | 167 (0.6%) |
| Saves (per view) | 1,583 (0.7%) | 16,372 (0.5%) | 1,806 (0.6%) | 129 (0.3%) | 70 (0.3%) |
| Comments (per view) | 135 (0.1%) | 3,099 (0.1%) | 84 (0.0%) | 7 (0.0%) | 4 (0.0%) |
| Total interactions | 33,179 | 316,309 | 31,629 | 1,820 | 874 |
| Avg watch (s) | 77.0 | 57.5 | 43.1 | 26.9 | 13.9 |
| Total watch time (h) | 3,612 | 41,200 | 3,169 | 265 | 86 |
| Link | https://www.instagram.com/reel/DeO4Y9MNYS-/ | https://www.instagram.com/reel/DeCEQO_u4qh/ | https://www.instagram.com/reel/Dd6VjCxPx7D/ | https://www.instagram.com/reel/Dd4Av1eB_ID/ | https://www.instagram.com/reel/Dd1YqObzf8E/ |

Account at reading: 7,400 followers.

Source: Graph API v26.0 media insights (avg watch converted from ms; total watch time in hours). Follows and profile visits per reel are not in the API.

### Audience 2026-10-13 (Graph API, timeframe this_month, a small sample only)

- Reached (about 1,470 in the sample): women 653, men 482, unknown 334 (58% women of known). Age 18-24 49%, 25-34 35%,
  35-44 11%, 45+ 3%, 13-17 2%.
- Engaged (63 in the sample): women 34, men 22, unknown 7 (61% women of known). Age 18-24 63%, 25-34 24%, 35-44 10%.
- follower_demographics returned empty breakdowns (all timeframes); last_30/90_days are no longer supported for
  reached/engaged. Read: the audience leans female but is mostly 18 to 34 (daughters more than mothers); confirm with
  the app's Audience tab.

### Reading 5: 2026-11-01 evening IST (Graph API, all 8 reels + trial; account 30 days; audience 30 days)

| Reel | Age | Views | Skip % | Avg watch s | Compl. % | Shares/1k | Likes/1k | Reposts/1k |
|---|---|---|---|---|---|---|---|---|
| R1 fridge | 34 d | 57,515 | 37.5 | 14.4 | 34 | 5.9 | 27.9 | 0.9 |
| R2 AC 16 | 33 d | 93,570 | 44.2 | 25.4 | 37 | 12.0 | 32.3 | 1.2 |
| R3 fridge remake | 32 d | 459,460 | 21.3 | 42.4 | 53 | **65.2** | 50.9 | 1.9 |
| R4 p1 birthday (sad) | 29 d | 5,247,845 | 27.3 | 59.0 | 42 | 16.2 | 102.0 | 2.6 |
| R4 p2 birthday | 24 d | 673,715 | **17.9** | 80.0 | **61** | 11.0 | **186.1** | 3.6 |
| R5 kurta | 19 d | 449,164 | 21.9 | 31.8 | 50 | 16.2 | 84.0 | 1.5 |
| R6 Agli Diwali (sad, no AI) | 9 d | **26,717,608** | 30.3 | 58.7 | 48 | 24.5 | 114.3 | **7.7** |
| R7 Nani ghost TRIAL | 49 h | 1,733 | 45.1 | 26.9 | 17 | 6.1 | 30.5 | 0.7 |

Day-window approximations (account per UTC day, post day + next day; no other reel rising): profile visits per 1k
reach R4 p1 ~42, R5 ~49 (R5 day 2), R6 ~4.5; follows per 1k reach R4 p1 ~2.7, R4 p2 ~2.6, R5 ~2.5, R6 ~1.8. Every
reel had a spoken "follow karo" ask, so the ask does not explain the gap. R4 p1 and R5 star the son "Sourabh" (the
creator's name); R6's hero is Nani and its reach was 20x wider and looser.

Audience (30 d): followers 50,236; age 25-34 36 %, 18-24 20 %, 35-44 20 %, 13-17 11 %; F 43 / M 34 / U 22; India 93 %;
Delhi 17 %. Reached: 18-24 37 %, 25-34 35 %, 35-44 11 %; F 43 / M 28. Followers skew older than the reached audience.
Unfollows went from ~25/day (to 10-22) to 160-280/day (since 10-24). Observations only, the window is dominated by R6.

Read (2026-11-01, guesses to test):
- The two reach hits are both an elder hurt by a family that chose its own convenience, ~2 min long, ~59 s average
  watch, likes/1k above 100. Funny reels top out near 0.46M even with the best shares/1k (R3).
- The "best" reels by completion and skip (R4 p2, R3, R5) are not the ones Instagram carried. Satisfying is not the
  same as spreading.
- Follow-ups serve fans and do not travel: R4 p2 674k (vs p1 5.2M); R7 died (normal post ~4k views in 2 h; trial
  skip 45 %, 17 % completion; trial = non-followers only, small sample).
- The AI angle has never shown in comments; R6 had no AI. R4 p1's Ask Maps beat cost nothing and the reel still hit.

### Reading 6: 2026-11-14 (Instagram API + Facebook and YouTube; R8 at ~4.5 days, R9 at ~7.5 days)

| Reel | IG views | Skip % | Avg watch s | Compl. % | Shares/1k | Likes/1k | FB plays | FB follows | YT views |
|---|---|---|---|---|---|---|---|---|---|
| R3 fridge remake | 616,404 | 20.6 | 42.5 | 53 | 67.6 | 46.8 | | | |
| R6 Agli Diwali | 28,303,238 | 30.4 | 58.5 | 48 | 24.1 | 114.7 | 91K (posted 11-01) | 128 | 834K |
| R4 p1 birthday | 5,888,245 | 27.1 | 58.9 | 42 | 15.9 | 102.9 | 92K (posted 11-05) | 271 | 1.6K |
| R8 Totli zabaan | 3,137,771 | 27.2 | 57.8 | 39 | 14.5 | 64.2 | 2.80M (same day) | 9,631 | 1.7K |
| R9 Anjaan aadmi | 38,367 | 36.1 | 13.8 | 47 | 3.1 | 28.7 | 35K | 56 | 4.1K |

Facebook from the sourabh-community DB (post insights, taken 2026-11-13); YouTube public counts (yt-dlp).
- Facebook page 739 to 10,530 followers in 4 days from R8 (IG gained ~3,700 in the same window). FB counts follows per
  post, IG only per day, so "about 3x" is rough. Late reposts (R6, R4 p1 weeks after IG) got ~90K; R8 same day 2.8M:
  guess, post FB the same day (one case).
- YouTube: 4,300 subs, flat since Nani. Nani 834K (799K in its first 48 h), every other Short under 5K, R8 included.
  Sourabh's guess: Nani rode Diwali timing; my read: feed-driven (95.8 % Shorts feed), timing a boost at most;
  R8 went Unlisted then Public 30 min later (possible weak first push). Untested.
- R9 (30 s comedy) was the weakest reel since R1/R2 on shares; one reel, with a wordless 3 s open.
- R8 likes/1k (64) well below R4 p1/R6 (103/115): first possible sign of tiredness with the sad-mother lane. One reel.
- R3 grew 34 % since 11-01 (long tail of a shared funny reel).
- R4 p2's best-ever skip/completion is mostly part-1 viewers (Sourabh): sequel numbers do not measure a format.

### Reading 7: 2026-11-15 ~20:40 IST (YouTube Studio; film 02 at 13.6 h, published 07:00 IST)

Question (Sourabh): has YouTube stopped pushing the channel after Nani? Studio, all "since published":

| Video | Views | Shorts feed share | Stayed to watch | Avg % viewed | Still at 0:30 |
|---|---|---|---|---|---|
| Nani Short (10-31 13:59) | 834K | ~96 % | 64.3 % | 66 % | 73.7 % |
| R8 Short (11-09 19:23) | 1.7K | 92.7 % | 79.9 % | 61 % | 72.0 % |
| R9 Short (11-07 07:40) | 4.1K | | 68.2 % | 88 % | |
| Film 02 long-form | 5 | 20 thumbnail impressions, CTR 10 % (2 clicks), avg 0:42, 0 push notifications | | | |

- No penalty found: film public, Notices empty, Claims "no claims, no impact to reach", not made for kids (set by
  us), "notify subscribers" ticked, all three feature tiers enabled, no YPP rejection.
- R8 held viewers as well as Nani (better stay, same 0:30 hold) but got ~2K feed impressions and was never widened.
  Studio does not show why. Retention on a small first batch is not proof the batch was "good" by YouTube's measure.
- Audience: 100 % new viewers, 0 % casual/regular, 0.6 % of watch time from subscribers, "subscribers with
  notifications: not enough data". The 4.3K subs are drive-by subs from one Short; there is no audience to seed
  long-form (inference). 21.5 % of watch time on TV (Nani).
- Film 02 retells the story whose two Shorts here got 1.6K and 299.
- Instagram success has not transferred to YouTube once (R4 p1 5.9M IG vs 1.6K YT; R8 3.1M vs 1.7K).

### Reading 8: 2026-11-18 ~9 PM IST (reel ten "Time Heals", trial at ~5 h; app retention curve)

- First post Df4BYGnpcQO (1:28 PM, far wide opening): skip 43-47 %, avg 15.5-19.3 s; deleted ~3:45 PM.
- Trial Df4VH8itQuh (4:21 PM, opens on his face + plea; shared to followers and Facebook ~7-8 PM): 3,412 views, skip
  45.9 %, avg 19.8 s of 140 (14 %), shares 2.5/1k (our lowest), saves 5.0/1k, likes 52.5/1k, 1 comment. Curve: 54 % at
  0:03, ~22 % at 0:10, ~15 % at 0:20, ~8.5 % at the end. Viewers 38 % followers after sharing.
- Diagnosis (independent Fable, `projects/thoda-waqt-hi/FABLE-WHY-NOT-WORKING.md`): genre (breakup, not family), no
  question and no words for 27 s, the other person never shown, cover and caption gave the ending away.

### Reading 9: 2026-12-04 ~10:30 AM IST (Graph API, all 12 reels on the account; Poora at 40 h, provisional)

| Reel (type) | Age | Views | Reach | Skip % | Avg s | Len s | Compl. % | Shares/1k | Saves/1k | Likes/1k | Comments |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R6 Agli Diwali (sad) | 42 d | 28,858,468 | 22,700,626 | 30.4 | 58.4 | 122.0 | 48 | 24.1 | 5.7 | 115.2 | 34,945 |
| R4 p1 birthday (sad) | 62 d | 6,584,692 | 4,944,775 | 26.8 | 59.3 | 140.8 | 42 | 15.7 | 6.9 | 105.1 | 5,670 |
| R8 Totli zabaan (sad) | 25 d | 3,898,815 | 3,165,596 | 27.1 | 58.4 | 149.7 | 39 | 15.5 | 3.0 | 65.2 | 2,919 |
| R13 Poora (sad) * | 40 h | 2,828,876 | 2,019,934 | 27.6 | 54.2 | 129.5 | 42 | 12.5 | 5.0 | 119.4 | 4,036 |
| R4 p2 birthday (follow-up) | 57 d | 901,703 | 656,274 | 17.6 | 81.1 | 131.2 | 62 | 10.8 | 8.7 | 189.2 | 519 |
| R3 fridge remake (funny) | 65 d | 702,053 | 566,990 | 20.6 | 42.5 | 79.7 | 53 | 66.2 | 6.9 | 46.3 | 188 |
| R5 kurta (funny) | 52 d | 500,947 | 419,899 | 23.3 | 31.0 | 64.0 | 48 | 14.9 | 3.7 | 78.8 | 138 |
| R2 AC 16 (funny) | 66 d | 112,329 | 95,368 | 44.0 | 25.3 | 68.4 | 37 | 11.0 | 3.8 | 31.3 | 15 |
| R1 fridge (funny, old style) | 67 d | 66,759 | 55,610 | 37.7 | 14.5 | 42.7 | 34 | 5.6 | 2.9 | 28.0 | 14 |
| R9 Anjaan aadmi (30 s comedy) | 28 d | 62,349 | 47,116 | 45.5 | 12.3 | 29.6 | 42 | 3.8 | 1.5 | 25.6 | 5 |
| CS01 Naya Boss TRIAL (kid comedy) | 7 d | 31,317 | 20,828 | 36.5 | 20.9 | 45.9 | 45 | 3.9 | 4.2 | 57.7 | 14 |
| R10 Time Heals TRIAL (romance) | 16 d | 23,636 | 17,855 | 50.7 | 22.2 | 139.9 | 16 | 5.3 | 6.0 | 42.9 | 11 |

\* Under 48 h. R7 Nani ghost trial (DfHvknKOuh_) is no longer on the account (not in the media list). Follows are
account-only (see below; R4 p1 ~2.7 per 1k in Reading 5). Followers
59,608 (2026-12-04) vs 55,314 (2026-11-18, STATE) and about 55.0K on 11-14 (back-computed from daily net follows).

- Before Poora the account was fading: net follows +157/day (11-12) to about 0 (12-01), daily views 198K to 56K.
  Poora alone added +2,941 net in its first 10.6 h (UTC day 12-02): 2.27M views that day, 685K on 12-03.
- Poora sits in the R4 p1 / R8 band on every rate (skip 27.6, completion 42, shares 12.5/1k) with the highest
  likes/1k (119) and comments/1k (2.0) of any reel. Not R6 level on shares (24/1k). Launch curve = R8, not R6
  (account views, post UTC day then next day): Poora 2.27M then 0.68M; R8 2.11M then 0.94M; R6 13.2M then 8.5M.
  Post-day follows per 1k reach: Poora 1.8, R8 1.2, R6 1.6. Provisional until 7 d.
- All four sad family hurt reels passed 2.8M; no other type has passed 0.91M (8 reels). Every reel under 30 % skip
  is a family reel at home.
- The Chhota Sourabh trial missed its own bar: skip 36.5 % (bar 30), completion 45 % (bar 45, borderline), shares
  3.9/1k (the hits 12 to 24, R3 66). Post day follows 150 = no lift over the baseline. One trial, non-followers.
- Low-share types (under 6/1k): R9 short comedy, CS01 kid comedy, R10 romance, R1. Shares stay the cleanest split
  between what spreads and what does not.

### Reading 10: 2026-12-23 14:44 IST (Graph API; Kitne aaye? at 29 h, provisional)

| Reel | Age | Views | Reach | Skip % | Avg s | Shares/1k | Saves/1k | Likes/1k | Comments/1k |
|---|---|---|---|---|---|---|---|---|---|
| R16 Kitne aaye? (posted as trial) | 29 h | 40,895,198 | 27,755,041 | 23.5 | 57.9 (41 % of 141.8 s) | 10.8 | 6.7 | 97.2 | 0.5 |
| R14 Darwaza | 14 d | 48,764,465 | 34,934,217 | 25.1 | 52.8 | 14.4 | 4.2 | 91.1 | 1.3 |
| R13 Poora | 21 d | 4,146,077 | 2,899,120 | 30.3 | 51.1 | 12.6 | 5.2 | 118.4 | 2.0 |
| R6 Agli Diwali | 61 d | 30,930,716 | 24,514,081 | 30.4 | 58.3 | 23.7 | 5.6 | 114.3 | 1.5 |

- Kitne aaye? passed the trial bar easily (skip 23.5 % against our 27 to 35 %). On 2026-12-23 it already shows on the profile grid and reads
  is_shared_to_feed=true: shared to everyone by him or by Instagram, not confirmed. Followers 161,142.

### Reading 11: 2026-12-24 ~11:50 IST (Graph API, provisional)

| Reel | Age | Views | Reach | Skip % | Avg s | Shares/1k | Saves/1k | Likes/1k | Comments/1k |
|---|---|---|---|---|---|---|---|---|---|
| R17 website promo | 21 h | 198,880 | 145,027 | 36.4 | 8.8 of 22.8 | 4.4 | 8.7 | 24.3 | 0.4 |
| R16 Kitne aaye? | 50 h | 43,401,756 | 29,596,938 | 23.8 | 57.6 | 10.8 | 6.6 | 96.8 | 0.5 |
| R14 Darwaza | 355 h | 48,974,354 | 35,129,293 | 25.1 | 52.7 | 14.4 | 4.2 | 90.9 | 1.3 |

- Followers 161,978. On 2026-12-22 the account gained 41,557 follows on 38.5M views, about 1.1 per 1,000 views.
- R17: about 9 of 52 comments ask for the link.
- Outside check: @kavya.ki.kahani.official (17 days old, AI family stories) has one reel at 53.3M views in about 18 h, its next best at 110K,
  and 59,347 followers: at most about 1.1 follows per 1,000 views, the same as ours. Viewers follow the story, not yet the maker.

## What we learned so far

Each item: date written. When a later reading changes one, add the new date and what changed.

1. **[2026-10-01]** **Shares decided reach, not likes.** Likes per view were about the same on all three (2.5 to
   3%), so people enjoyed each reel about equally. Shares per view were not: reel three got 3.4%,
   more shares than likes (rare), and Instagram pushed it to 47k strangers. Watch shares per view
   as the main number.
2. **[2026-10-01]** **Why reel three was shared (Sourabh's read):** the story turns around at the end.
   Mummy made the rule ("whoever says kuch bhi cooks"), and in the end Mummy herself says "kuch
   bhi" and gets caught by her own rule. It is very funny, and it happens in almost every Indian
   home, so people relate and send it to their own family ("My mummy & me"). Relatable home moment
   + a twist where the rule-maker gets caught = the thing to try again.
3. **[2026-10-01]** **How the reel is made matters a lot.** Reels one and three have the same plot. The remake
   (lip flap, emotion in every line, only the needed characters, quick panels, a payoff twist)
   took shares per view from 1.8% to 3.4% and views from 903 to 58k. The reel skill's standard is
   working.
4. **[2026-10-01]** **A share ask alone is not enough.** All three reels ended with a share ask. Reel three's
   ("share with your home's kuch bhi person") named a person everyone has, which may help; the
   story is what made people want to send it.
5. **[2026-10-01]** **The useful fact is a bonus that still lands:** 269 saves on reel three. Funny first, one fact
   second, holds.
6. **[2026-10-01]** **Weak spot: followers.** 63 follows from 47k viewers (0.13%). Everyone who visited the profile
   followed, but very few visited. People laugh, share and scroll on. Ideas to test: a recurring
   series feel (same family, "next episode" promise), more posts on the profile, a clear reason to
   follow at the end.
7. **[2026-10-01]** **Reel two (AC) was the weakest on shares (0.7%).** A family argument, but less of a "this is
   exactly my house" moment and no rule-maker-gets-caught twist. One data point only.

8. **[2026-10-05]** **Sad story: huge likes and follows, few shares.** Part 1 got 2.4 times reel three's likes per
   view and slightly more follows per viewer, but a quarter of its shares per view, and still reached 14 times the
   views. Learning 1 needs a change: shares are not the only thing that drives reach (likes, and probably watch time,
   count too). Funny gets shared; sad gets liked, commented and followed. One sad reel only.
9. **[2026-10-05]** **The audience took it personally.** They hate Saurabh, side with Mummy, and read a son-vs-daughter
   story into it. Part 2 owes them the payoff they are asking for (he makes it right) and has a live thread to handle
   with care (Neha remembered, the wallpaper shows only him).
10. **[2026-10-05]** **The AI angle did not land.** Zero comments about Ask Maps. The story carried the reel; the AI
   fact was invisible in the comments.

11. **[2026-11-01]** **Relatable emotion is the engine (Sourabh's read, agreed).** R6 went viral because most homes
   are like that, and emotion is easy to trigger. Not relatable alone: "kuch bhi" and the kurta were relatable but funny
   and stayed under 0.5M; the two hits add a hurt that costs someone (an elder waiting, a family that chose itself).
12. **[2026-11-01]** **Account age did not gate reach.** 97 to 99 % of every reel's views are non-followers. R4 p1 hit
   5.2M at ~309 followers; R7 died at ~45K. The content decides.
13. **[2026-11-01]** **Baseline, not cap.** A normal good reel now = about 450K to 650K views (R3 459K, R5 449K, R4 p2
   674K); for a 1-month-old account that is very good (Sourabh). The millions are rare hits on top. Do not chase them
   reel by reel, but pick ideas that CAN go big (relatable emotional family stories).
14. **[2026-11-01]** **Judge a reel by what we control:** skip under 25 % (hook), completion over 45 % (story), follows
   per 1k reach over 2 (growth). Views are mostly Instagram's choice.
15. **[2026-11-01]** **AI only when natural** (Sourabh): no forced AI beat; zero comments ever mentioned AI and R6 had
   none. Open: the bio still says "Learn AI through stories".
16. **[2026-11-01]** **Followers come when the creator's family is the hero.** Profile visits per 1k reach: R4 p1 ~42,
   R5 ~49 (son "Sourabh" is the hero) vs R6 ~4.5 (Nani is the hero). Every reel had "follow karo", so the ask is
   not the difference.

17. **[2026-11-18]** **Family drama is the engine; a breakup is a different audience** (reel ten, Sourabh's read,
   agreed). The only romance reel had our lowest shares (2.5/1k vs 15 to 24 for the hits) and 46 % skip with two
   different openings. Every reel under 31 % skip opens on a mother or grandmother at home. Romance, if ever, runs as
   its own short trial series, never on the main line. One reel; the new anime look is a confound.
18. **[2026-11-18]** **The first 30 s need a question and words.** Hits: both people and their bond by 2 s, the wrong by
   5 s, a question only the ending answers, never more than ~8 s without a word. Reel ten: 27 s without a word, no
   question; 85 % gone by 0:20. A face and a line on frame 0 alone did not fix it (tested).
19. **[2026-11-18]** **Never tell the ending in the cover or caption.** "TIME HEALS" + "sab theek hone lagta hai" answered
   the only question the film had.

## To test in the next reels

Added 2026-10-01.

- A relatable everyday Indian-home moment with a twist on the person in charge (does it repeat?).
- Shares per view at 24 h and 7 days for every reel.
- Something that turns viewers into followers (series name, episode promise).
- Ask Sourabh for average watch time and skip rate from the app for each reel.

## Log

| Date | What was done |
|---|---|
| 2026-09-28 | Reel one posted (fridge, single narrator, old style) |
| 2026-09-29 | Reel two posted (AC 16, Papa, Mummy, Beta) |
| 2026-09-30 | Reel three posted (fridge remake "Kuch bhi ki saza", lip flap) |
| 2026-10-01 | Reading 1 taken from Instagram web insights for all three reels; learnings 1 to 7 written, with Sourabh's read of why reel three went viral; this document started |
| 2026-10-03 | Reading 2: reel 3 at 164k views; one day of follower active times; comment times; posting-time guess (6 pm IST) |
| 2026-10-03 | Reel four part 1 posted on Instagram about 3 pm IST (version B, 2:07, DeBr2TXNRA2); YouTube version A live since 2026-10-02 night |
| 2026-10-03 | Version B had about 12 s average watch (Sourabh, app); he deleted it. Version C (spoon hook in front, 2:21) posted about 6:15 pm IST: DeCEQO_u4qh. Compare its average watch and 3 s hold with B's 12 s |
| 2026-10-05 | Reading 3: reel four part 1 v C at 2.3M views, 30.5k shares, 5,314 follows; all 1,096 top-level comments read; learnings 8 to 10 |
| 2026-10-08 | Reel four part 2 posted on Instagram 5:30 PM IST, normal post (DeO4Y9MNYS-, 2:11, final v3d); posted by Claude in Chrome on Sourabh's instruction |
| 2026-10-13 | Reading 4 (Graph API, ig_insights.py): DeO4Y9MNYS-, DeCEQO_u4qh, Dd6VjCxPx7D, Dd4Av1eB_ID, Dd1YqObzf8E |
| 2026-10-13 | Reel five (Navratri kurta, 64 s): first post 5:34 PM IST (Debw6D0Douq, sent as trial, went out normal, no designed cover) deleted; reposted 5:40 PM IST as a normal reel with the designed cover: DebxpeVD1oh |
| 2026-10-23 | Reel six "Agli Diwali" posted on Instagram ~4:35 PM IST, normal post (De1Ztc8NJf2, 2:02, cover B), 16 days before Diwali (Sourabh's call, a second Diwali reel planned); API upload failed on Meta's side (transcode), posted by Claude in Chrome on Sourabh's instruction |
| 2026-10-30 | Reel seven "Nani ghost" (horror-comedy follow-up to reel six, 2:35) posted on Instagram ~4:25 PM IST, normal post (DfHabF9BgC8, cover X: night, light suspense, no horror), via desktop Chrome on Sourabh's instruction |
| 2026-10-30 | Reel seven deleted by Sourabh ~6:30 PM IST after ~2 h: about 4,000 views, ~100 likes, 0 comments (lowest early numbers so far; insights lost with the delete). Same video, cover and caption re-posted as a TRIAL reel from the phone app that evening; read at 48 to 72 h |
| 2026-11-01 | Reading 5 (all reels, API) and learnings 11 to 16 with Sourabh: relatable emotion, baseline 450-650K, judge by skip/completion/follows, AI only when natural |
| 2026-10-31 | Trial DfHvknKOuh_ at 18 h (provisional, non-followers only): 1,631 views, 1,398 reach, skip 45.5 % (worst yet), avg watch 25.8 s = 17 % of 2:35 (leaves just after the ~21 s wordless dream hook, in S2), shares 6.4/1k, 0 comments. Final read due 2026-11-01/02 |
| 2026-11-14 | Reading 6 (IG + FB + YT): Facebook 739 to 10.5K followers from R8; YouTube flat except Nani |
| 2026-11-07 | Reel nine "Anjaan aadmi" (DfZg3n7Mp2G, posted 2026-11-06) at 15 h: 22,593 views, skip 29.5 %, avg watch 15.2 s |
| 2026-12-04 | Reading 9 (API, all 12 reels): Poora 2.83M at 40 h in the sad-hit band; Chhota Sourabh trial missed its bar; followers 59,608 |
| 2026-12-10 | Darwaza (reel 14 trial) at ~27 h, copied from the session notes, not fetched again: 38.2M views, skip 23.2 %, avg watch 55.0 s, shares 13.9/1k; account 100,399 followers. Needs a full reading (reel-analytics) |

## 2026-10-02: reel four part 1, hook question (to read on 2026-10-04)

- Sourabh's feedback right after the YouTube publish: "we do not have a strong hook; in the first three seconds we
  did not put something important; if people give it time they will like it."
- Opening as published on YouTube (shorts/tUDuV2YWA8k): wall calendar with a drawn heart, calm narrator context line.
  The strongest image (her in the dark with his class 2 photo) comes only at 1:22.
- Proposed test: Instagram version opens with a 2 to 3 s flash-forward of that S6 moment plus the cover line, YouTube
  keeps the calendar opening. Read: YouTube "stayed to watch" vs "swiped away", average % viewed; Instagram skip
  rate and 3 s hold. No conclusion from one pair; log it.
- 2026-10-03: test dropped. Three hook openings were built (his scold as a flash-forward; wishes then the scold; the
  kitchen version) and Sourabh rejected all three, so Instagram gets the same calendar opening. The Instagram cut
  (version B) is 7 s shorter: the Ask Maps scene drops the birthday wish (he felt viewers read it as filler). So the
  YouTube vs Instagram numbers compare a 21 s vs 14 s S2, not a hook; still no conclusion from one pair.
| 2026-11-09 | Reel eight "Bai...tho" short version (2:29.7) posted ~6:20 PM IST as a normal reel via desktop Chrome: DfhYOhANsIk. Cover A2 (her sad face, "Woh bas ek shabd kehna chahti thi..."), narrator CTA share/comment/follow with on-screen text buttons. Facebook/YouTube on hold until the first hours' numbers |
| 2026-11-18 | Reel ten "Time Heals" (Thoda Waqt, 2:30.7) posted 1:28 PM IST from Edits as a normal reel (Df4BYGnpcQO, cover "TIME HEALS"). Skip 43 % (50 min) > 39 % > 47 % (1 h 20, first non-follower batch, our worst) > 45 % (1 h 40); avg watch 15.5 > 19.3 s (completion ~13 %); saves 7 to 10/1k, comments 4 to 7/1k (our best). Last read 3:08 PM: 2,190 views, 1,361 reach. Deleted by Sourabh ~3:45 PM (about 2 h 15 min). Diagnosis: far faceless wide on frames 0 to 3 s, first line mixed far and quiet, ~26 s with no line after 14 s. Re-cut "HOOK1" (opens on his plea, first 6.57 s cut) to go out as a TRIAL reel first |
| 2026-11-18 | Reel ten TRIAL "TIME HEALS TRIAL" (2:19.9: opens on his plea, first 6.57 s cut, silent stretch -4.2 s) posted 4:21 PM IST from Edits as a TRIAL reel, manual graduation: Df4VH8itQuh. Read at 24 h |
| 2026-12-02 | Reel 13 "Poora" (burnt tiffin, 2:09.5; copied frame by frame from an AI reference reel, made Indian) posted on the evening of 2026-12-02 as a normal reel (not a trial), cover A ("Roz tiffin jal kyun jaata hai?"), caption `projects/reel13-story-copy/CAPTION.md`, no narrator, CTA text pills only. No numbers yet: read at ~24 h with reel-analytics |
| 2026-12-22 | Reel 16 "Kitne aaye?" (exam pressure, 2:21.8) posted ~10:10 AM IST from Edits as a TRIAL reel, cover push-A ("Jao yahan se!"), caption 1 without #AIjugaad. Read at 29 h: Reading 10 |
| 2026-12-23 | Reel 17 website promo (22.8 s) posted 2:50 PM IST by API as a normal reel (DhSSskuBqsj), cover "Ye videos kaise banate ho?", AI label on, same video as a Story. Judge by profile and website visits, not views. Read at 24 to 48 h |
