# Social analytics: APIs, SaaS, build vs buy (research, 2026-11-11)

1. **What we can get (Instagram):** 23 media metrics and 28 account metrics exist in v26; for a reel that means views, reach, likes, comments, shares, saved, reposts, total interactions, average watch time, total watch time, skip rate, Facebook views, crossposted views, total views/likes/comments. Account side: daily totals with follower/non-follower and media-type splits, follows and unfollows, demographics, online hours.
2. **What we cannot get (Instagram), confirmed live today on v26.0 and v27.0:** retention curve, traffic source, per-reel follows, per-reel profile visits, per-reel follower split, per-reel demographics. The API knows the breakdown names `follow_type` and `surface_type` for media, but refuses them on every reel metric.
3. **Facebook gives the one Meta retention curve:** `post_video_retention_graph` on the Facebook copy of a crossposted reel. Our crossposted reels are listed on the Page with their own video ids and the API accepts the metric name; the first blocker is the missing `read_insights` scope (docs also ask for `pages_manage_engagement`). Whether a crossposted reel then returns a curve is untested. Facebook is 44% of the latest reel's views, so the proxy is worth one re-login.
4. **YouTube gives the most:** a real 100-point retention curve per video, traffic sources (incl. `SHORTS` feed), subscribers gained per video, per-video age and gender, all free. "Viewed vs swiped away" is not an API metric; `engagedViews / views` is the nearest proxy. Not tested live (no YouTube API setup in this repo yet).
5. **Messaging and comments:** reading and replying to comments on our own account works at Standard Access (no review). For DMs the docs conflict: one page says an own-business app needs no review, the messaging pages say "Apps with Standard Access can only interact with people who have a role on the app". Plan for App Review until a real test proves otherwise. Our token has no `instagram_manage_messages` today.
6. **What SaaS adds:** competitor benchmarks, best time to post, scheduled reports, a unified inbox, auto-moderation rules, AI captions and summaries. All of it sits on the same Meta API. No tool was found that shows a real Instagram retention curve or traffic source; Metricool's wording about a "retention curve in Metricool" is unverified and conflicts with the API.
7. **What SaaS costs a solo creator:** Buffer $5/channel, Metricool $0 to $25, Later $18.75 to $25, Iconosquare about EUR 33 to 39, Socialinsider $82, Sprout $79 to $99 per seat, Hootsuite $99, Agorapulse $79 to $99 (prices read 2026-11-11, details in section 5).
8. **Hard limits no tool removes:** Instagram's retention graph, views by source, per-reel follows and per-reel audience exist only in the app; account data older than 90 days is gone; per-reel numbers are lifetime totals only (no history unless we snapshot); other accounts expose only followers, likes, comments and reel view counts.
9. **Verdict: build a small layer, do not buy an analytics SaaS.** Reasons: (a) SaaS cannot see anything our token cannot; (b) the gaps that matter (growth curves, 90-day loss, joining script and production data to results, comment themes) are solved only by our own daily snapshots; (c) with 97 to 99% non-follower reach, "best time to post" and follower benchmarks are low value; (d) cost is near zero since the script exists.
10. **Where buying could make sense later:** DM automation. A reviewed tool (ManyChat class) already holds Advanced Access; building our own DM agent means App Review plus a webhook server. Decide that when DMs become a real workload, not now. Pushback on the dashboard itself: the data store matters more than the UI; start with the daily snapshot job and one HTML page.

## Reasons to build our own layer (Sourabh, 2026-11-11: collect real reasons first, build when there are enough)

1. **Meta deletes account data after 90 days.** Daily account numbers from 2026-09-28 start disappearing around
   2026-12-27. A snapshot into our own store keeps them. Do this before 2026-12-20 even if nothing else is built.
2. (next reason goes here when a real task is slow or blocked)

Labels: **[official]** vendor documentation fetched today (URL given). **[live]** read-only GET on @sourabh.anime today
(graph.facebook.com v26.0, Page token, via `scripts/ig_insights.py raw`). **[third party]** non-vendor source, a lead
only. **[unverified]** could not be confirmed; test before relying on it. **[ours]** our inference.

Earlier note (still correct unless this file says otherwise): `docs/research/instagram-analytics-data.md` (2026-10-15).

Facts that changed since that note: the docs now show **v27.0** as latest (we call v26.0; the Graph API changelog table
still lists v26.0, released 2026-07-29, as newest, so the v27 release date is unclear); a third login route "Instagram
API with Unified Login" appears in the requirements tables; the account has 54,531 followers by API today (the brief
said about 80K); reels are crossposted to Facebook since 2026-11-06 and the Facebook metrics now answer.

Doc pages (short names):
- MEDIA_INS https://developers.facebook.com/documentation/instagram-platform/reference/instagram-media/insights.md
- USER_INS https://developers.facebook.com/documentation/instagram-platform/api-reference/instagram-user/insights.md
- INSIGHTS https://developers.facebook.com/documentation/instagram-platform/insights.md
- IG_CHANGELOG https://developers.facebook.com/documentation/instagram-platform/changelog.md
- OVERVIEW https://developers.facebook.com/documentation/instagram-platform/overview.md
- APP_REVIEW https://developers.facebook.com/documentation/instagram-platform/app-review.md
- COMMENTS https://developers.facebook.com/documentation/instagram-platform/comment-moderation.md
- PRIVATE_REPLIES https://developers.facebook.com/documentation/instagram-platform/private-replies.md
- MESSAGING https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/messaging-api.md
- CONVERSATIONS https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/conversations-api.md
- SELF_MSG https://developers.facebook.com/documentation/instagram-platform/self-messaging.md
- IM_OVERVIEW https://developers.facebook.com/documentation/business-messaging/instagram-messaging/overview.md
- IM_WEBHOOKS https://developers.facebook.com/documentation/business-messaging/instagram-messaging/webhooks.md
- IM_REVIEW https://developers.facebook.com/documentation/business-messaging/instagram-messaging/app-review.md
- BD https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/business_discovery.md
- HASHTAG https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-facebook-login/hashtag-search.md
- FB_VIDEO_INS https://developers.facebook.com/docs/graph-api/reference/video/video_insights/
- FB_INSIGHTS https://developers.facebook.com/docs/graph-api/reference/insights
- FB_PAGE_INS https://developers.facebook.com/documentation/pages-api/platforminsights/page.md
- FB_PAGE_DEP https://developers.facebook.com/documentation/pages-api/platforminsights/page/deprecated-metrics.md
- READ_INSIGHTS https://developers.facebook.com/docs/permissions/reference/read_insights
- GRAPH_CHANGELOG https://developers.facebook.com/docs/graph-api/changelog/
- YT_DIM https://developers.google.com/youtube/analytics/dimensions
- YT_MET https://developers.google.com/youtube/analytics/metrics
- YT_REPORTS https://developers.google.com/youtube/analytics/channel_reports
- YT_REV https://developers.google.com/youtube/analytics/revision_history
- YT_BULK https://developers.google.com/youtube/reporting/v1/reports/channel_reports
- YT_QUOTA https://developers.google.com/youtube/v3/determine_quota_cost

Tip for next time: Meta's docs download as plain markdown with `curl <url>.md` (default curl user agent; a browser
user agent gets an error page). The index is https://developers.facebook.com/documentation/instagram-platform/llms.txt.

---

## 1. Instagram Graph API

### 1.1 Media metrics (per reel, post, story)

The authoritative list is the API's own error text. Asking for a made-up metric on a reel returned [live]:
`(#100) metric[0] must be one of the following values: impressions, reach, replies, saved, likes, comments, shares,
total_interactions, follows, profile_visits, profile_activity, navigation, ig_reels_video_view_total_time,
ig_reels_avg_watch_time, views, reels_skip_rate, reposts, facebook_views, crossposted_views, total_views, total_likes,
total_comments, link_clicks`. That is 23 names and it matches the MEDIA_INS table exactly [official].

| Metric | REELS | FEED | STORY | Notes |
|---|---|---|---|---|
| `views` | yes | yes | yes | Plays on Instagram; "in development" |
| `reach` | yes | yes | yes | Unique accounts, estimated |
| `likes`, `comments`, `saved` | yes | yes | no | Organic only |
| `shares`, `reposts`, `total_interactions` | yes | yes | yes | |
| `ig_reels_avg_watch_time` | yes | no | no | Milliseconds |
| `ig_reels_video_view_total_time` | yes | no | no | Milliseconds, with replays |
| `reels_skip_rate` | yes | no | no | % of initial views skipped in the first 3 s (added 2025-12-03) |
| `facebook_views` | yes | yes | yes | Plays on Facebook (crossposted or cross-recommended). Errors if not shared to Facebook |
| `crossposted_views` | yes | no | no | Instagram + Facebook plays |
| `total_views`, `total_likes`, `total_comments` | yes | yes | views only | All surfaces incl. boosted and Facebook. Facebook Login only (2026-04-22) |
| `follows`, `profile_visits`, `profile_activity` | **no** | yes | yes | `profile_activity` breakdown `action_type` |
| `navigation`, `replies`, `link_clicks` | no | no | yes | `navigation` breakdown `story_navigation_action_type`; `link_clicks` Facebook Login only (2026-06-22) |
| `impressions` | dep. | dep. | dep. | Only media created before 2024-07-02 |

- Period is always `lifetime`; lag up to 48 h; media metrics kept up to 2 years; carousel children have none; story
  metrics live 24 h and error under 5 viewers. [official, MEDIA_INS]
- **Per-reel follows and profile visits are refused** [live]: `(#100) The Media Insights API does not support the
  follows metric for this media product type.` Same text for `profile_visits` and `profile_activity`.
- **Media breakdowns.** Docs list only `action_type` and `story_navigation_action_type` [official]. The API's enum is
  wider [live]: `(#100) breakdown[0] must be one of the following values: follow_type, surface_type, action_type,
  story_navigation_action_type`. We then tried `follow_type` and `surface_type` on all 16 reel metrics; every one
  answered `(#100) Incompatible breakdowns (surface_type) for metric (views)` (same pattern for each metric and for
  `follow_type`). Same result on v27.0. So the names exist in Meta's code but are not wired to any reel metric. Worth retesting every few
  months: if Meta opens them, this is where the per-reel follower split and traffic source would appear. [live, ours]
- **Retention curve: no metric exists.** Nothing in the 23 names returns a curve. The only retention numbers are
  average watch time, total watch time and skip rate. [live, official]
- Crossposted reels now answer [live]: reel of 2026-11-09: `views` 2,792,830, `facebook_views` 2,163,454,
  `crossposted_views` 4,956,284, `total_views` 4,956,284. Reel of 2026-11-06: 35,199 / 39,062 / 74,261 / 74,261.
  For a non-boosted reel `total_views` equals `crossposted_views`.

Media fields (not insights) and Business Discovery fields: unchanged from the earlier note. New since then
[official, IG_CHANGELOG]: from 2026-07-30 `media_url` is omitted for videos with licensed audio and for other
accounts' reels with downloads off (matters for any competitor video download idea: not available).

### 1.2 Account metrics

API enum [live]: `reach, follower_count, website_clicks, profile_views, online_followers, accounts_engaged,
total_interactions, likes, comments, shares, saves, replies, engaged_audience_demographics,
reached_audience_demographics, follower_demographics, follows_and_unfollows, profile_links_taps, views, threads_likes,
threads_replies, reposts, quotes, threads_followers, threads_follower_demographics, content_views, threads_views,
threads_clicks, threads_reposts`.

| Metric | Breakdown | Period / type | In docs table | Notes |
|---|---|---|---|---|
| `views` | `follow_type`, `media_product_type` | day, total_value | yes | Docs still misprint `follower_type` |
| `reach` | `follow_type`, `media_product_type` | day, total_value or time_series | yes | |
| `accounts_engaged` | none | day, total_value | yes | Estimated, incl. ads |
| `total_interactions`, `likes`, `comments`, `saves`, `shares` | `media_product_type` | day, total_value | yes | |
| `replies`, `reposts` | none | day, total_value | yes | |
| `follows_and_unfollows` | `follow_type` | day, total_value | yes | 100+ followers; lags about 48 h |
| `profile_links_taps` | `contact_button_type` | day, total_value | yes | BOOK_NOW, CALL, DIRECTION, EMAIL, INSTANT_EXPERIENCE, TEXT, UNDEFINED |
| `follower_demographics`, `engaged_audience_demographics`, `reached_audience_demographics` | `age`, `gender`, `country`, `city` | lifetime, `timeframe=this_week` or `this_month` | first two | Top 45 values; `reached_...` not in the table but live |
| `profile_views`, `website_clicks` | none | day, total_value | no | Undocumented but answering (2026-10-15 test) |
| `follower_count` | none | day, time_series | limitation note only | 100+ followers, 30 days back |
| `online_followers` | none | lifetime | limitation note only | Last 30 days |
| `content_views`, `quotes`, `threads_*` | unknown | unknown | no | Undocumented. `content_views` returned an empty data set today [live]. Threads metrics presumably need a linked Threads profile [unverified] |

- `follower_demographics` now returns data (it was empty at 8.6K followers in October) [live].
- `media_product_type` values: AD, STORY, REEL, POST, CAROUSEL_CONTAINER. `follow_type`: FOLLOWER, NON_FOLLOWER,
  UNKNOWN. [official, USER_INS]
- **Retention: "User Metrics data is stored for up to 90 days"** [official, INSIGHTS]. A window 100 days back returned
  `value: 0` with no error [live], but the account's first reel is 44 days old, so the test proves nothing either way.
  Retest after 2026-12-27.
- Max 30 days between `since` and `until`; UTC day buckets (both from the October live tests).

### 1.3 Limits, permissions, versions

| Topic | Fact | Source |
|---|---|---|
| Rate limit | Calls per rolling 24 h = 4800 x impressions of our content in the last 24 h. With millions of daily views this is effectively unlimited | OVERVIEW [official] |
| Business Discovery, hashtag search | Platform rate limit (per app), not the formula above | OVERVIEW [official] |
| Insights permissions (Facebook Login) | `instagram_basic`, `instagram_manage_insights`, `pages_read_engagement` (+ `ads_read`, `ads_management` only if the role came through Business Manager) | MEDIA_INS, USER_INS [official] |
| Insights permissions (Instagram Login) | `instagram_business_basic`, `instagram_business_manage_insights` | same |
| App Review | "My app is only for a business I own or manage": Standard Access, App Review not required, on both login routes | APP_REVIEW [official] |
| One login per app | "Your app can either use Facebook Login or Instagram Login but not both" | APP_REVIEW [official] |
| Versions | v22 (2025-01-21), v23 (2025-05-29), v24 (2025-10-08), v25 (2026-02-18), v26 (2026-07-29). Page header says latest is v27.0 without a date | GRAPH_CHANGELOG [official] |

### 1.4 Deprecations and changes, 2024 to 2026 [official, IG_CHANGELOG]

| Date | Change |
|---|---|
| 2024-05-21 | Demographic timeframes `last_14_days`, `last_30_days`, `last_90_days`, `prev_month` removed (v20+) |
| 2024-10-02 | `video_views` (media) and the time-series `profile_views`, `website_clicks`, `email_contacts`, `get_direction_clicks`, `phone_call_clicks`, `text_message_clicks` removed (v21+, all versions 2025-01-08) |
| 2025-01-21 | `views` added; `impressions`, `clips_replays_count`, `ig_reels_aggregated_all_plays_count` deprecated (all versions 2025-04-21). Insights opened to Instagram Login |
| 2025-06-16 | `view_count` on other accounts' reels through Business Discovery |
| 2025-12-03 | `reels_skip_rate`, `reposts`, `crossposted_views`, `facebook_views`; trial reels in publishing |
| 2026-04-22 | `total_views`, `total_likes`, `total_comments`; fields `reposts_count`, `saved_count`, `shares_count`; `facebook_views` on feed and stories; Business Discovery `view_count` now includes Facebook views for crossposted video; Like Media and Comments API (`instagram_manage_engagement`) |
| 2026-06-01 | Audio API; `media_audio_type` field |
| 2026-06-22 | Story `link_clicks`; `is_ai_generated` at publish and as a field |
| 2026-07-30 | `media_url` omitted for copyrighted-audio video and download-off reels |

No changelog entry between 2026-07-30 and today. No entry anywhere announces retention, traffic source or per-reel
follows.

### 1.5 Instagram Login vs Facebook Login

Same insight metrics on both, except Facebook Login only: `total_views`, `total_likes`, `total_comments`, story
`link_clicks`, the `saved_count` / `shares_count` / `reposts_count` fields, insights webhooks, Business Discovery,
hashtag search, and everything on the Facebook Page side (section 2). Instagram Login offers nothing extra for
analytics. Keep the Facebook Login app. [official, MEDIA_INS, IG_CHANGELOG]

---

## 2. Facebook Page and video insights

### 2.1 What exists [official, FB_VIDEO_INS, FB_INSIGHTS]

`GET /{video-id}/video_insights` lists 77 metrics. The Reels group (all `lifetime`):

| Metric | Meaning |
|---|---|
| `post_video_retention_graph` | % of plays still running at each time segment (the retention curve) |
| `blue_reels_play_count` | Plays excluding replays |
| `fb_reels_replay_count`, `fb_reels_total_plays` | Replays; plays including replays |
| `post_impressions_unique` | People who saw the reel (estimated). **Listed in the docs but refused live** ("The value must be a valid insights metric"); it is on the deprecated list, alternative `post_total_media_view_unique` |
| `post_video_avg_time_watched`, `post_video_view_time` | Milliseconds |
| `post_video_followers` | Follows attributed to the reel (per-reel follows, Facebook side) |
| `post_video_likes_by_reaction_type`, `post_video_social_actions` | Reactions; comments and shares |

Non-reel video metrics also exist (`total_video_retention_graph` in 40 intervals, views by age and gender, by country,
by region, by distribution type page-owned vs shared, sound on, 10/15/30/60 s views). Whether these answer for reels is
[unverified]; FB_INSIGHTS says reel interactions are not included in the general `post_video_*` post metrics.

Name check [live]: without `read_insights`, a valid metric name answers 403 (permission) and an invalid one answers
400 ("The value must be a valid insights metric"). Valid today: `post_video_retention_graph`,
`total_video_retention_graph`, `post_video_followers`, `blue_reels_play_count`, `fb_reels_total_plays`. Invalid today
despite being on the reference page: `post_impressions_unique`, `total_video_views_by_age_bucket_and_gender`. So the
reference page is partly stale; test each name after the scope is added.

- **No traffic-source breakdown on Facebook either.** The nearest are `..._by_distribution_type` (page-owned vs
  shared) and `post_media_view` with `is_from_followers` / `is_from_ads`. [official]
- Data kept 2 years; a `since`/`until` window is at most 90 days; Pages under 100 likes get no Page insights.
- Page-level metric deprecations: FB_PAGE_DEP lists the unique-impressions family as removed "by June 15, 2025" and
  the plain impressions and `page_fans` family on 2025-11-15 (`page_media_view`, `post_media_view`, `page_follows`
  replace them). FB_PAGE_INS and FB_INSIGHTS instead say "by June 15, 2026". The two pages disagree on the year
  [conflict]; live, `post_impressions_unique` is already refused, so treat the whole list as gone. [official, live]

### 2.2 Permissions

FB_VIDEO_INS: `read_insights` + `pages_manage_engagement`, Page token from someone with the ANALYZE task (we do not
know whether our token has `pages_manage_engagement`; the 403 names only `read_insights`). FB_PAGE_INS:
`read_insights` + `pages_read_engagement`. READ_INSIGHTS lists dependencies `pages_read_engagement` and
`pages_show_list`. Advanced Access is needed only for data we do not own; for our own Page with an app role,
Standard Access should be enough [official general rule in APP_REVIEW; not tested for `read_insights`].

### 2.3 Can we get the Facebook retention curve for crossposted Instagram reels?

Probably: the API accepts the request and stops at a missing permission. Not proven until the scope is added. [live]

| Probe | Result |
|---|---|
| `GET /{page}/video_reels` | Lists the crossposted reels with Facebook video ids (2026-11-09 reel = `1746489980814536`, length 149.7 s; 2026-11-06 = `2415624922601555`) |
| `GET /{video}?fields=views,post_views,likes.summary(true),comments.summary(true)` | Works without `read_insights`: views 2,164,829, post_views 1,413,558, likes 73,478, comments 462 |
| `GET /{video}/video_insights` (any metric, incl. `post_video_retention_graph`) | `HTTP 403 (#200) read_insights permission missing` |
| `GET /{page}/insights?metric=page_video_views` | Empty data set (the documented symptom of missing `read_insights`) |

Next step (Sourabh's action, one re-login): add `read_insights` and `pages_manage_engagement` to the token and retest
`video_insights?metric=post_video_retention_graph,post_video_followers,post_video_avg_time_watched`. Caveat: it is the
Facebook audience's curve, not Instagram's; with Facebook at 44% of total views on the latest reel it is a fair proxy
for shape, not for exact numbers. [ours]

---

## 3. YouTube (Data API v3 + Analytics API)

Not tested live: the repo has no YouTube API script or OAuth client. Everything below is [official] unless marked.

| Need | Available | How |
|---|---|---|
| Retention curve | **Yes** | Audience retention report: dimension `elapsedVideoTimeRatio` (100 points, 0.01 to 1.0; about 1.2 s steps on a 2 min video), metrics `audienceWatchRatio`, `relativeRetentionPerformance`, `startedWatching`, `stoppedWatching`, `totalSegmentImpressions`; filter `video==ID` (one video per call); optional filters `audienceType` (ORGANIC, AD_INSTREAM, AD_INDISPLAY), `subscribedStatus`, `youtubeProduct`. Docs do not exclude Shorts; behaviour on Shorts [unverified] until we run it. YT_REPORTS, YT_DIM, YT_MET |
| Traffic source | **Yes** | `insightTrafficSourceType`: ADVERTISING, ANNOTATION, CAMPAIGN_CARD, END_SCREEN, EXT_URL, HASHTAGS, LIVE_REDIRECT, NO_LINK_EMBEDDED, NO_LINK_OTHER, NOTIFICATION, PLAYLIST, PRODUCT_PAGE, PROMOTED, RELATED_VIDEO, **SHORTS**, SOUND_PAGE, SUBSCRIBER, YT_CHANNEL, YT_OTHER_PAGE, YT_SEARCH, VIDEO_REMIXES, WATCH_WITH. Per video, per day; metrics `views`, `engagedViews`, `estimatedMinutesWatched`. Limit: videos x days at most 50,000. Detail report (`insightTrafficSourceDetail`, e.g. search terms) max 25 rows. YT_DIM, YT_REPORTS |
| Playback location | Yes | `insightPlaybackLocationType` incl. `SHORTS_FEED` (added 2026-11-06). YT_REV |
| Shorts vs long | Yes | `creatorContentType`: SHORTS, VIDEO_ON_DEMAND, LIVE_STREAM, STORY, UNSPECIFIED. YT_DIM |
| Viewed vs swiped away | **No such metric** | Not in YT_MET, YT_DIM or YT_REV; it is a Studio-only card. Proxy: `engagedViews / views` (views count every start since 2025-03-31, and from the first frame on all formats since 2026-08-27; `engagedViews` keeps the stricter count) [official for the definitions, ours for the proxy] |
| Subscribers per video | Yes | `subscribersGained`, `subscribersLost` with `video` dimension or filter. YT_MET |
| Demographics per video | Yes | `viewerPercentage` by `ageGroup`, `gender`, with optional `video` filter; also `country`, `city` (since 2022), `subscribedStatus`. YT_REPORTS |
| Watch time | Yes | `averageViewDuration`, `averageViewPercentage`, `estimatedMinutesWatched` |
| Engagement | Yes | `likes`, `shares`, `comments`, `videosAddedToPlaylists` |
| Impressions and CTR | Bulk only | `video_thumbnail_impressions`, `video_thumbnail_impressions_ctr` in the Reporting API reach reports (`channel_reach_basic_a1`, `channel_reach_combined_a1`, added 2026-01-15). Not in the query API. Low value for Shorts (feed, no thumbnail choice). YT_BULK, YT_REV |
| Freshness | 48 to 72 h processing delay | YT_REV (2026-09-09 entry) |

Cost and quota: free. Data API default 10,000 units per day; `videos.list`, `channels.list`, `commentThreads.list`,
`comments.list`, `playlistItems.list` cost 1 unit; `comments.insert` and `commentThreads.insert` 50 units (so about
200 comment replies per day); `search.list` and `videos.insert` have their own 100 calls per day bucket. [official,
YT_QUOTA] The Analytics API's own quota number is not published on the pages fetched; it is shown in Google Cloud
Console. [unverified] Scope needed: `yt-analytics.readonly` on our own channel through OAuth. A Google OAuth client
left in "Testing" status issues refresh tokens that expire after 7 days [from memory, unverified]; publish the consent
screen or re-auth weekly.

YouTube is the only platform that hands us a true per-second curve by API. Since the Short is the same cut as the
reel, the YouTube curve is the best machine-readable stand-in for "where viewers leave", with the caveat that the
Shorts audience differs from the Instagram one. [ours]

---

## 4. Messaging and comments (for later agents)

| Capability | Endpoint | Permission (Facebook Login) | Own account without App Review | Limits |
|---|---|---|---|---|
| Read comments and replies | `GET /{media}/comments`, `GET /{comment}/replies` | `instagram_basic`, `instagram_manage_comments`, `pages_read_engagement` | **Yes** (Standard Access). Works today [live] | General rate limit |
| Reply, hide, unhide, delete, disable comments | `POST /{comment}/replies`, `POST /{comment}`, `DELETE /{comment}`, `POST /{media}` | same | Yes per COMMENTS; write calls not tested (read-only job) | Replies can be batched |
| Like a comment | `POST /{ig-user}/likes` | `instagram_manage_engagement` (new 2026-04-22) | [unverified] | |
| Comment webhooks | `comments`, `live_comments` | same | App must be published (Live mode); without approved review, webhooks arrive only for people with a role on the app (IM_WEBHOOKS). So for the public's comments: poll, or go through review | |
| Private reply (DM to a commenter) | `POST /{ig-user}/messages` with `recipient.comment_id` | + `instagram_manage_messages` | Needs messaging access, see below | One message per comment, within 7 days of the comment; follow-ups only if the person answers, within 24 h; 750 calls per hour per account |
| Read DMs | `GET /{ig-user}/conversations`, `/{conversation}?fields=messages` | `instagram_manage_messages` | Today: `HTTP 403 (#230) Requires instagram_manage_messages permission` [live] | 2 calls per second; request-folder threads idle 30 days are not returned |
| Send DMs | `POST /{ig-user}/messages` | `instagram_manage_messages` | See below | Only after the person messaged us; standard window 24 h; `human_agent` tag gives 7 days (Human Agent feature); 100 calls per second text, 10 per second media |
| Self messaging (test without a second account) | same | same | Yes, Standard Access; no 24 h window | Since 2025-11-10 |

Sources: COMMENTS, PRIVATE_REPLIES, MESSAGING, CONVERSATIONS, SELF_MSG, OVERVIEW (rate limits), IM_OVERVIEW,
IM_WEBHOOKS, IG_CHANGELOG. [official]

**Can a single creator run a DM agent on his own account without review?** The docs conflict:
- APP_REVIEW: an app only for a business you own is Standard Access, "App Review: Not required".
- IM_OVERVIEW (Facebook Login route): "Apps with Standard Access can only interact with people who have a role on the
  app". IM_REVIEW: "Before your app can be used by anyone other than people who have a direct role on the app itself,
  it must first undergo App Review." IM_WEBHOOKS: without approved review, webhooks are sent only for people with a
  role on the app.
- MESSAGING (Instagram Login route): Standard Access for accounts you own, but "Some features may not work properly
  until your app has been granted Advanced Access".

Working reading [ours]: comments on our own account can be handled with no review (polling). Real DM conversations
with followers need Advanced Access for `instagram_manage_messages`, which means App Review (screen recording of the
flow; Meta has a dedicated guide "Apps For Your Own Business") and, per READ_INSIGHTS's general note, Business
Verification for Advanced Access. Whether the Instagram Login route lets an own-account app message the public at
Standard Access is [unverified]; it would need a second app and a real test.

Other rules: automated chats must disclose that they are automated where law requires it (MESSAGING). Policy risk is
on our side: unsolicited DMs are impossible by design (the user must write or comment first).

YouTube side: `commentThreads.list` and `comments.list` 1 unit each; replying costs 50 units; own channel OAuth, no
review. [official, YT_QUOTA]

---

## 5. SaaS landscape

Prices read from vendor pages on 2026-11-11 unless marked. None of these tools was logged into; feature claims are the
vendors' own.

| Tool | Solo price (per month) | What it claims beyond the native apps | Unique vs same API |
|---|---|---|---|
| Metricool | Free (1 brand, 30 days history); Starter $20 annual / $25 monthly; Advanced $53 / $67 | Unlimited history on paid plans, competitor tracking (5 free, 100 paid), hashtag tracker, PDF reports, inbox (IG, FB, TikTok, YouTube), AI assistant credits, Looker Studio and API on Advanced | Same API. Its blog says "looking at your retention curve in Metricool's analytics" (2026-02-04) but shows Instagram's own chart; **[unverified]**, and the API has no such data |
| Buffer | Free (3 channels); Essentials $5 per channel; Team $10 per channel | Scheduling, basic analytics and reports, comments inbox with AI replies, hashtag manager | Same API. Cheapest |
| Later | Starter $18.75; Growth $37.50; Scale $82.50 (billed yearly) | Best time to post, history 3 months to 2 years, inbox from Growth, benchmarking against 20 competitors on Scale, AI credits | Same API |
| Iconosquare | About EUR 33 to 39 (Launch); Scale about EUR 69 to 83 [third party; vendor pricing URL returned 404] | Deep Instagram reporting, industry benchmarks, competitor tracking, exports | Same API. Benchmarks are their aggregate of customer accounts |
| Socialinsider | Adapt $82; Optimize $124; Predict $199; API add-on $100 | Competitor benchmarking on every plan, 15-industry benchmarks, content pillar analysis, MCP connector | Competitor data is public data; own data is the same API |
| Sprout Social | Essentials $79 annual / $99 monthly per seat; Standard $199; Professional $299; Advanced $399 | Smart inbox, competitor reports (Professional+), AI assist, sentiment (Advanced), listening and premium analytics as add-ons | Same API; built for teams |
| Hootsuite | Standard $99; Professional $199; Advanced $399 per user (annual) | Benchmarking (5 to 20 competitors), listening, inbox, AI replies, automated DM responses from Professional | Same API; listening uses third-party web data |
| Agorapulse | Standard $79 / $99; Professional $119 / $149; Advanced $149 / $199 per user | Strong inbox, moderation rules (1 free per profile), saved replies, reports; listening and benchmarking as add-ons | Same API |
| Vista Social | Prices not shown on the page fetched [unverified] | Inbox, DM automations with contact limits, AI assistant, listening add-on from $75, review sites | Same API |
| Statusbrew (Indian origin) | Plan prices not shown; agency $49 per client | Auto-hide comments, rule engine, AI sentiment, listening on Premium | Same API |
| Zoho Social (Indian) | Region-priced, not shown on the page fetched | Scheduling, summary reports, monitoring columns, inbox on Premium, Zia AI credits | Same API |
| Dash Social (Dash Hudson) | Contact sales | "Vision AI" predicts visual performance before posting, benchmarks vs 3 competitors, listening, inbox with sentiment | Prediction model is their own; data is the same API. "Entertainment score" and "retention rate" were not on the pricing page [unverified] |
| Emplifi, Brandwatch (ex Socialbakers / Falcon) | Quote-based enterprise [not fetched; third party says custom] | Listening across the web, benchmarks, care inbox, AI summaries | Listening data is unique (web crawl, licensed feeds); Instagram owned data is the same API |
| Shortimize | Launch $99; Scale $249 | Tracks public short videos across TikTok, Reels, Shorts for any account; outlier detection | Public view counts gathered outside the owner API (method not stated; likely scraping) [unverified] |
| Virlo | Starter $49; Pro $199 [vendor blog, 2026-06] | Flags reels beating a creator's baseline across platforms | Public data, method not stated |
| vidIQ for Instagram | Credits on Free, Boost, Max plans | AI scores recent reels (video, audio, text, voiceover) and suggests hooks; works from a public username, no login (2026-05-05) | Analyses the public video file, not insights. Similar to what Claude can do on our own MP4 |
| Retensis | Free 2 analyses per month [third party] | AI hook scoring, **predicted** retention | A model's guess, not measured retention |
| ManyChat | New tiers since 2026-03-02; Pro about $39 with 2,500 active contacts [third party; vendor page returned 403] | Comment-to-DM flows, keyword triggers, AI replies | Holds Advanced Access for messaging: this is the one thing we cannot do today without App Review |
| Instagram's own AI assistant (Edits app) | Free | Reads reel performance and suggests ideas, hooks, captions (reported 2026-10-01) [third party] | First party: it can use data the API does not expose |

### Does any tool show what the API does not?

- **Retention curve for Instagram reels:** no verified case. A tool could only get it by (a) asking the user to
  upload screenshots, (b) scraping the logged-in app (against Instagram's terms), or (c) showing the Facebook copy's
  curve. Metricool's sentence is the only claim found and its mechanism is not stated: **[unverified]**.
- **Traffic source (Reels tab, Explore, Feed, profile):** no tool claims it.
- **Per-reel follows:** no tool claims it from Instagram; Facebook's `post_video_followers` is the only API source.
- **Genuinely extra:** competitor and industry benchmarks (public data plus the vendor's customer pool), web
  listening and sentiment (enterprise tools), predictions from the vendor's models, a ready inbox with approved
  messaging access, and long history **only from the day you connect** (they snapshot, exactly as we can).
- **Pretty UI over the same API:** post tables, engagement rate, best time to post (computed from `online_followers`
  and past post results), demographics, reports.

---

## 6. Competitor and public data

| Source | What we get | Limits | Status |
|---|---|---|---|
| Business Discovery | Any Business or Creator account by username: `followers_count`, `media_count`, bio fields, and per media `like_count`, `comments_count`, `view_count` (reels; incl. Facebook views for crossposted video since 2026-04-22), `timestamp`, `permalink`, `media_product_type` | No reach, shares, saves, watch time, skip rate. Likes hidden if the owner hides them. No personal or age-gated accounts. `media_url` often missing since 2026-07-30. Platform rate limit | Works today, no review [live: read @instagram, 3 reels with view counts] |
| Hashtag search | Top and recent public media per hashtag | 30 hashtags per 7 days | Blocked [live]: `(#10) To use 'Instagram Public Content Access', your use of this endpoint must be reviewed and approved by Facebook` |
| Comments on other accounts' posts | Not available by API | | |
| Tags and mentions of us | `GET /{ig-user}/tags`, mention webhooks | | Available |
| oEmbed | Embed HTML for a public post; no access token needed since 2026-05-15 | No metrics | [official, IG_CHANGELOG] |
| YouTube Data API | Any public channel or video: `viewCount`, `likeCount`, `commentCount`, subscriber count (rounded), titles, tags, duration, publish time, public comments | 10,000 units per day; no retention, traffic or demographics for others | [official] https://developers.google.com/youtube/v3/docs/videos |
| Facebook Pages | Public Page content of other Pages needs the reviewed "Page Public Content Access" feature | | [from memory, unverified; not fetched] |
| Scraping | Anything visible | Against Instagram's terms; account risk | Not recommended [ours] |

Practical use [ours]: a weekly Business Discovery snapshot of 10 to 20 comparable Hindi story or animation accounts
(followers, views per reel, likes and comments per view, posting gaps) gives the same "benchmark" SaaS tools sell, for
free, and against accounts we actually compete with.

---

## 7. Gaps we can fill ourselves, and hard limits

### 7.1 What neither the native apps nor SaaS give, but we can compute

| Idea | Why only we can do it | Data needed |
|---|---|---|
| **Daily snapshots of every reel** | The API returns lifetime totals only. Daily (hourly in the first 48 h) snapshots give the growth curve: when a reel took off, when it died, the second-wave pattern, Facebook vs Instagram share over time | Media insights, one call per reel per run |
| **Keep account history past 90 days** | Meta deletes it; a SaaS only keeps it from the day it was connected | Account insights per UTC day |
| **Join production metadata to results** | Only we know the script, hook type, length, first line, emotion arc, ending type, music, cover, post time, trial vs normal, narrator CTA. Regress skip rate, completion proxy, shares per 1,000 views and follows against these | `REELS` table in `ig_insights.py` + script files + snapshots |
| **Average-viewer exit line** | `ig_reels_avg_watch_time` mapped onto the script's word timings names the line where the average viewer is gone | Alignment JSON per reel |
| **Three-curve retention view** | Facebook `post_video_retention_graph` (after `read_insights`) + YouTube `audienceWatchRatio` + a manual read of the Instagram app graph, plotted on the same timeline with the script lines | Section 2.3, section 3, one screenshot per reel |
| **Follows per reel (estimate)** | Daily `follows_and_unfollows` and non-follower views attributed to the reel that was live and growing that day; Facebook's `post_video_followers` as a cross-check | Daily account + reel snapshots |
| **Comment theme analysis** | Claude reads all comments per reel (Hindi, Hinglish): themes, which line people quote, requests for part 2, complaints, share intent; compare themes across reels | `GET /{media}/comments` (works) + YouTube comments |
| **Replay and loop score** | `ig_reels_video_view_total_time / views` vs average watch time | Already available |
| **Cross-platform reel card** | One row per story: Instagram, Facebook, YouTube views, watch time, engagement, subscribers and follows | All three APIs |
| **Own benchmark set** | Business Discovery snapshots of chosen peers | Section 6 |
| **Anomaly alerts** | "This reel is at 3x its usual 6-hour pace" or "skip rate above normal" to WhatsApp | Snapshots |

### 7.2 Hard limits no tool gets around

1. Instagram's retention graph, views by source, per-reel follows, per-reel profile visits and per-reel audience
   split are app-only. Manual read or screenshot is the only route.
2. Account-level Instagram data older than 90 days is gone unless snapshotted before.
3. Per-reel history does not exist in the API; only totals at the time of asking.
4. Demographics are account level, top 45 values, two timeframes (7 and 30 days).
5. Other accounts: only followers, counts, likes, comments, reel views.
6. DMs: only inside the 24 h window after the user writes (7 days with the human agent tag); one private reply per
   comment within 7 days; no cold outreach by API.
7. All numbers lag up to 48 h (Meta) or 48 to 72 h (YouTube); reach and skip rate are estimates.
8. The Facebook and YouTube curves describe other audiences than Instagram's.

### 7.3 Build vs buy, in detail

| Option | Cost | Gets us | Misses |
|---|---|---|---|
| Native apps only | Free | The Instagram retention graph and source split (only place they exist) | No history, no joins, manual, three apps |
| Buy a SaaS (Metricool Starter class) | $20 to $25 per month | Ready dashboard, inbox, competitor table, reports, history from the connect date | Nothing beyond our token; no production-data join; no retention; sentiment tools are unlikely to read Hinglish comments well [ours, untested] |
| Build small (recommended) | Our time; APIs free | Everything in 7.1, in our own files, readable by agents | UI polish; DM sending until App Review |
| Buy messaging later (ManyChat class) | About $39 per month [third party] | Comment-to-DM and DM flows with approved access | Only worth it once DMs are a workload |

Recommended order [ours]:
1. A daily snapshot job (launchd or cron) that stores raw JSON per day: all reel metrics, account day totals,
   demographics weekly, `followers_count`, the Page's `video_reels` with `views`. This is the part that cannot be
   recovered later, so it comes before any dashboard. Add the two new reels to the `REELS` table.
2. Add `read_insights` at the next token refresh (Sourabh's login) and pull the Facebook retention graph.
3. Set up YouTube Analytics OAuth (Sourabh's login) and pull retention, traffic source, subscribers per video.
4. One live HTML page over the snapshot store: reel cards, growth curves, the three-curve retention view.
5. Comment theme reports per reel (read-only, works today).
6. Comment reply agent on Standard Access (polling), with Sourabh approving replies (his rule: he picks every comment).
7. DM agent last: decide between App Review and a reviewed tool when volume justifies it.

Risks to say plainly: a dashboard does not make reels better by itself; the measurable wins are the hook (skip rate),
the exit line, and shares per view, which the current script already reports. Keep the build to the snapshot store and
one page until those numbers are being used in script decisions.

---

## 8. Live probes run today (all read-only GET)

| # | Probe | Result |
|---|---|---|
| 1 | Bogus metric on reel insights | Error lists the 23 valid media metrics (section 1.1) |
| 2 | Bogus metric on account insights | Error lists 28 valid account metrics incl. undocumented `content_views`, `quotes`, `threads_*` |
| 3 | `follows`, `profile_visits`, `profile_activity` on a reel | Refused: "does not support the ... metric for this media product type" |
| 4 | Media `breakdown=media_product_type` / `surface` / `source` | Refused; enum is `follow_type, surface_type, action_type, story_navigation_action_type` |
| 5 | `breakdown=surface_type` and `follow_type` on 16 reel metrics | All refused: "Incompatible breakdowns (...) for metric (...)" |
| 6 | `facebook_views`, `crossposted_views`, `total_views` on the 2026-11-06 and 2026-11-09 reels | Work (numbers in section 1.1) |
| 7 | `follower_demographics` (age, this_month) | Returns data now |
| 8 | `content_views` account metric | Empty data set |
| 9 | Account `views` 100 days back | `0`, no error; inconclusive (account 44 days old) |
| 10 | `/{page}/video_reels`, `/{page}/videos` | List crossposted reels with Facebook video ids |
| 11 | Facebook video fields `views`, `post_views`, likes and comments summaries | Work without `read_insights` |
| 12 | `/{video}/video_insights` incl. `post_video_retention_graph` | `403 (#200) read_insights permission missing` |
| 12b | Same edge, name check | 403 (valid name): `post_video_retention_graph`, `total_video_retention_graph`, `post_video_followers`, `blue_reels_play_count`, `fb_reels_total_plays`. 400 (invalid): `post_impressions_unique`, `total_video_views_by_age_bucket_and_gender` |
| 13 | `/{page}/insights?metric=page_video_views` | Empty data set |
| 14 | `/{page}/conversations?platform=instagram` | `403 (#230) Requires instagram_manage_messages permission to manage the object` |
| 15 | Business Discovery on @instagram with `view_count` | Works |
| 16 | `ig_hashtag_search` | `(#10) To use 'Instagram Public Content Access', your use of this endpoint must be reviewed and approved by Facebook` |
| 17 | `GET /{media}/comments` | Works |
| 18 | `GET /{ig-user}?fields=followers_count` | 54,531 followers, 9 media |
| 19 | Probes 1, 2, 3, 4, 5 again on **v27.0** | Identical: same 23 media metrics, same account list, same breakdown enum, all 32 metric and breakdown pairs refused, `follows` refused |

Not tested: any write endpoint; anything on YouTube; `read_insights` (needs a new login); the Instagram Login route.
