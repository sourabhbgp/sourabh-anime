---
name: reel-analytics
description: Use when Sourabh asks for analytics or insights of @sourabh.anime: how a reel did, which reel works best, where or why viewers drop off, skip rate, watch time, completion, profile visits, follows, shares, saves, reach, non-follower reach, audience age, gender, country or city, best time to post, or what to learn from past reels before the next one.
---

# Reel analytics

Fetch live from Meta's official API when he asks, read it with the rules below, answer in chat. Nothing is
stored or scheduled. Lead with the answer and the number; mark anything under 48 h old as provisional.

## Fetch (live, read-only)

```
python3 scripts/ig_insights.py reels [--json]     # every reel: views, reach, skip %, avg watch, completion, rates
python3 scripts/ig_insights.py account --days 14  # per UTC day: views, non-follower %, reach, engaged, profile views, follows
python3 scripts/ig_insights.py audience           # age, gender, country, city shares; follower online hours in IST
python3 scripts/ig_insights.py comments <code>    # one reel's comments as JSON; read them, never paste raw Hindi in the terminal
python3 scripts/ig_insights.py raw {ig}/insights metric=views period=day ...   # anything else
```

Setup is done: app **sourabh-anime** (Facebook Login route, graph.facebook.com v26.0), Page token in
`.env.instagram`, permissions include `instagram_manage_insights`. Token and expiry: `insta-upload` skill.
After a new reel is posted, add its line (shortcode, name, MP4 length) to `REELS` at the top of the script.

## What each number means and how to compute it

| Question | Number | How |
|---|---|---|
| Is the hook working? | Skip % (`reels_skip_rate`) | Share of views gone in the first 3 s. Lower is better. Ours: 19 to 41 % |
| Where does the average viewer leave? | Avg watch s (`ig_reels_avg_watch_time` / 1000) | That second in the reel = where the average viewer is gone |
| How much of the reel is watched? | Completion % | avg watch s / reel length x 100 |
| Do people rewatch? | Views/reach | Above about 1.2 means replays or repeat showings |
| Is it worth sending / keeping? | Shares, saves, likes, comments, reposts per 1,000 reach | Divide by reach, never compare raw counts across reels |
| Is Instagram pushing it to new people? | Non-follower % (account, per day) | views by `follow_type`: NON_FOLLOWER / all (UNKNOWN included) |
| Profile visits and follows from a reel | Account `profile_views`, follows per day | Not available per reel in the API. Use the post day and the next 2 days; it is that reel only when no other reel is rising then. Profile visits per 1,000 reach = profile views / that day's reach x 1000 |
| Which reel works best? | Rank by completion %, skip %, shares/1k, then views | Views alone reward the reel Instagram pushed most, not the best reel |
| Who watches? | `audience` | Reached and engaged shares by age, gender, country. Proportions only: the sample is small |
| When to post? | Follower online hours (IST) | Post 1 to 2 h before the peak |

## Fresh reels: wait for reach to catch up

In the first hour, reach lags views (Time Heals trial, 2026-11-18: 1,064 views but reach 264, views/reach 4.0) and
skip % / avg watch come out wrong (it read 15.9 % skip, then 41.9 % once reach was 1,024). Do not read skip or avg
watch while views/reach is above about 1.5; say "reach still catching up" instead.

## Why does the video drop? (do it in this order)

1. **Hook:** skip % against our other reels. High skip = the first 3 s (first frame, first line, sound) did not stop
   the thumb.
2. **The leave point:** take avg watch s. Find what plays at that second from the reel's own files
   (`media/voice/timing.json`, `narration.json`, `SCENES.md` or `STORYBOARD.md`; or grab the frame:
   `ffmpeg -ss <s> -i <posted mp4> -frames:v 1 /tmp/f.png`). Name the beat and the line. Then say why: a slow line,
   a still frame, a scene that repeats, a story turn that came too late, the joke already landed.
3. **Long reels:** completion % matters more than avg seconds. Compare to the part 1 pace standard (R4 p1).
4. **Distribution:** daily views and non-follower %. The day reach falls toward 0 is when Instagram stopped pushing it
   (wait 48 h before saying so).
5. **Value:** shares/1k and saves/1k against our other reels. Read the comments for what landed or confused people.
6. **Answer:** where it drops (second, beat, number), the likely reason, 2 or 3 changes for the next reel.

## What the API cannot give (say so plainly, ask him for an app screenshot if needed)

- The **retention curve** (% still watching at each second). Only the Instagram app shows it: Reel > View insights.
- **Per reel:** profile visits, follows, follower vs non-follower split, traffic source (Reels tab, Explore,
  profile), audience age/gender. All account-level only, or app only.
- **Follower demographics** returned nothing on 2026-10-15 (reached and engaged did). Try again; do not call it gone.
- Account data is kept **90 days**; per-day windows must be UTC midnights (other windows count two days).
- Facebook-side numbers: our reels are not shared to the Facebook Page, so `facebook_views` errors. The Facebook
  retention graph would need the `read_insights` permission and only covers the Facebook audience: not added.

## After

If he wants it kept, add a dated reading to `docs/analytics.md` (no conclusions until many reels). Lessons for the
next reel go to the reel's `LEARNINGS.md`. Full research: `docs/research/instagram-analytics-data.md`.
