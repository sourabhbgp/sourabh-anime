# Instagram posting and insights tools (research, 2026-10-08)

Question: what is the best way for Claude Code on a Mac to post reels (normal and trial) and read insights for our
own account (@sourabh.anime), using only Meta's official API and no tool that breaks Instagram's terms.
All facts checked on 2026-10-08. Each fact carries its source. "Inference" marks my own reading, not a source.

Companion doc: `docs/research/instagram-api-setup.md` (the one-time app setup). This research changes two things in it:
the login type (consider Facebook Login, section 5) and how the video gets to Meta (section 5.2).

## Short answer

- Write our own small Python script that calls Meta's official Instagram API directly, wrapped in a Claude Code skill
  `insta-upload`. No scheduler, no community MCP server.
- Default: **Instagram Login** (setup already written in `instagram-api-setup.md`) plus a temporary Cloudflare quick
  tunnel that serves the MP4 and the cover for a few minutes. Facebook Login can upload the MP4 bytes directly, but
  our designed cover still needs a public URL, so a tunnel is needed either way (section 5.2).
- Trial reels are in the official API (`trial_params`, since 2025-12-03). Graduating a trial to followers is app-only.
- Meta now has official MCP servers. The **Social Technologies MCP** (the dashboard banner) is a developer helper only:
  it cannot post or read insights. A separate **Instagram Business MCP** that publishes reels is being rolled out but its
  docs are empty and it advertises no insights scope: watch it, do not build on it yet.
- Token in the macOS Keychain, not a `.env` file.

## 1. Official Meta tooling

### 1.1 The Instagram API itself (content publishing and insights)

- Two flavours. **Instagram Login**: host `graph.instagram.com`, Instagram User token, permissions
  `instagram_business_basic`, `instagram_business_content_publish`. **Facebook Login for Business**: host
  `graph.facebook.com` plus `rupload.facebook.com` "for resumable video uploads", Facebook Page token, permissions
  `instagram_basic`, `instagram_content_publish`, `pages_read_engagement`. Both offer Standard and Advanced access.
  https://developers.facebook.com/docs/instagram-platform/content-publishing
- Reel flow: POST `/<IG_ID>/media` with `media_type=REELS` and `video_url`, poll the container, then POST
  `/<IG_ID>/media_publish` with `creation_id`. Container `status_code` is one of `EXPIRED` (not published within 24 h),
  `ERROR`, `FINISHED`, `IN_PROGRESS`, `PUBLISHED`; Meta suggests polling once a minute for at most 5 minutes.
  A published reel reports `media_type=VIDEO`; ask for `media_product_type` to see `REELS`.
  https://developers.facebook.com/docs/instagram-platform/content-publishing
- **Trial reels**: optional `trial_params` object on the create-media call, `graduation_strategy` `MANUAL` (graduate
  in the app) or `SS_PERFORMANCE` (auto-graduates if it performs well). Added to the API on 2025-12-03.
  https://developers.facebook.com/docs/instagram-platform/content-publishing and
  https://developers.facebook.com/docs/instagram-platform/changelog
- Graduating a trial to followers is not exposed by the API (per Ayrshare's docs, not a Meta statement).
  https://www.ayrshare.com/apis/post/social-networks/instagram
- Other reel fields on the create call: `cover_url` (public JPEG, wins over `thumb_offset`), `thumb_offset` (ms),
  `share_to_feed`, `audio_name` (rename only once), `collaborators` (up to 3), `user_tags`, `location_id`,
  `is_ai_generated` (optional AI self-disclosure), `upload_type=resumable`.
  https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media
- Video spec: MOV or MP4, moov atom at the front, H.264 or HEVC, closed GOP, 4:2:0, AAC up to 48 kHz 128 kbps,
  23 to 60 fps, max 1920 px wide, up to 25 Mbps, 3 s to 15 min, 300 MB max. Cover JPEG up to 8 MB, sRGB.
  https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media
- **Resumable (local file) upload** sends the MP4 bytes to `rupload.facebook.com/ig-api-upload/<ver>/<container_id>`
  with headers `Authorization: OAuth <token>`, `offset: 0`, `file_size: <bytes>`. Meta says it is "available only for
  apps that have implemented Facebook Login for Business".
  https://developers.facebook.com/documentation/instagram-platform/content-publishing/resumable-uploads
  A third party reads this the same way: an Instagram Login app "cannot use resumable at all".
  https://adaptlypost.com/blog/instagram-resumable-upload
- Rate limit: the content publishing page says 100 API-published posts per 24 h in one place and 50 in another (a doc
  inconsistency; either is far above our need). Check with `GET /<IG_ID>/content_publishing_limit`.
  https://developers.facebook.com/docs/instagram-platform/content-publishing
- **Reel insights** metrics: `views`, `reach`, `likes`, `comments`, `saved`, `shares`, `reposts`,
  `total_interactions`, `ig_reels_avg_watch_time`, `ig_reels_video_view_total_time`, `reels_skip_rate`,
  `crossposted_views`, `facebook_views`. `follows` and `profile_visits` are not listed for reels. Data can lag up to
  48 h, kept 2 years, missing data comes back empty (not 0); `reach` and `reels_skip_rate` are estimates; several are
  marked "in development". Needs `instagram_business_manage_insights` (Instagram Login) or `instagram_manage_insights`
  (Facebook Login). The docs do not mention trial reels.
  https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights
- Metric history: `plays` and `impressions` deprecated for all versions on 2025-04-21, replaced by `views`.
  https://developers.facebook.com/docs/instagram-platform/changelog
- Tokens (Instagram Login): short-lived token lasts 1 h; exchange with `grant_type=ig_exchange_token`; long-lived
  token lasts 60 days; refresh with `GET graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token` once it
  is at least 24 h old; a token not refreshed within 60 days dies for good.
  https://developers.facebook.com/documentation/instagram-platform/reference/refresh_access_token
- Tokens (Facebook Login): long-lived user token about 60 days; Page tokens taken from a long-lived user token "do not
  have an expiration date and only expire or are invalidated under certain conditions".
  https://developers.facebook.com/docs/facebook-login/guides/access-tokens/get-long-lived/
- Access level: Standard Access is granted automatically, no App Review, and covers people "who have a role on the
  requesting app". That is our case (one account, its owner is the app admin).
  https://developers.facebook.com/docs/graph-api/overview/access-levels/

### 1.2 Graph API Explorer

- Useful for one-off manual calls with Facebook Login tokens. For Instagram Login, the token comes from the app
  dashboard ("API setup with Instagram login" > Generate token), as written in `instagram-api-setup.md`
  (https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login). I found no Meta doc
  that shows Explorer issuing Instagram Login tokens. Not needed once the script exists.

### 1.3 Official SDK

- `facebook-python-business-sdk` (Meta, own license): API v26.0, SDK v26.0.2, last commit 2026-09-17. Its `IGUser`
  class has `create_media` (accepts `trial_params`), `create_media_publish` and `get_insights`. It talks to
  `graph.facebook.com`, so it fits the Facebook Login route only. GitHub issues are closed (bugs go to Meta's own
  channel).
  https://github.com/facebook/facebook-python-business-sdk and
  https://raw.githubusercontent.com/facebook/facebook-python-business-sdk/main/facebook_business/adobjects/iguser.py
- Verdict: adds a large dependency for four HTTP calls. Plain `requests` is simpler and works on both hosts.
- There is no Instagram-specific SDK and no official Instagram CLI. Meta's only CLI is the Ads CLI (Meta Ads AI
  Connectors, launched 2026-04-29, ads only). https://mcp.directory/blog/meta-ads-cli-mcp

### 1.4 Meta's official MCP servers

Overview page: official remote MCP servers, OAuth sign-in with Read and Manage scopes, Claude Code is a validated
client. It warns that an agent can be steered by prompt injection into anything its scopes allow, and advises keeping
apps at Read unless writes are needed. https://developers.facebook.com/documentation/mcp

**Meta Social Technologies MCP (formerly Meta Developer Tools MCP), the dashboard banner.**
- What: a developer helper for apps on developers.facebook.com. Endpoint `https://mcp.facebook.com/devtools`
  (Streamable HTTP). Status "Beta", "rolling out gradually and may not be available to everyone yet". Renamed
  2026-08-18; endpoint and `devtools_` tool prefix unchanged.
  https://developers.facebook.com/documentation/mcp/devtools-mcp and
  https://developers.secure.facebook.com/blog/post/2026/06/30/developer-tools-mcp/ (launch post, 2026-06-30)
- Tools (11): `discovery` (search_docs), `app_list`, `app` (settings, security, restrictions), `app_review`
  (status, history, privileges, requirements), `compliance`, `api_usage` (rate_limits, call_volume, deprecations),
  `webhook_list`, `webhook_manage`, `webhook_test`, `api_changelog`, `skill_invocation`.
  https://developers.facebook.com/documentation/mcp/devtools-mcp
- Can it post or read insights? **No.** "Webhooks are the only area the server can write to." It does not call the
  Instagram API for you. https://developers.facebook.com/documentation/mcp/devtools-mcp
- Auth: OAuth with your Meta developer account, no app ID or secret in config. Scopes per app: Read, or Manage (Read
  plus webhook writes). The protected-resource metadata lists `developer_tools_mcp_app_read`,
  `developer_tools_mcp_app_management`, `business_management`
  (https://mcp.facebook.com/.well-known/oauth-protected-resource/devtools, checked 2026-10-08).
  You sign in again after each client restart. "It looks like this app isn't available" means your account is not in
  the rollout yet. https://developers.facebook.com/documentation/mcp/devtools-mcp
- Claude Code setup (from Meta's page):
  `claude mcp add --transport http meta_social_technologies https://mcp.facebook.com/devtools`, then `/mcp`, pick it,
  sign in.
- Use for us: handy while building the script (find the right endpoint, explain an error code, see rate-limit usage
  and deprecations). Keep the app at Read scope. Optional.

**Instagram Business MCP (pre-release).**
- Meta's MCP llms.txt lists it: "discover Instagram Business accounts, read profiles and media, and publish posts,
  Reels, Stories, and carousels". https://developers.facebook.com/documentation/mcp/llms.txt
- But on 2026-10-08 its doc page has only a title and "last updated 2026-09-25", the `.md` version is 404, and it is
  not in the MCP overview table or navigation.
  https://developers.facebook.com/documentation/mcp/instagram-business-mcp
- The endpoint `https://mcp.facebook.com/instagram` answers 401 (needs sign-in) and advertises scopes
  `instagram_basic` and `instagram_content_publish`
  (https://mcp.facebook.com/.well-known/oauth-protected-resource/instagram, checked 2026-10-08).
- Inference: those are Facebook Login permission names, so it likely works through a linked Facebook Page; and with no
  insights scope it likely cannot read insights. Trial reel support, cover upload and local file upload are unknown.
- Verdict: do not build on it now. Re-check the doc page in a few weeks. It could later replace the posting half of our
  script, never the gates.

**Meta Ads MCP** (`mcp.facebook.com/ads`): ads only, not organic posts. https://developers.facebook.com/documentation/mcp/llms.txt

### 1.5 Meta Business Suite (manual scheduling)

- Schedules normal reels up to 75 days ahead (third-party guide).
  https://recurpost.com/blog/schedule-instagram-reels-with-meta-business-suite
- Trial reels in Business Suite: I found no Meta source either way. The Instagram app itself lets creators schedule
  trial reels.
  https://socialmediatoday.com/news/instagram-allows-creators-to-schedule-trial-reels/816549/
- Not scriptable, so not useful for Claude Code.

## 2. Claude and MCP ecosystem

- **Anthropic skills**: no Instagram skill in Anthropic's skills repo. Community skills exist, for example
  nicepkg/ai-workflow "Instagram API (Graph API)", which runs curl calls but documents image posting only, not reels.
  https://www.skills.sh/nicepkg/ai-workflow/instagram
- **Official MCP registry** (search "instagram", 2026-10-08): about 13 servers, almost all scrapers or data
  resellers (HasData, jojapi, storiesig, AnshumanAtrey "no-login" profile intel), one that drives an Instagram web
  session through instagrapi (co.civai.nova, not official API), and one comment-to-DM tool. None is a Graph API
  reel publisher for your own account.
  https://registry.modelcontextprotocol.io/v0/servers?search=instagram
- **Community Graph API MCP servers** (all MIT, official API, single maintainers; stars and last push from the GitHub
  API on 2026-10-08; none mentions trial reels in its README):

| Repo | Stars | Last push | Notes |
|---|---|---|---|
| jlbadano/ig-mcp | 197 | 2026-02-09 | Facebook Page based; idle since February |
| mcpware/instagram-mcp | 48 | 2026-09-13 | profile, media, insights, publish; Page based |
| oliverames/meta-mcp-server | 47 | 2026-10-07 | 200+ tools across Pages, IG, Threads, Ads |
| mikusnuz/meta-mcp | 26 | 2026-08-29 | IG + Threads, Graph v25.0, 57 tools |
| adelaidasofia/instagram-mcp | 8 | 2026-09-09 | Python, 29 tools |
| AleemHaider/instagram-mcp | 6 | 2026-05-29 | about 24 tools |

  Sources: https://github.com/jlbadano/ig-mcp, https://github.com/mcpware/instagram-mcp,
  https://github.com/oliverames/meta-mcp-server, https://github.com/mikusnuz/meta-mcp,
  https://github.com/adelaidasofia/instagram-mcp, https://github.com/AleemHaider/instagram-mcp,
  https://glama.ai/mcp/servers/mikusnuz/meta-mcp
- A July 2026 roundup confirms Meta had no Instagram MCP then and warns that some community servers use the private
  API with a username and password, which risks a ban. https://www.usecarly.com/blog/instagram-mcp/
- Risk of any community server for us: it holds a publish-capable token, its code changes under us, most need a public
  video URL, none does trial reels, and an MCP tool that can publish is one prompt injection away from posting. Our
  rule "nothing posts itself" is easier to enforce in a 200-line script we own.

## 3. Unofficial libraries (instagrapi, instaloader, private API clients)

- Instagram's Terms bar accessing or collecting information "in unauthorized ways", including "in an automated way
  without our express permission" (per Meta's help center).
  https://help.instagram.com/581066165581870 and https://help.instagram.com/740480200552298
- **instagrapi** uses Instagram's private mobile API and web flows with your login; its own README says "Private API
  automation is fragile in production", advises "prefer official Instagram APIs where they cover your use case", and
  its Telegram support group "has been restricted by Meta". https://github.com/subzeroid/instagrapi
- **instaloader** only downloads (posts, stories, metadata), optionally logged in, "Use at your own risk", not
  endorsed by Instagram. https://instaloader.github.io/
- Verdict: never for posting (terms breach, challenge and ban risk on the one account that matters). Not for reading
  either: the official insights API covers our own numbers, and a logged-in scraper puts the account at the same risk.

## 4. Third-party schedulers with APIs

| Tool | Trial reels | Cost | Source |
|---|---|---|---|
| Ayrshare | Yes, `instagramOptions.trialParams.graduationStrategy`; one .mp4/.mov URL only | from $149/mo, no free tier | https://www.ayrshare.com/apis/post/social-networks/instagram, https://www.ayrshare.com/pricing/ |
| bundle.social | Yes, `data.INSTAGRAM.trialParams` on `type: "REEL"` | free 20 posts/mo, Pro $100/mo | https://info.bundle.social/api-reference/platforms/instagram, https://bundle.social/pricing |
| PostFast | Yes, sends `trial_params` via the official API; claims about 20 trial reels/day cap (third-party claim) | from EUR 12/mo, 7-day trial, API and MCP on every plan | https://postfa.st/blog/instagram-trial-reels, https://postfa.st/pricing |
| Metricool | Yes, from the planner, if Instagram enabled trials for the account | free plan 1 brand, 20 posts/mo | https://metricool.com/instagram-trial-reels/, https://superframeworks.com/articles/best-social-media-scheduling-tools |
| Buffer | "Reminder only" per a competitor's blog (unverified) | free 3 channels | https://postfa.st/blog/instagram-trial-reels (trials), https://buffer.com/resources/buffer-vs-metricool/ (plan) |
| Later | No source found | free 5 posts/profile | https://superframeworks.com/articles/best-social-media-scheduling-tools |

- All of them call the same official API underneath. For one account they add cost, another login holding our token,
  and another media host, and remove nothing: we still need the gates. Insights from them are the same API numbers.
- Only fallback worth noting: bundle.social free tier (20 posts/mo, takes uploads so no public URL of our own) if our
  own upload path ever breaks.
- One June 2026 guide says the API has no trial parameter (https://socialk.it/en/how-to/how-to-use-instagram-trial-reels); Meta's changelog (2025-12-03) settles it: `trial_params` exists.
- Trial eligibility: no official follower threshold; tools report about 1,000 followers but say some accounts have it
  at 200 and not every professional account gets it. https://info.bundle.social/api-reference/platforms/instagram

## 5. Best practice for our case

### 5.1 Direct script vs SDK vs MCP vs scheduler

- **Direct script (chosen)**: about four endpoints (create container, upload, poll, publish) plus insights and token
  refresh. `requests` only, works on both hosts, every call visible, dry run by default, gates enforced in code.
- SDK: only for Facebook Login, heavy, no gain. MCP: official Instagram one not ready, community ones lack trial
  reels and widen the attack surface. Scheduler: paid or capped, adds a third party. (Sources in sections 1 to 4.)

### 5.2 Login choice and getting the video to Meta

- **Option B, Instagram Login (default; already planned in `instagram-api-setup.md`).** Simpler setup, no Page.
  Instagram fetches the video from a public `video_url` and the cover from `cover_url`; one temporary server behind one
  tunnel serves both. Resumable upload is documented as unsupported on this login, so do not plan on it.
- **Option A, Facebook Login for Business (upgrade path).** Needs @sourabh.anime linked to a Facebook Page
  (the guide asks for "A Facebook Page connected to that account"). Gives local-file resumable upload for the video,
  a Page token without fixed expiry, and the SDK.
  https://developers.facebook.com/docs/instagram-platform/instagram-api-with-facebook-login/get-started,
  https://developers.facebook.com/documentation/instagram-platform/content-publishing/resumable-uploads
  But the cover still needs `cover_url` (a public URL) or `thumb_offset` (inference from the reference page: no upload
  variant is documented for the cover), so our designed cover still needs the tunnel. Switch to A only if the Page
  (facebook.com/sourabh.anime, 2026-10-06) is confirmed as a real Page linked to the Instagram account and either the
  cover is baked in as a frame picked with `thumb_offset`, or the Instagram Business MCP later turns out to upload
  covers. Its remaining gains (no token refresh, resumable upload for files near 300 MB) are small for us.
- Hosting choices for the public URL:
  1. **Cloudflare quick tunnel** (first choice): `cloudflared tunnel --url http://localhost:PORT` gives a random
     `trycloudflare.com` hostname, no account, free. Serve a temp directory holding only the MP4 and cover with a
     random file name, stop the tunnel and server as soon as the container is `FINISHED`. Limits: no uptime guarantee,
     200 in-flight requests, hostname changes each run, meant for testing.
     https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/trycloudflare/
     Needs `brew install cloudflared` (free, open source; a download, so ask Sourabh first).
  2. **Cloudflare R2 presigned URL** (fallback): free 10 GB storage, free egress.
     https://developers.cloudflare.com/r2/pricing/ Needs a Cloudflare account. Reliability of signed URLs with
     Instagram's fetcher is only community-reported and mixed (error 2207052 is "could not fetch", 2207076 seen with R2).
     https://www.postpeer.dev/errors/instagram, https://community.make.com/t/media-upload-has-failed-with-error-code-2207076/108216
  - Before creating the container, `curl -I` the URL from outside: it must return 200 with `video/mp4` and a non-zero
    length (same sources).
  - Do not use public file hosts (catbox, tmpfiles, GitHub releases): the file stays public and indexed.

### 5.3 Token storage on the Mac

- **Keychain (chosen)** via Python `keyring` 25.7.0 (macOS Keychain backend, needs macOS 11+).
  https://pypi.org/project/keyring/ Or the built-in tool: `security add-generic-password -a sourabh.anime -s
  ig-graph-token -U -w` with `-w` as the last argument and no value, so it prompts and the token never lands in shell
  history; read it with `security find-generic-password -s ig-graph-token -w` (flags from `security ... -h` on this
  Mac, 2026-10-08).
- `.env` file: works, but it is a plain-text file in the repo folder that one wrong `git add` or one agent `cat` can
  leak. If used, git-ignore it before it exists, `chmod 600`, and never print it.
- Never pass the token on a command line or into Claude's chat; the script reads it itself.

## 6. What the `insta-upload` skill should contain

Commands (one script, `scripts/ig.py`, Python + `requests` + `keyring`):
- `ig.py whoami`: read-only token check; prints username, account type, token age and expiry. Refreshes the token if
  older than 30 days (Instagram Login) or confirms the Page token (Facebook Login).
- `ig.py check <reel.mp4> [--cover cover.jpg]`: local preflight with ffprobe against Meta's spec (MP4, moov at front
  via `-movflags +faststart`, H.264, AAC 48 kHz, 23 to 60 fps, 1080x1920, under 300 MB, 3 s to 15 min; cover JPEG
  under 8 MB). Also scans the caption for em dashes and checks the music credit is the last line.
- `ig.py post <reel_dir> [--trial manual|auto] [--share-to-feed] --dry-run` (default): prints exactly what would be
  sent (caption, cover, trial setting, AI disclosure flag) and the publishing quota from `content_publishing_limit`.
- `ig.py post <reel_dir> ... --post`: the only path that publishes. Creates the container, uploads (resumable bytes on
  option A, temporary tunnel URL on option B), polls `status_code` once a minute up to the limit, publishes, stops the
  tunnel, and writes `media_id`, permalink and time to the reel's folder.
- `ig.py insights <media_id|reel_dir>`: reel metrics from section 1.1; writes a dated reading for `docs/analytics.md`.
  Empty results are reported as "not available yet" (48 h lag), never as 0.
- `ig.py status <container_id>`: for retries; never reuse a failed container, make a new one.

Gates (in the skill text and enforced in code):
1. Only after Sourabh approved the finished MP4 (existing rule). The skill shows him the dry-run output and he says
   "post" in his own message; an agent message never counts.
2. `--post` is refused unless the file hash matches the approved MP4 recorded in the reel folder.
3. Trial or normal, graduation strategy, share-to-feed and cover are stated in the dry run and confirmed.
4. Caption rules: no em dashes, music credit last line, no private data; `is_ai_generated` set per the brand's
   disclosure decision (open question for Sourabh).
5. Token never printed, logged or put in git; keychain only.
6. One publish per command; no loops, no scheduling inside the script (posting stays Sourabh's call).
7. After publishing: graduation of a MANUAL trial is done by Sourabh in the Instagram app (not in the API); the skill
   reminds him with the date.

Optional helpers: the Meta Social Technologies MCP (Read scope) for doc search and error lookup while building; re-check
the Instagram Business MCP doc page before the next skill revision.
