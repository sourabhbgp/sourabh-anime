# Instagram analytics: every datum we can get (research)

Date: 2026-10-15. Read-only web research of Meta's official docs, plus one piece of live evidence: the sibling
project's saved API snapshot (`/Users/sourabh/Desktop/personal-brand/public/reels/2026-10-11-decimen/insights/2026-10-13.json`,
Instagram Login route, graph.instagram.com v25.0, account under 100 followers). No API call was made for this note.
Earlier notes: `docs/research/instagram-api.md` section 3 (still correct; this file supersedes it for analytics).

Labels: **[official]** Meta developer page (URL below). **[empirical]** seen in a real API response. **[conflict]**
Meta pages, or Meta pages and live behaviour, disagree. **[uncertain]** not settled; test before relying on it.
**[third party]** non-Meta source, a lead only. **[ours]** our inference.

Doc pages (short names used below):
- MEDIA_INS = https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights
- USER_INS = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/insights
  (same table as https://developers.facebook.com/docs/instagram-platform/api-reference/instagram-user/insights)
- INSIGHTS = https://developers.facebook.com/docs/instagram-platform/insights
- CHANGELOG = https://developers.facebook.com/docs/instagram-platform/changelog
- OVERVIEW = https://developers.facebook.com/documentation/instagram-platform/overview.md
- IGMEDIA = https://developers.facebook.com/documentation/instagram-platform/reference/instagram-media.md
- BD = https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/business_discovery.md
- HASHTAG = https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-facebook-login/hashtag-search.md
- FBVIDEO = https://developers.facebook.com/docs/graph-api/reference/video/video_insights/
- FBVIDEO_GUIDE = https://developers.facebook.com/docs/video-api/guides/insights
- Doc index: https://developers.facebook.com/documentation/instagram-platform/llms.txt

Version: the docs say "The latest version is: v25.0". Our scripts call v26.0 and it works (verified 2026-10-08). The
changelog has no v23 to v26 insights entries, so metric behaviour is the same across these versions. [official, ours]

---

## 0. The two answers that matter

1. **Where viewers drop off: no Instagram API gives a retention curve** (per second, per segment, or "% still
   watching at X") for an Instagram reel, on either login route. The only Instagram retention numbers are
   `ig_reels_avg_watch_time` (one average), `reels_skip_rate` (one point, the first 3 s) and
   `ig_reels_video_view_total_time`. The curve lives only in the Instagram app (Reel > View insights). The one API
   curve that exists is Facebook's `post_video_retention_graph` for the **Facebook copy** of a reel (section 4.3).
2. **No new Meta app.** The existing Facebook Login app with `instagram_manage_insights` already reaches everything
   the Instagram Login route offers, plus Facebook-Login-only extras. The only permission worth adding later is
   `read_insights` (Facebook Page side, for the Facebook retention graph). Section 6.

---

## 1. Reel and media level: `GET /{ig-media-id}/insights?metric=...`

Same on both routes unless noted. [official, MEDIA_INS]

| Metric | REELS | FEED (incl. carousel parent) | STORY | Notes |
|---|---|---|---|---|
| `views` | yes | yes | yes | Plays on Instagram, replays counted. "In development". Replaces plays/impressions/video_views |
| `reach` | yes | yes | yes | Unique accounts, estimated |
| `likes` | yes | yes | no | Organic only |
| `comments` | yes | yes | no | Organic only |
| `shares` | yes | yes | yes | |
| `saved` | yes | yes | no | Note: `saved` here, `saves` at account level |
| `total_interactions` | yes | yes | yes | likes + saves + comments + shares, net of undo. "In development" |
| `reposts` | yes | yes | yes | Reposts minus deleted. Added 2025-12-03 [CHANGELOG] |
| `ig_reels_avg_watch_time` | yes | no | no | Milliseconds [empirical: 17930 = 17.9 s] |
| `ig_reels_video_view_total_time` | yes | no | no | Milliseconds, includes replays. "In development" |
| `reels_skip_rate` | yes | no | no | % of initial views skipped within 3 s, estimated. Returned as a percent number [empirical: 42.9]. Added 2025-12-03 |
| `facebook_views` | yes | yes | yes | Plays on Facebook; for reels includes cross-recommended plays. Errors if not shared to Facebook. FEED/STORY support added 2026-04-22 |
| `crossposted_views` | yes | no | no | Instagram + Facebook plays. Errors if not shared to Facebook. Added 2025-12-03 |
| `total_views` | yes | yes | yes | All surfaces incl. ads and Facebook. **Facebook Login only.** Added 2026-04-22 (all versions) |
| `total_likes`, `total_comments` | yes | yes | no | Include promoted/boosted. **Facebook Login only.** 2026-04-22 |
| `follows` | **no** | yes | yes | New follows from this media |
| `profile_visits` | **no** | yes | yes | |
| `profile_activity` | **no** | yes | yes | Breakdown `action_type`: BIO_LINK_CLICKED, CALL, DIRECTION, EMAIL, OTHER, TEXT |
| `navigation` | no | no | yes | Breakdown `story_navigation_action_type`: SWIPE_FORWARD, TAP_BACK, TAP_EXIT, TAP_FORWARD |
| `replies` | no | no | yes | Story replies; 0 for creators in Europe/Japan |
| `link_clicks` | no | no | yes | Link sticker taps. **Facebook Login only.** Added 2026-06-22 |
| `impressions` | dep. | dep. | dep. | Only for media created before 2024-07-02 |

- **Follows and profile visits per reel are not available.** [official; the sibling's notes report the same]
  The sibling's notes also say `reposts` is rejected for reels, while Meta's table lists it for REELS: **[conflict]**,
  test on ours.
- **Per-media breakdowns:** only `action_type` and `story_navigation_action_type`. **No `follow_type`
  (follower vs non-follower) and no traffic source (Reels tab, Explore, profile, feed) per media.** [official]
  Asking an unsupported breakdown returns "An unknown error has occurred". [official]
- **Period:** the request accepts `day, week, days_28, month, lifetime, total_over_range`, but the response is always
  `lifetime` (cumulative to now). [conflict, MEDIA_INS] For a daily curve of one reel, snapshot it daily.
- **Lag:** up to 48 h. **Retention:** media metrics stored up to 2 years. Unavailable data returns an empty set, not 0.
- **Carousel children** have no insights; ask the parent. **Stories:** insights only for 24 h (longer if in a
  highlight); values under 5 return error code 10. The `story_insights` webhook is Facebook Login only. [official]
- One unsupported metric in a list fails the whole call (our `ig_insights.py` already falls back to one by one).

Media **fields** (not insights) on `GET /{ig-media-id}?fields=...` [official, IGMEDIA]: `like_count`,
`comments_count`, `media_product_type`, `media_type`, `permalink`, `shortcode`, `timestamp` (UTC), `thumbnail_url`,
`is_shared_to_feed`, `is_comment_enabled`, `is_ai_generated`, `media_audio_type` (music vs original sound, added
2026-06-01), `copyright_check_information`, `alt_text`. Facebook Login only: `saved_count`, `shares_count`,
`reposts_count` (2026-04-22), `total_like_count`, `total_comments_count`, `total_views_count`, `boost_ads_list`,
`collaborators` edge. `view_count` exists only through Business Discovery. IGMEDIA marks `media_product_type`
Facebook Login only, but the sibling reads it on graph.instagram.com. [conflict; empirical says both routes]

## 2. Account level: `GET /{ig-user-id}/insights`

[official, USER_INS] unless marked. All `period=day`, `metric_type=total_value` unless noted. `since`/`until` are
UNIX timestamps (inclusive); omitted = last 24 h. Breakdowns work only with `total_value`.

| Metric | Breakdowns | Notes |
|---|---|---|
| `views` | `follow_type` (docs say `follower_type` [conflict]), `media_product_type` | Plays/displays of reels, posts, stories. [empirical: `breakdown=follow_type` returns FOLLOWER / NON_FOLLOWER on Instagram Login; Facebook Login presumed same, untested] |
| `reach` | `follow_type`, `media_product_type` | Only metric (with dead `impressions`) that also allows `metric_type=time_series` (one value per day, no breakdown) |
| `accounts_engaged` | none | Unique accounts that interacted, incl. ads, estimated |
| `total_interactions` | `media_product_type` | Incl. boosted |
| `likes`, `comments`, `saves`, `shares` | `media_product_type` | |
| `replies` | none | Story replies |
| `reposts` | none | Added 2025-12-03 |
| `follows_and_unfollows` | `follow_type` | Needs 100+ followers |
| `profile_links_taps` | `contact_button_type`: BOOK_NOW, CALL, DIRECTION, EMAIL, INSTANT_EXPERIENCE, TEXT, UNDEFINED | Contact button taps, not the bio link |
| `profile_views` | none | **[conflict]** Changelog 2024-10-02 says removed (all versions 2025-01-08) and it is not in the table, yet the sibling got `profile_views: 9` on 2026-10-13 with total_value. Works today; may vanish |
| `website_clicks` | none | **[conflict]** same as `profile_views`; sibling got `0` (not an error) |
| `follower_count` | none, `time_series` | New follows per day. Needs 100+ followers. Max 30 days back (CHANGELOG 2020-11-10). Not in the current table: **[uncertain]** still live |
| `online_followers` | none, `period=lifetime` | Followers online per hour. Needs 100+ followers, last 30 days only. Not in the table: **[uncertain]** |
| `impressions` | | Deprecated 2025-04-21, use `views` |

`media_product_type` values: AD, STORY, REEL(S), POST, CAROUSEL_CONTAINER. `follow_type`: FOLLOWER, NON_FOLLOWER,
UNKNOWN.

- **Lag** up to 48 h. **Retention: user metrics are stored only 90 days** [official, INSIGHTS]. Anything older than 90
  days is gone unless we snapshot it. The user **field** `followers_count` (`GET /{ig-user-id}?fields=followers_count,
  follows_count,media_count`) is the durable follower series: store it daily.
- **Max since/until span per request:** no Meta page fetched states one. A 30-day cap is widely reported
  [third party]; treat as **[uncertain]** and chunk by 30 days.
- Per-day numbers for `total_value` metrics need one call per day (since = day start, until = day end).

## 3. Demographics

[official, USER_INS, CHANGELOG]

| Metric | Breakdown | Timeframe | Threshold |
|---|---|---|---|
| `follower_demographics` | `age`, `gender`, `country`, `city` | `this_week` (7 d), `this_month` (30 d) | 100+ followers |
| `engaged_audience_demographics` | same | same | 100+ engagements in the timeframe |
| `reached_audience_demographics` | same | same | Not in the current table; the 2024-05-21 changelog still treats it as live. **[uncertain]** test |

- `period=lifetime`, `metric_type=total_value`, `timeframe` required; `since`/`until` are ignored. One breakdown per
  call (so 4 calls per metric per timeframe).
- `last_14_days`, `last_30_days`, `last_90_days`, `prev_month` removed (v20.0, all versions 2024-08-19).
- Top 45 values only (matters for `city`); people without demographic data are left out, so sums are below the
  follower count. Under threshold: empty set or "An unknown error has occurred" [sibling, empirical].
- **Account level only.** No per-reel demographics in the API (the app shows them per reel).

## 4. Retention and drop-off

### 4.1 What the API gives (Instagram)
- `ig_reels_avg_watch_time` (ms). **Completion proxy** = avg watch / reel length. Map that second to the script's
  word timings to name the line where the average viewer is gone (the sibling's method).
- `reels_skip_rate` (%): the hook score, share of views that left in the first 3 s.
- **Replay proxy** = `ig_reels_video_view_total_time / views`; compare with avg watch time.
- Account `views`/`reach` by `follow_type` per day: on days with one new reel, roughly that reel's non-follower push.
- Cross-reel and A/B: trial reels with different openings, compare skip rate and avg watch. [ours]

### 4.2 What only the Instagram app shows (not in any API) [third party: inro.social 2026-07, metricool 2026-02]
- Retention graph: % of viewers still watching at each second (this is the drop-off curve Sourabh wants).
- Skip rate next to the account's "typical skip rate".
- Views by source: Reels tab, Explore, feed, profile, search, story shares.
- Followers vs non-followers split **per reel**; per-reel audience age, gender, country.
- Likes by playback timing chart; follows, profile visits and link taps **per reel**.
Practical route: Sourabh screenshots the reel's insights in the app (or Claude reads them in his Chrome on
instagram.com professional dashboard / Meta Business Suite if they show it there: **[uncertain]** whether the web
shows the retention graph).

### 4.3 The one API curve: Facebook copy of the reel
If a reel is shared to the Facebook Page, the Facebook video has `GET /{fb-video-id}/video_insights` [official, FBVIDEO]:
`post_video_retention_graph` (% of plays still active at each time segment), `post_video_avg_time_watched`,
`post_video_view_time`, `blue_reels_play_count`, `fb_reels_total_plays`, `fb_reels_replay_count`,
`post_impressions_unique`, `post_video_followers`, `post_video_social_actions`, `post_video_likes_by_reaction_type`
(all `lifetime`). Non-reel videos also have `total_video_retention_graph` (40 equal intervals).
- It is the **Facebook audience**, not Instagram's. A shape proxy at best.
- Permissions: FBVIDEO says `read_insights` + `pages_manage_engagement` + Page token with ANALYZE; FBVIDEO_GUIDE says
  `pages_read_engagement`. [conflict] Same app; add `read_insights` if we try it.
- **[uncertain]** whether a reel crossposted from Instagram shows up as a Page video with its own id we can read
  (a `/{page-id}/video_reels` edge is commonly cited but was not confirmed in docs fetched). Test once on one reel.

### 4.4 Exports
- **Meta Business Suite > Insights > Content > Export data:** CSV per post, about 90 days per export
  [third party, coupler.io, poststeady.com]. Columns unverified; no source says it has the retention curve. **[uncertain]**
- **Accounts Center "Download your information":** no authoritative source says it contains insights; likely
  content and activity only. **[uncertain, probably no]**

## 5. Comments, mentions, tags, hashtags, competitors

- **Comments:** `GET /{ig-media-id}/comments` (fields `id,text,timestamp,username,like_count,hidden`, edge `replies`).
  Both routes (`instagram_manage_comments` / `instagram_business_manage_comments`). Pinning is app-only. [official]
- **Tags:** `GET /{ig-user-id}/tags`: media where we are tagged. **Mentions:** caption/comment @mentions via
  `mentioned_media` / `mentioned_comment` fields and webhooks; story mentions not supported. Both routes. [official,
  instagram-api.md section 4]
- **Business Discovery (competitors), available now on our route without App Review:**
  `GET /{our-ig-id}?fields=business_discovery.username(handle){followers_count,media_count,media{id,timestamp,permalink,like_count,comments_count,view_count,media_type}}`.
  Needs `instagram_basic`, `instagram_manage_insights`, `pages_read_engagement` (all granted). Facebook Login
  only. `view_count` is reels only (2025-06-16) and since 2026-04-22 includes Facebook views for crossposted video;
  includes paid views. `like_count` hidden if the owner hides likes. Business/Creator accounts only, no age-gated.
  No reach, saves, shares, watch time or skip rate for other accounts. [official, BD, IGMEDIA, CHANGELOG]
- **Hashtag search** (`ig_hashtag_search`, `top_media`, `recent_media`): Facebook Login only and needs App Review for
  the "Instagram Public Content Access" feature. 30 unique hashtags per rolling 7 days; no story hashtags. **Not
  available to us without review.** [official, HASHTAG]

## 6. Facebook Login vs Instagram Login; one app or two

| | Facebook Login (ours) | Instagram Login (sibling) |
|---|---|---|
| Media and account insights listed above | yes | yes (since 2025-01-21) |
| `total_views`, `total_likes`, `total_comments`, story `link_clicks` | yes | no |
| `saved_count`, `shares_count`, `reposts_count` fields | yes | no |
| `story_insights` / insights webhooks | yes | no |
| Business Discovery, hashtag search | yes | no |
| Facebook Page `video_insights` (FB retention graph) | yes, with Page token | no |

- **Verdict: keep one app.** Ours is the superset for analytics. Do not add Instagram Login to it ("Your app can either
  use Facebook Login or Instagram Login but not both", app-review page). [official]
- Needed today: `instagram_basic`, `instagram_manage_insights`, `pages_read_engagement` (have them). `pages_show_list`
  only for listing Pages. `ads_read`/`ads_management` are needed only if the token user has a Business Manager role on
  the Page and calls fail; ours work with the Page token. `business_management` not needed. `read_insights` only for
  the Facebook-side retention graph (section 4.3). [official, INSIGHTS]
- **Dev vs Live:** no Meta page states it directly. Standard Access is for accounts "you own or manage and have added
  to your app", which is us; Advanced Access (App Review + Business Verification) only for other people's accounts.
  Our dev-mode token already reads part 1 insights (2026-10-08). **[uncertain, inferred; empirically fine]**

## 7. Rate limits, deprecated metrics, fetch plan

**Rate limit** [official, OVERVIEW]: Business Use Case limit, calls per 24 h = 4800 x number of impressions
(times our content reached a screen in the last 24 h). Business Discovery and hashtag search use Platform Rate
Limiting (per app, by users). At 5,800 followers this is effectively unlimited for analytics.

**Do not request (deprecated):** `plays`, `clips_replays_count`, `ig_reels_aggregated_all_plays_count`, `impressions`
(all versions 2025-04-21); `video_views` (2025-01-08); user `email_contacts`, `get_direction_clicks`,
`phone_call_clicks`, `text_message_clicks` (2025-01-08); timeframes `last_14_days/last_30_days/last_90_days/prev_month`.
INSIGHTS still shows `engagement` and `impressions` in its examples: stale, do not copy. [official, CHANGELOG]

**30-day daily snapshot plan (per run)** [ours]:
| Call | Count |
|---|---|
| `followers_count` field + media list (`/media?fields=...&limit=100`) | 2 |
| Media insights, one call per reel (10 metrics + `reposts`, `facebook_views`/`crossposted_views` separately since they error if not crossposted) | about 2 per reel |
| `reach` time_series, 30 days | 1 |
| Per day x 30: `views,reach` with `follow_type` | 30 |
| Per day x 30: `views,reach,likes,comments,saves,shares,total_interactions` with `media_product_type` (optional) | 30 |
| Per day x 30: `accounts_engaged,replies,reposts,profile_views,website_clicks` + `profile_links_taps` | 30 |
| `follows_and_unfollows` (follow_type) per day, `follower_count` time_series, `online_followers` | about 32 |
| Demographics: 3 metrics x 4 breakdowns x 2 timeframes | 24 |
| **Total** | **about 150 + 2 per reel** |

Daily cadence after the first backfill: only the last 2 to 3 days (lag) plus all reels under 30 days old, about
20 to 40 calls. Store raw JSON per day, because account data expires after 90 days and per-reel data only shows the
cumulative total.

## 8. Verify live next session (one read-only probe each, on @sourabh.anime)
1. `reposts` on a REELS media id (sibling claims rejected; docs say supported).
2. `profile_views`, `website_clicks` account metrics still answering on graph.facebook.com.
3. `follower_count`, `online_followers`, `reached_audience_demographics` (we are over 100 followers, so an empty or
   error answer would mean removed).
4. `views` with `breakdown=follow_type` vs `follower_type` on the Facebook Login route.
5. Max `since`/`until` span (try 31 days).
6. `facebook_views` / `crossposted_views` on a reel shared to the Page; whether the Page lists that reel as a video
   (then `video_insights?metric=post_video_retention_graph`, needs `read_insights`).

### Results, run 2026-10-15 on @sourabh.anime (graph.facebook.com v26.0, Page token)
1. `reposts` works on reels (383 on reel five). Also live: `reels_skip_rate`, `total_views`, `total_likes`,
   `total_comments`. `follows` and `profile_visits` are refused for reels (code 100).
2. `profile_views` and `website_clicks` still answer at account level.
3. `follower_count` and `online_followers` work (online: only full past days; hour keys are Pacific time).
   `reached_audience_demographics` and `engaged_audience_demographics` work; `follower_demographics` returned empty
   for every breakdown and timeframe with 8,637 followers. `follows_and_unfollows` lags about 48 h.
4. `follow_type` is right; `follower_type` is refused.
5. Hard cap: "There cannot be more than 30 days (2592000 s) between since and until."
6. Our reels are not crossposted (`facebook_views` error 2207086). The Page has 2 separate Facebook reels; their
   `video_insights` needs `read_insights` (403). Not added.
7. **Day boundaries:** account `total_value` buckets are UTC days. UTC-midnight windows add up exactly
   (1,004,287 = 151,983 + 295,412 + 556,892); a window on Pacific midnight returns two buckets.
8. The media field `saved_count` is silently dropped; use the `saved` insight.
