# When can a reel be judged? (hours, views, the retention curve) 2026-11-18

Question (Sourabh): after how many hours and how many views do the skip rate and the retention (decline) curve mean
something?

## What the web says (no official Meta number exists)
- No published threshold. Meta does not say how many views make skip rate or the retention chart reliable; the API
  returns skip rate as null until "enough" views (threshold unpublished).
- Common advice: judge a normal reel at **48 h** (early viewers are mostly followers; the curve changes once strangers
  see it); some say metrics settle ~48 h; one calls fixed-hour rules folklore. Trial reels: results after ~24 h;
  Instagram may auto-share a trial to followers based on its first 72 h.
- Benchmarks are weak (blog guesses: skip under 25 % good); better to compare with your own reels.
Sources: creatorflow.so/blog/instagram-reels-retention-graph, socialk.it/en/blog/instagram-reels-analytics-explained,
crownmediacreative.com/keep-instagram-reels-alive-longer, lazyscaler.substack.com/p/the-trial-reel-framework,
metricool.com/instagram-reel-analytics, socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464,
vistasocial.com/insights/instagram-trial-reels, storrito.com/resources/how-instagrams-updated-marketing-api-metrics-work.

## What the maths says (our own reasoning)
Skip rate is a share, so its noise is about sqrt(p(1-p)/n). At p = 45 %:
| Views | 95 % range |
|---|---|
| 500 | +/- 4.4 points |
| 1,000 | +/- 3.1 |
| 2,000 | +/- 2.2 |
| 5,000 | +/- 1.4 |
So from ~2,000 views the NUMBER is precise. What still moves it is WHO is watching: followers first, then the first
non-follower batch, then wider batches (Time Heals: 43 > 39 > 47 > 45 % in 2 h as the mix changed).

## Our rule
- Skip rate and avg watch: trust the level after ~2,000 views, but judge only once the audience mix has settled:
  first look at 24 h, decision at 48 h (normal reel). Trial reels: decide at 24 h with a few thousand views.
- The retention curve (app only): read its SHAPE (first-3-s cliff, where the slope steepens) after ~2,000 views; that
  shape changes less than the level. Delivery (daily views falling to ~0) needs 48 h; our reels grew on days 2 and 3.
