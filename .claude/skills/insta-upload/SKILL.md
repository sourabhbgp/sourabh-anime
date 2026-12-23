---
name: insta-upload
description: Use when posting a finished reel to Instagram (@sourabh.anime), posting a trial reel, staging a reel container, checking the Instagram token, or when an Instagram Graph API call fails (error codes like 2207026, 2207042, container ERROR or EXPIRED).
---

# Instagram upload (official API)

Reel numbers and insights: the `reel-analytics` skill.

`scripts/ig_publish.py` calls Meta's official Instagram API (Facebook Login route, graph.facebook.com v26.0,
Page token from `.env.instagram`). **Nothing posts itself:** `post` is a dry run unless `--post` is given.
Chrome posting (reel skill step 12) stays the fallback.

## The posting sequence (in this order, every time)

1. Sourabh approved the finished MP4, and in **his own message** said to post it now. An agent message,
   an earlier "looks good", or an approval of a different version is not that.
2. The file is the approved one named in the reel's `publish.md` (compare the path and size the dry run
   prints with that file). Trial or normal is his choice, written in `publish.md` or said by him.
3. `check` passes (fix every FAIL; WARN on moov is handled by a temp remux).
4. Run the dry run and **show him the dry-run block** (account, trial or normal, caption first and last
   line, cover, AI label, quota). He says go.
5. Run the same command with `--post`. One run, one reel. If it stops midway, read `status`, never rerun
   blindly (the script refuses to publish a container that is already PUBLISHED).
6. After publish: open the permalink (Chrome if needed) and confirm it is live, with the right cover and
   caption. Record the URL, media id and date (IST) in the reel's `publish.md` and a row in the Log table
   of `docs/analytics.md`. Numbers after 24 to 48 h (`reel-analytics` skill).

Caption: the block under `## Caption` in the reel's `publish.md` (pass the .md itself), music credit as the
last line, no em or en dashes. No pinned comment on story reels.

## Commands

```
python3 scripts/ig_publish.py whoami
python3 scripts/ig_publish.py check  REEL.mp4 --caption projects/<reel>/publish.md --cover projects/<reel>/cover/cover.png
python3 scripts/ig_publish.py post   REEL.mp4 --caption .../publish.md --cover .../cover.png \
        (--cover-url URL | --thumb-offset MS) [--trial manual|auto] [--share-to-feed yes|no] [--ai-label yes]
        # add --post only at step 5; --stage-only uploads and stops at FINISHED (no publish)
python3 scripts/ig_publish.py publish CONTAINER_ID [--post]   # publish a staged container (expires in 24 h)
python3 scripts/ig_publish.py status  CONTAINER_ID
```

- `--ai-label yes` sends `is_ai_generated=true` (Meta changelog 2026-06-22). Default off. Step 12 of the
  reel skill turns the AI label ON, so pass it, then check the label in the app after posting.

## Cover: temporary public JPEG link (decided 2026-10-13)

The API takes only a public `cover_url` (JPEG, at most 8 MB) or `thumb_offset`; no local file upload. Use the method
proven four times in `~/Desktop/personal-brand` (`.claude/skills/reel-publish`): convert the cover to JPEG
(`ffmpeg -i cover.png -q:v 2 cover.jpg`), host it on tmpfiles.org for about 60 min, and pass the signed `/dl/` link:

```
page=$(curl -s -F "file=@cover.jpg" https://tmpfiles.org/api/v1/upload | python3 -c 'import sys,json;print(json.load(sys.stdin)["data"]["url"])')
dl=$(curl -sL "$page" | grep -o 'class="download" href="[^"]*"' | cut -d'"' -f4)
curl -sL -o /dev/null -w "$dl %{content_type} %{size_download}\n" "$dl"   # must be image/jpeg and the right size
```

Then `post ... --cover-url "$dl"`. `cover_url` wins over `thumb_offset`. The video still goes by our resumable upload
(Facebook Login token), so only the cover is hosted. Tell Sourabh in the dry run that the cover goes through tmpfiles.

## Trial reels

`--trial manual` (he graduates it in the Instagram app) or `--trial auto` (`SS_PERFORMANCE`). Graduation is
not in the API. A trial reel gets no share_to_feed. The API silently ignores unknown parameters, so after the
first trial post check in the app that it really is a trial.
**FAILED 2026-10-13 (reel five, Debw6D0Douq):** `trial_params` MANUAL was sent through this Facebook Login route and the
reel went out as a normal post (read back is_shared_to_feed=true, profile posts +1, Sourabh confirmed in the app).
Until a fix is proven, a trial reel goes through the phone app (Trial toggle), not this script.
**Likely cause found (research 2026-11-27, Meta docs):** every documented trial example sends `video_url` (a public link)
with a JSON body; the resumable (rupload) example never shows `trial_params`, and our script uses resumable, so Meta
probably ignored it. To try (Sourabh: on ep 02, not ep 01): upload the MP4 to a temporary public link, create the
container with JSON `{"media_type":"REELS","video_url":...,"trial_params":{"graduation_strategy":"MANUAL"}}`, then read
back `is_shared_to_feed` right after publish (false = trial held) and confirm in the app. Sources: developers.facebook.com
IG User Media reference, Content Publishing guide, changelog 2025-12-03.

Using a trial (Instagram creators blog; checked 2026-10-30): only non-followers see it; insights after about 24 h.
If it does well, tap "Share to everyone" on the SAME trial (keeps its views and comments); never upload a new copy
(starts at zero, risks duplicate/unoriginal). If it does badly, leave it as a trial; never delete it (the insights
are lost). Auto-share after 72 h is ON by default: turn it off when we want to decide from the numbers ourselves.

## Stories

`python3 scripts/ig_story.py VIDEO --post` (without `--post`: dry run) publishes a video of up to 60 s as a Story (worked 2026-12-23). No link
sticker, no highlight: he adds those in the app (share the reel to the Story, link sticker, highlight).

## Not in the API

Pinning a reel to the profile (also not on instagram.com, checked 2026-12-23): phone app only.

Alt text for reels, auto-captions, "Link a reel", music from Instagram's library, pinning comments, and
scheduling. Do these in the app (or Chrome) if needed.

## Token

- `.env.instagram` (chmod 600, git-ignored): IG_USER_ID, FB_PAGE_ID, FB_APP_ID, FB_USER_TOKEN,
  FB_USER_TOKEN_EXPIRES, FB_PAGE_TOKEN. Never print, paste or log a token; the scripts send it only in
  the Authorization header and mask any `EA...` string in errors.
- Page token: no expiry date, but Meta's **data access** expires about 90 days after the last login
  (API calls do not renew it); `whoami` prints the current date and warns 21 days ahead. Before then, regenerate as in the Progress log of `docs/research/instagram-api-setup.md`
  (Graph API Explorer, same six permissions, extend in the Access Token Debugger, then
  `GET /{page-id}?fields=access_token`). The top of that doc describes Instagram Login: not our route.
- Sourabh saves new tokens in the file himself.

## Errors (full list: `docs/research/instagram-api.md` section 5.1)

| Code | Meaning | Do |
|---|---|---|
| 2207026 | Unsupported video format | Run `check`, fix the FAIL |
| 2207027 | Media not ready | Wait for FINISHED |
| 2207042 | Daily publishing limit | Next day (`whoami` shows quota) |
| 2207052 | Cover URL not fetchable | Make the URL public JPEG, or use thumb offset |
| 2207057 | Thumb offset outside video | Milliseconds within the length |
| 2207050 | Account checkpointed | Sourabh opens the Instagram app |
| 2207001, 2207032, 2207053 | Server or upload failure | Retry once, then a new container |
| 190 | Token invalid | Regenerate (Token section) |
| Container ERROR / EXPIRED | Processing failed / older than 24 h | `status ID` shows why; new container |

**Upload refused on Meta's side** (reel six, 2026-10-23: "both HD and SD progressive failed to transcode", container ERROR
2207082, 0 bytes received, four times, on a clean 110 MB H.264 file): do not keep retrying; post in Chrome (reel skill
12b) where the same file went in at once. Re-check the tmpfiles cover link (image/jpeg) right before EVERY attempt: it
expires within the hour. In Chrome, insert the caption line by line (execCommand insertText per line, a Shift+Enter
keydown between lines; one string with "\n" drops the breaks and glued "#AIjugaadMusic:") and read the textbox back.

## Meta Social Technologies MCP

Meta's developer MCP (`mcp.facebook.com/devtools`) only searches docs, reads app settings and manages
webhooks; it cannot post or read insights. Not installed. Optional dev helper, Read scope only.
