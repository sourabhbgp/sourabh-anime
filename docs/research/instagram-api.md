# Instagram official API: posting reels, trial reels, insights (research)

Date: 2026-10-08. Read-only web research from Meta's official docs (current API version shown in
the docs: v25.0). Nothing was logged into or tested against a live account.

Labels used below:
- **[official]** stated on a Meta developer page (URL given).
- **[conflict]** Meta's own pages disagree; both readings are given.
- **[third party, unverified]** from a non-Meta site; treat as a lead, not a fact.
- **[ours]** our engineering note or inference, not from Meta.

Page URLs (short names used below):
- PUB = https://developers.facebook.com/docs/instagram-platform/content-publishing/
- PUB.md = https://developers.facebook.com/documentation/instagram-platform/content-publishing.md
- RESUMABLE = https://developers.facebook.com/docs/instagram-platform/content-publishing/resumable-uploads/
- MEDIA_REF = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media
- CONTAINER = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-container
- LIMIT = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/content_publishing_limit
- IGLOGIN = https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/
- GETSTARTED = https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/get-started
- BIZLOGIN = https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/business-login
- OVERVIEW = https://developers.facebook.com/docs/instagram-platform/overview
- APPREVIEW = https://developers.facebook.com/docs/instagram-platform/app-review
- MEDIA_INS = https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights
- USER_INS = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/insights
- IGMEDIA = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-media
- COMMENTS = https://developers.facebook.com/docs/instagram-platform/comment-moderation
- IGCOMMENT = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-comment
- MENTIONS = https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/mentions
- ERRORS = https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/error-codes
- CHANGELOG = https://developers.facebook.com/docs/instagram-platform/changelog

---

## 0. The one finding that decides the setup

**With Instagram Login, a local file cannot be uploaded. The video must be at a public URL.**

- PUB.md says resumable uploads are "Only for apps that have implemented Facebook Login for
  Business." [official, PUB.md, RESUMABLE]
- PUB's login table lists `rupload.facebook.com` only in the Facebook Login column; Instagram Login
  uses `graph.instagram.com` only. [official, PUB]
- Otherwise "the media must be hosted on a publicly accessible server at the time of the attempt"
  ("We will cURL your image using the passed in URL"). [official, PUB.md]
- No official page shows `rupload` with an Instagram User token. A third-party blog reads the
  restriction the same way. [third party, unverified: https://adaptlypost.com/blog/instagram-resumable-upload]

So the choice is: Instagram Login (no Page, simpler) plus a public URL for each 150 to 230 MB MP4,
or Facebook Login for Business (Page linked to the IG account) with direct local upload. See section 7.

---

## 1. Setup

### 1.1 Two API variants [official, PUB, OVERVIEW, IGLOGIN]

| | Instagram API with Instagram Login | Instagram API with Facebook Login |
|---|---|---|
| Login | Business Login for Instagram | Facebook Login for Business |
| Facebook Page | Not required | Required (linked to the IG account) |
| Token | Instagram User access token | Facebook User or Page access token |
| Host | `graph.instagram.com` | `graph.facebook.com`, plus `rupload.facebook.com` for video bytes |
| Publish scopes | `instagram_business_basic`, `instagram_business_content_publish` | `instagram_basic`, `instagram_content_publish`, `pages_read_engagement` (+ `ads_management`/`ads_read` if the user has a Business Manager role on the Page) |
| Resumable / local upload | No | Yes |
| Trial reels (`trial_params`) | Yes (official example uses graph.instagram.com) | Yes |
| AI label (`is_ai_generated`) | Yes | Yes |
| Insights | Yes (since 2025-01-21) | Yes, plus `total_*` metrics that include ads/Facebook |
| Hashtag search, product tagging, ads, partnership label | No | Yes |
| Delete media via API | No (DELETE listed as Facebook Login only, IGMEDIA) | Yes (`instagram_manage_contents`) |
| Insights webhooks | Not supported (MEDIA_INS) | Supported |

- APPREVIEW: "Your app can either use Facebook Login or Instagram Login but not both." [official]
- IGLOGIN: "This API setup cannot access ads or tagging." [official]
- Instagram Login launched 2024-07-23; insights for it 2025-01-21. [official, CHANGELOG]

### 1.2 App creation and access level

- Create a **Business** type app in the Meta App Dashboard; if the existing app is not Business
  type, create a new one and select Business. [official, GETSTARTED]
- Standard Access is "the default access level for all apps and limits the data your app can get."
  Advanced Access "requires App Review and Business Verification." [official, OVERVIEW]
- APPREVIEW scenario table: "own business" with Instagram Login (or Facebook Login) = **Standard
  Access, App Review not required**. Tech Provider serving many businesses = Advanced Access, App
  Review required. [official, APPREVIEW]
- COMMENTS and MENTIONS: Standard Access covers accounts "you own or manage and have added to your
  app in the App Dashboard." [official]
- Development vs Live app mode for own-account use is not stated on APPREVIEW.
- So for our own account only: **no App Review, no Business Verification.** [official, inferred
  from APPREVIEW table]
- Use case label seen in third-party guides: "Manage messaging & content on Instagram", then
  "API setup with Instagram login". [third party, unverified:
  https://help.elegantthemes.com/en/articles/15175737-how-to-connect-the-instagram-feed-module-with-an-instagram-account-in-divi-5]
- Roles/testers: guides say add the account under App Roles, role "Instagram Tester", then accept
  in Instagram under Settings > Apps and Websites > Tester Invites. Meta's current pages fetched
  here do not describe this step. [third party, unverified:
  https://docs.t3planet.de/en/latest/ExtNsInstagram/InstagramApiToken/Index.html]
  [ours] If Sourabh's Facebook account is the app admin and the IG account is added in the
  dashboard's API setup page, a tester invite may not be needed; check in the dashboard.

### 1.3 Scopes (Instagram Login) [official, IGLOGIN, BIZLOGIN]

- `instagram_business_basic`
- `instagram_business_content_publish`
- `instagram_business_manage_comments`
- `instagram_business_manage_messages`
- `instagram_business_manage_insights` (listed as required on MEDIA_INS and USER_INS)

Old values `business_basic`, `business_content_publish`, `business_manage_comments`,
`business_manage_messages` were deprecated 2025-01-27. [official, BIZLOGIN, CHANGELOG]

[conflict] APPREVIEW spells the publish permission `instagram_business_content_publishing`; every
other page uses `instagram_business_content_publish`. APPREVIEW's Instagram Login list also omits
`instagram_business_manage_insights`. Use the exact strings the dashboard permissions screen shows.

### 1.4 Tokens and lifetimes [official, BIZLOGIN, GETSTARTED, OVERVIEW]

- **Dashboard token** (no login flow needed): App Dashboard > Instagram > "API setup with Instagram
  business login" > "Generate token" next to the account > log into Instagram > copy. Lasts
  **60 days**. [official, GETSTARTED]
- **OAuth flow**: `https://www.instagram.com/oauth/authorize?client_id=..&redirect_uri=..&response_type=code&scope=..`
  The code is valid 1 hour, single use; strip trailing `#_`. Exchange at
  `POST https://api.instagram.com/oauth/access_token` (grant_type=authorization_code) for a
  short-lived token (1 hour), then `GET https://graph.instagram.com/access_token?grant_type=ig_exchange_token&client_secret=..&access_token=..`
  for a **long-lived token, 60 days** (`expires_in` about 5,184,000 s). Must be server side (app secret).
- **Refresh**: `GET https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=..`
  Conditions: token at least 24 hours old, not expired, user granted `instagram_business_basic`.
  Returns a token valid another 60 days. An unrefreshed token expires at 60 days and cannot be
  refreshed; log in again. [official, BIZLOGIN]
- `GET /me?fields=user_id,username` returns the IG user id used in all paths. Other fields:
  `id`, `name`, `account_type`, `profile_picture_url`, `followers_count`, `follows_count`,
  `media_count`. [official, GETSTARTED]
- General call rate: Business Use Case rate limiting, "Calls within 24 hours = 4800 * Number of
  Impressions". [official, OVERVIEW] Irrelevant at our volume. [ours]

---

## 2. Publishing reels

### 2.1 Flow [official, PUB, MEDIA_REF]

1. `POST /{ig-user-id}/media` with `media_type=REELS` creates a **container**, returns `{"id": ...}`
   (resumable also returns `uri`).
2. Video processing is asynchronous: poll `GET /{container-id}?fields=status_code` until `FINISHED`.
3. `POST /{ig-user-id}/media_publish` with `creation_id={container-id}`, returns `{"id": "<IG_MEDIA_ID>"}`.

A published reel returns `media_type=VIDEO`; use `media_product_type` (`REELS`) to identify it.
[official, PUB] [conflict] IGMEDIA's field table marks `media_product_type` as Facebook Login
only, yet the comment webhook payload for Instagram Login carries it (COMMENTS). Verify with a live call.

### 2.2 Parameters of POST /{ig-user-id}/media for REELS [official, MEDIA_REF unless noted]

| Parameter | Meaning |
|---|---|
| `media_type` | `REELS` (required) |
| `video_url` | Public URL; Meta fetches it. Required unless resumable. URLs must use the HTTP IETF standard character set |
| `upload_type` | `resumable` for the rupload protocol (Facebook Login only, see section 0) |
| `caption` | Max **2,200 characters, 30 hashtags, 20 @ tags** |
| `cover_url` | Public image URL for the Reels tab cover; **overrides** `thumb_offset` if both set |
| `thumb_offset` | Milliseconds into the video for the cover frame, default 0. Must be within the video length (error 2207057) |
| `share_to_feed` | `true` lets the reel appear in Feed and Reels tabs; `false` Reels only; not a placement guarantee |
| `collaborators` | Up to 3 Instagram usernames |
| `location_id` | Facebook Page ID of a location with location data, else `INSTAGRAM_PLATFORM_API__INVALID_LOCATION_ID` |
| `user_tags` | Array of `{"username": ..., "x": ..., "y": ...}`; x/y required for images, optional for stories; reels not stated |
| `audio_name` | Name for the reel's original audio; can be renamed only once |
| `trial_params` | `{"graduation_strategy": "MANUAL" or "SS_PERFORMANCE"}`; requires `media_type=REELS` |
| `is_ai_generated` | `true` applies the AI info label at publish (added 2026-06-22, CHANGELOG; both login types per PUB) |
| `alt_text` | **Not supported for reels** (images only, up to 1,000 chars) [official, PUB, MEDIA_REF] |
| `branded_content_sponsor_ids`, `is_paid_partnership` | Partnership label; Facebook Login only |
| Comments disabled | **No parameter on create.** Turn off after publish with `POST /{ig-media-id}?comment_enabled=false` (needs `instagram_business_manage_comments`) [official, IGMEDIA] |

Other rules: containers expire after **24 hours**; max **400 containers** created per rolling 24 hours;
music tagging only with original audio; account privacy settings apply at publish. [official, MEDIA_REF]

[conflict / unverified] MEDIA_REF's resumable syntax lists the optional fields without `video_url`,
`share_to_feed` and `trial_params`. Whether a trial reel can be created with `upload_type=resumable`
is not stated anywhere. Test before relying on it.

### 2.3 Trial reels

- "Trial reels are reels that are only shared to non-followers." Add `trial_params` with
  `graduation_strategy`: `MANUAL` (graduate by hand in the Instagram app) or `SS_PERFORMANCE`
  (graduates automatically if it performs well). [official, PUB.md]
- Added to the API 2025-12-03. [official, CHANGELOG]
- **Graduation via API: not documented on any Meta page.** Ayrshare states graduation "is not
  currently exposed by Meta's API and must be performed manually in the Instagram app."
  [third party, unverified: https://www.ayrshare.com/apis/post/social-networks/instagram]
- bundle.social says trial reels need a public Creator or Business account and not every account
  has access. [third party, unverified: https://info.bundle.social/api-reference/platforms/instagram]
- No official field was found to read a trial reel's trial or graduated state. [official absence, IGMEDIA]

### 2.4 Resumable upload (Facebook Login for Business only) [official, RESUMABLE, PUB]

1. `POST https://graph.facebook.com/v25.0/{ig-user-id}/media?media_type=REELS&upload_type=resumable&caption=...`
   returns `{"id": "<CONTAINER_ID>", "uri": "https://rupload.facebook.com/ig-api-upload/v25.0/<CONTAINER_ID>"}`.
2. `POST https://rupload.facebook.com/ig-api-upload/v25.0/<CONTAINER_ID>` with headers
   `Authorization: OAuth <TOKEN>`, `offset: 0`, `file_size: <bytes>`, body = file bytes
   (`--data-binary @file.mp4`). Or header `file_url: <public URL>` and no body.
   Success: `{"success":true,"message":"Upload successful."}`. Failure: `debug_info` with
   `retriable`, `type` (e.g. `ProcessingFailedError`), `message`.
3. Resume: `GET /<CONTAINER_ID>?fields=id,status,status_code,video_status`; read
   `video_status.uploading_phase.bytes_transferred` and resend step 2 with `offset` = that value.
   `video_status.processing_phase.status` shows processing.

### 2.5 Container status [official, CONTAINER, PUB]

`GET /{container-id}?fields=status_code,status` (also `copyright_check_status`).

| status_code | Meaning |
|---|---|
| `IN_PROGRESS` | Still processing |
| `FINISHED` | Ready to publish |
| `ERROR` | Failed; `status` holds an error subcode (see ERRORS) |
| `EXPIRED` | Not published within 24 hours |
| `PUBLISHED` | Already published |

`copyright_check_status`: `matches_found` true/false and `status` in `not_started`, `in_progress`,
`completed`, `error`. [official, CONTAINER]

Meta's guidance: "We recommend querying a container's status once per minute, for no more than 5
minutes." [official, PUB.md] [ours] A 200 MB, 3 minute reel may take longer to process; poll each
60 s and allow more than 5 minutes before giving up, then treat a stuck container as failed.

### 2.6 Publishing limit [official, PUB, LIMIT]

[conflict] PUB: "Instagram accounts are limited to 100 API-published posts within a 24-hour moving
period." PUB's carousel section and LIMIT: **50** per 86,400 s. Enforced at `media_publish`; error
2207042 when hit. `GET /{ig-user-id}/content_publishing_limit?fields=quota_usage,config` returns
`quota_usage` and `config.quota_total` / `config.quota_duration`; `since` must be within the last
24 hours. Read the endpoint at runtime. We post at most a few a day, so either number is fine. [ours]

### 2.7 Reel video specs via API [official, MEDIA_REF]

- Container MOV or MP4, **no edit lists, moov atom at the front**.
- Video HEVC or H.264, progressive, closed GOP, 4:2:0.
- **23 to 60 fps**. Max width **1920 px**. Aspect ratio 0.01:1 to 10:1, 9:16 recommended.
- Video bitrate VBR, **25 Mbps max**.
- Audio AAC, **48 kHz max**, mono or stereo, 128 kbps (the page does not say if this is a cap or a target).
- Duration **3 s to 15 min**. File size **300 MB max**.
- Older third-party guides still say 90 s max for API reels; Meta's reference says 15 min.
  [third party, unverified: https://www.postproxy.dev/how-to/schedule-instagram-reels/]

Our files (1080x1920 H.264, AAC, 2 to 3 min, 150 to 230 MB, so roughly 7 to 15 Mbps) fit. [ours]

### 2.8 Cover image specs [official, MEDIA_REF, PUB]

- **JPEG only** (PUB: "JPEG is the only supported image format"), max **8 MB**, sRGB (others
  converted), 9:16 recommended (else the middle 9:16 is used; for Feed the middle 1:1 square).
- Must be on a public server (`cover_url`), for both login types.
- Our cover is PNG: convert to JPEG before upload. [ours]

---

## 3. Insights

### 3.1 Reel media metrics: `GET /{ig-media-id}/insights?metric=...` [official, MEDIA_INS]

Available for REELS:

| Metric | Note |
|---|---|
| `views` | Plays on Instagram ("in development") |
| `reach` | Unique accounts, estimated |
| `likes` | Organic |
| `comments` | Organic |
| `shares` | |
| `saved` | |
| `total_interactions` | Likes + saves + comments + shares net of removals ("in development") |
| `ig_reels_avg_watch_time` | Average play time (unit not stated on the page) |
| `ig_reels_video_view_total_time` | Total play time incl. replays ("in development") |
| `reels_skip_rate` | Share of views skipped in the first 3 s, estimated (added 2025-12-03) |
| `reposts` | Reposts minus deleted |
| `facebook_views` | Plays on Facebook (crossposted or recommended) |
| `crossposted_views` | IG + FB plays; errors if not shared to Facebook |
| `total_likes`, `total_comments`, `total_views` | Include ads/Facebook; **Facebook Login only** |

**Not available for REELS:** `follows`, `profile_visits`, `profile_activity` (FEED and STORY only).
[official, MEDIA_INS]

Deprecated: `plays`, `clips_replays_count`, `ig_reels_aggregated_all_plays_count`, `impressions`
(v22.0+, all versions 2025-04-21); `video_views` (v21.0+, all versions 2025-01-08). `views` replaced
them (2025-01-21). [official, CHANGELOG] `impressions` still readable for media created before
2024-07-02. [official, MEDIA_INS]

Delay and retention: data "can be delayed up to 48 hours"; metrics stored up to **2 years**;
unavailable data returns an empty set, not 0. Period for media insights is effectively `lifetime`.
[official, MEDIA_INS]

Permissions (Instagram Login): `instagram_business_basic`, `instagram_business_manage_insights`.
[official, MEDIA_INS]

Also on the media object (IGMEDIA): `like_count`, `comments_count`, `permalink`, `timestamp`
(ISO 8601 **UTC**), `thumbnail_url`, `is_shared_to_feed`, `is_comment_enabled`, `is_ai_generated`.
`saved_count`, `shares_count`, `reposts_count` are Facebook Login only. [official, IGMEDIA]

### 3.2 Account insights: `GET /{ig-user-id}/insights` [official, USER_INS]

Metrics (period `day` unless noted): `accounts_engaged`, `comments`, `follows_and_unfollows`
(breakdown `follow_type`), `likes`, `profile_links_taps`, `reach` (time_series or total_value;
breakdowns `media_product_type`, `follow_type`), `replies`, `reposts`, `saves`, `shares`,
`total_interactions`, `views` (breakdowns `follower_type`/`follow_type` [conflict on name],
`media_product_type`), and `follower_demographics` / `engaged_audience_demographics` (period
`lifetime`, `timeframe=this_week|this_month`, breakdown `age|city|country|gender`).

- `metric_type=total_value` or `time_series`; `since`/`until` are UNIX timestamps, default last 24 h.
- `last_14_days`, `last_30_days`, `last_90_days`, `prev_month` timeframes are no longer supported from v20.0.
- `follower_count` and `online_followers` are not available under 100 followers; `online_followers`
  covers the last 30 days only. We have about 5,800, so fine. [ours]
- Delay up to 48 hours; retention not stated. `impressions` deprecated 2025-04-21.

---

## 4. Comments and mentions (Instagram Login) [official, COMMENTS, IGCOMMENT, MENTIONS]

Scopes: `instagram_business_basic`, `instagram_business_manage_comments`.

- Read: `GET /{ig-media-id}/comments` (fields e.g. `id,text,timestamp,username,like_count,hidden,replies`);
  `GET /{ig-comment-id}/replies`.
- Reply: `POST /{ig-comment-id}/replies` with `message`.
- Hide/unhide: `POST /{ig-comment-id}?hide=true|false`; the owner's own comments always show.
- Delete: `DELETE /{ig-comment-id}` (media owner can delete comments on their media).
- Turn comments off/on for a post: `POST /{ig-media-id}?comment_enabled=false|true`.
- **Pinning a comment: not in any API page fetched.** Treat as app-only.
- Webhooks: `comments` field; Meta "strongly recommend[s] using webhooks to prevent rate limiting."
- Mentions: `GET /{ig-user-id}/tags` (media where we were tagged); reply where @mentioned with
  `POST /{ig-user-id}/mentions`. Story mentions not supported.

---

## 5. Gotchas

### 5.1 Error subcodes [official, ERRORS]

| Code / subcode | Meaning | Fix |
|---|---|---|
| -2 / 2207003 | Media download timed out | Retry (faster host) |
| -2 / 2207020 | Media expired | New container |
| -1 / 2207001 | Instagram server error | Retry |
| -1 / 2207032 | Media creation failed | Retry |
| -1 / 2207053 | Unknown upload error, mostly video | New container, retry |
| 1 / 2207057 | Thumbnail offset outside video | Offset in ms within length |
| 4 / 2207051 | Action flagged as spam | Appeal |
| 9 / 2207042 | Daily publishing limit reached | Next day |
| 24 / 2207006 | Media not found (permissions or expired token) | New container |
| 24 / 2207008 | Container missing or expired | Retry 1 to 2 times over 30 s to 2 min, then new container |
| 25 / 2207050 | Account restricted, inactive or checkpointed | Sign in to the app, clear the checkpoint |
| 100 / 2207023 | Unknown media type | |
| 100 / 2207040 | More than 20 @ tags | |
| 352 / 2207026 | Unsupported video format | MOV/MP4 per spec |
| 9004 / 2207052 | Media could not be fetched from URI | Public, valid URL |
| 9007 / 2207027 | Media not ready | Wait for `FINISHED` |
| 36000 / 2207004 | Image over max size | Under 8 MiB |
| 36001 / 2207005 | Unsupported image format | JPEG |
| 36004 / 2207010 | Caption too long | 2,200 chars, 30 hashtags, 20 @ tags |

Codes 2207076 and 2207082 are not on the official page; not described here.

### 5.2 Other

- **Video processing failures**: most come from spec breaks: moov atom not at front (use
  `ffmpeg -movflags +faststart`), edit lists, open GOP, fps outside 23 to 60, audio over 48 kHz.
  [official spec in MEDIA_REF; the ffmpeg flag is ours]
- **Caption**: 2,200 chars, 30 hashtags, 20 @ tags. [official, MEDIA_REF, ERRORS]
- **Encoding** [ours]: send parameters as a JSON body or form fields (`curl --data-urlencode`), not a
  hand-built query string, so `#` (which would start a URL fragment), `&`, newlines and Devanagari
  or emoji survive. UTF-8 JSON handles emoji fine. Hindi text: write the caption to a UTF-8 file
  and pass it with `--data-urlencode caption@caption.txt`.
- **Timezone**: API timestamps are ISO 8601 UTC (IGMEDIA). There is no publish-time parameter, so
  timezone only matters for our own scheduler (IST = UTC+5:30). [official + ours]
- **Scheduling: not supported.** No `scheduled_publish_time` or similar exists in MEDIA_REF; the
  publish happens when `media_publish` is called, and containers expire after 24 hours, so a
  container can be prepared up to a day ahead and published by our own timer.
  [official absence, MEDIA_REF; third party agrees: https://www.postproxy.dev/how-to/schedule-instagram-reels/]
- **Page Publishing Authorization / 2FA**: with Facebook Login, a linked Page that requires PPA or
  2FA blocks publishing until done. [official, PUB, MEDIA_REF]
- **Public URL must stay reachable** until the container is `FINISHED`; a slow host gives 2207003. [official ERRORS + ours]
- **Polling**: do not hammer; once per minute. [official, PUB.md]

---

## 6. Request examples

Instagram Login host and v25.0 unless marked. `$TOKEN` = long-lived Instagram User token,
`$IG_ID` = our `user_id`.

**Token check (who am I, is the token alive)** [official endpoint, GETSTARTED]
```bash
curl -s "https://graph.instagram.com/v25.0/me?fields=user_id,username,account_type,followers_count&access_token=$TOKEN"
```

**Refresh token (every ~50 days; must be at least 24 h old)** [official, BIZLOGIN]
```bash
curl -s "https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=$TOKEN"
# -> {"access_token":"...","token_type":"bearer","expires_in":5183944}
```

**Create a normal reel container (Instagram Login, public URL)** [official params, MEDIA_REF]
```bash
curl -s -X POST "https://graph.instagram.com/v25.0/$IG_ID/media" \
  --data-urlencode "media_type=REELS" \
  --data-urlencode "video_url=https://<public-host>/reel.mp4" \
  --data-urlencode "cover_url=https://<public-host>/cover.jpg" \
  --data-urlencode "caption@caption.txt" \
  --data-urlencode "share_to_feed=true" \
  --data-urlencode "access_token=$TOKEN"
# -> {"id":"<CONTAINER_ID>"}
```

**Create a trial reel container (Instagram Login, public URL)** [official, PUB example in JSON]
```bash
curl -s -X POST "https://graph.instagram.com/v25.0/$IG_ID/media" \
  -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
  -d @- <<'JSON'
{
  "media_type": "REELS",
  "video_url": "https://<public-host>/reel.mp4",
  "cover_url": "https://<public-host>/cover.jpg",
  "caption": "<caption, UTF-8>",
  "trial_params": { "graduation_strategy": "MANUAL" }
}
JSON
```

**Create reel container with resumable local upload (Facebook Login for Business only)** [official, RESUMABLE, MEDIA_REF]
```bash
# 1. open the session (Facebook Login token, graph.facebook.com)
curl -s -X POST "https://graph.facebook.com/v25.0/$IG_ID/media" \
  --data-urlencode "media_type=REELS" \
  --data-urlencode "upload_type=resumable" \
  --data-urlencode "cover_url=https://<public-host>/cover.jpg" \
  --data-urlencode "caption@caption.txt" \
  --data-urlencode "access_token=$FB_TOKEN"
# -> {"id":"<CONTAINER_ID>","uri":"https://rupload.facebook.com/ig-api-upload/v25.0/<CONTAINER_ID>"}

# 2. send the local file
curl -s -X POST "https://rupload.facebook.com/ig-api-upload/v25.0/<CONTAINER_ID>" \
  -H "Authorization: OAuth $FB_TOKEN" \
  -H "offset: 0" \
  -H "file_size: $(stat -f%z reel.mp4)" \
  --data-binary "@reel.mp4"
# -> {"success":true,"message":"Upload successful."}

# 3. if interrupted: read bytes_transferred and resend step 2 with that offset
curl -s "https://graph.facebook.com/v25.0/<CONTAINER_ID>?fields=id,status,status_code,video_status" \
  -H "Authorization: OAuth $FB_TOKEN"
```
Adding `trial_params` to step 1 is not shown in Meta's resumable syntax: untested. Note the cover
still needs a public `cover_url` (or use `thumb_offset`).

**Poll status** [official, CONTAINER]
```bash
curl -s "https://graph.instagram.com/v25.0/<CONTAINER_ID>?fields=status_code,status&access_token=$TOKEN"
# repeat every 60 s until "FINISHED"; stop on ERROR / EXPIRED
```

**Publish** [official, PUB]
```bash
curl -s -X POST "https://graph.instagram.com/v25.0/$IG_ID/media_publish" \
  --data-urlencode "creation_id=<CONTAINER_ID>" \
  --data-urlencode "access_token=$TOKEN"
# -> {"id":"<IG_MEDIA_ID>"}
curl -s "https://graph.instagram.com/v25.0/<IG_MEDIA_ID>?fields=permalink,timestamp,is_shared_to_feed&access_token=$TOKEN"
```

**Publishing quota** [official, LIMIT]
```bash
curl -s "https://graph.instagram.com/v25.0/$IG_ID/content_publishing_limit?fields=quota_usage,config&access_token=$TOKEN"
```

**Reel insights** [official metric names, MEDIA_INS]
```bash
curl -s "https://graph.instagram.com/v25.0/<IG_MEDIA_ID>/insights?metric=views,reach,likes,comments,shares,saved,total_interactions,ig_reels_avg_watch_time,ig_reels_video_view_total_time,reels_skip_rate,reposts&access_token=$TOKEN"
```

**Account insights, last 7 days** [official, USER_INS]
```bash
curl -s "https://graph.instagram.com/v25.0/$IG_ID/insights?metric=reach,views,accounts_engaged,total_interactions,follows_and_unfollows&period=day&metric_type=total_value&since=$(date -v-7d +%s)&until=$(date +%s)&access_token=$TOKEN"
```

---

## 7. Recommended setup for us

1. **Start with Instagram Login, own account, Standard Access, no App Review.** One Business type
   app in the Meta dashboard, add the Instagram use case, add @sourabh.anime on "API setup with
   Instagram business login", press Generate token (60 days). No OAuth server needed. Scopes:
   basic, content_publish, manage_comments, manage_insights. Store the token in a git-ignored
   `.env`; a small script refreshes it every ~50 days. (Logging in and app creation are Sourabh's
   actions.)
2. **Video hosting is the one real cost of this choice.** Instagram Login needs the MP4 and cover
   JPEG at a public HTTPS URL while Meta fetches them. Free option [ours]: serve the files from the
   Mac for a few minutes through a temporary tunnel (for example the open-source `cloudflared`
   quick tunnel) and close it after `FINISHED`. Risk: a 200 MB fetch over home upload speed may
   time out (2207003); test once with a real reel. If it is unreliable, switch per point 3.
3. **Fallback: Facebook Login for Business** if hosting is a problem or if we want media delete,
   `saved_count`/`shares_count`, or `total_views`. It allows direct local upload via rupload with
   resume. Needs facebook.com/sourabh.anime linked to the Instagram account (link status not
   checked here) and Page scopes. Still needs a public URL for `cover_url` (or use `thumb_offset`).
   The app must pick one login type, not both (APPREVIEW).
4. **Pipeline changes before first API post** [ours, from MEDIA_REF specs]: re-mux with
   `-movflags +faststart`, keep 30 fps, AAC 48 kHz, stay under 300 MB and 25 Mbps; export the cover
   as JPEG under 8 MB, sRGB. Keep caption under 2,200 chars and 30 hashtags; send it from a UTF-8 file.
5. **Posting script**: create container, poll every 60 s (allow up to ~15 min for a 3 min reel),
   publish, read back `permalink`. Optional `is_ai_generated=true` is Sourabh's call (art is AI).
   No scheduling exists: to post at a set IST time, run our own timer; a container can be made up
   to 24 h before.
6. **Trial reels**: same script plus `trial_params.graduation_strategy` = `MANUAL` (graduate by
   hand in the app) or `SS_PERFORMANCE` (auto). Graduation itself is app-only as far as anyone
   documents. First check that the account has trial reels in the app.
7. **Insights**: a daily read of each reel's `views, reach, likes, comments, shares, saved,
   total_interactions, ig_reels_avg_watch_time, reels_skip_rate` and account `follows_and_unfollows`
   into `docs/analytics.md`. Read numbers at least 48 hours after posting (delay up to 48 h).
   Follows and profile visits per reel are not in the API.
8. **Comments**: read, reply, hide via API; no pinning (and we do not pin on story reels anyway).
9. **Nothing posts itself** stays the rule: the script runs only on Sourabh's explicit go per reel.

Third-party sources used (unverified):
- https://adaptlypost.com/blog/instagram-resumable-upload
- https://www.ayrshare.com/apis/post/social-networks/instagram
- https://info.bundle.social/api-reference/platforms/instagram
- https://www.postproxy.dev/how-to/schedule-instagram-reels/
- https://docs.t3planet.de/en/latest/ExtNsInstagram/InstagramApiToken/Index.html
- https://help.elegantthemes.com/en/articles/15175737-how-to-connect-the-instagram-feed-module-with-an-instagram-account-in-divi-5
