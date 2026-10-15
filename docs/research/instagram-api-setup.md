# Instagram API: one-time setup (Sourabh's steps)

Goal: post a reel (video, cover, caption, trial or normal) and read its insights with one command, through Meta's
official Instagram API ("Instagram API with Instagram Login"). Free. No Facebook Page needed. Written 2026-10-08 from
Meta's docs; dashboard labels may differ slightly, follow the closest match.

Nothing posts itself: the script only posts when Sourabh says so (CLAUDE.md hard rule).

## What Sourabh does (needs his logins, about 15 minutes)

1. **Developer account.** Open https://developers.facebook.com, log in with your Facebook account, and finish
   "Register as a developer" if asked (it may ask to verify a phone number or email).
2. **Create the app.** My Apps > Create app.
   - Name: `sourabh-anime` (named after the account; one app for posting, insights and everything else).
   - Use case: the Instagram one ("Manage messaging and content on Instagram" or similar).
   - Business portfolio: skip / "I don't want to connect" if offered.
3. **Instagram setup.** In the app's dashboard: Instagram > **API setup with Instagram login**.
   - Section "Generate access tokens": **Add account**, log in as **@sourabh.anime** (not the personal account),
     and allow every permission it asks for. The ones we need: `instagram_business_basic`,
     `instagram_business_content_publish`, `instagram_business_manage_insights`
     (and `instagram_business_manage_comments` if offered, for later).
   - If it says the account must be a tester first: App roles > Roles > Instagram Testers > add `sourabh.anime`,
     then accept the invite in the Instagram app (Settings > Website permissions / Apps and websites > Tester invites),
     and try "Add account" again.
   - Click **Generate token** next to @sourabh.anime. Copy the token (a long string). Also note the
     **Instagram user ID** shown next to the account.
4. **Leave the app in Development mode.** No App Review is needed: an app used only by its own accounts runs on
   Standard Access.
5. **Save the token yourself, never in chat or git.** In the terminal:
   ```
   ! open -e /Users/sourabh/Desktop/instagram-brand/.env.instagram
   ```
   (create the file if it does not exist) and put in two lines:
   ```
   IG_USER_ID=<the Instagram user ID>
   IG_ACCESS_TOKEN=<the token>
   ```
   Save, then tell Claude "token saved". (The file name is git-ignored before any script reads it.)

## What Claude does after that

1. Add `.env.instagram` to `.gitignore` and check it is not tracked.
2. Test the token read-only: `GET graph.instagram.com/me?fields=user_id,username,account_type` must return
   sourabh.anime and a professional account type. Read insights of part 1 as a second test.
3. Build `scripts/ig_publish.py`:
   - creates the reel container (`media_type=REELS`, caption, cover, `trial_params` with
     `graduation_strategy` MANUAL or SS_PERFORMANCE for a trial), uploads the video, waits until processing is
     FINISHED, then publishes only after an explicit `--post` flag that Sourabh asks for;
   - `--dry-run` (the default) prints exactly what would be posted.
   - Video upload: try the API's direct (resumable) upload of the local file first; if this login type does not
     allow it, use a short-lived public link that is deleted right after Instagram fetches the file. The cover
     image needs a public URL in the same way (or a frame offset as a fallback).
4. `scripts/ig_insights.py`: views, reach, likes, shares, saves, comments, follows, average watch time per reel, for
   `docs/analytics.md`.
5. Token refresh: long-lived tokens last about 60 days; the script refreshes it (`refresh_access_token`) when it is
   older than 30 days.

## Limits to know

- Graduating a trial reel to followers is done in the Instagram app (not exposed by the API, per integrators;
  re-check Meta's docs when building).
- Not every professional account has trial reels; the API call tells us if ours does not.
- Instagram caps API posts per day (generous for us). Music credit, AI disclosure line and hashtags stay in the
  caption text as today; the "Add AI label" toggle may not exist in the API: check when building.

## Sources

- https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login
- https://developers.facebook.com/docs/instagram-platform/create-an-instagram-app
- https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/business-login
- https://developers.facebook.com/docs/instagram-platform/changelog (trial reels in the Content Publishing API)

## Progress log

- 2026-10-08: app **sourabh-anime-publisher** created (renamed **sourabh-anime** on 2026-10-15, same App ID and tokens; App ID 1758683445915280, Development mode, no business
  portfolio, contact sourabhkhg@gmail.com). Its dashboard offers only "API setup with Facebook login" (no Instagram
  Login setup in this new app flow). Permissions added (Ready for testing): instagram_basic, instagram_content_publish,
  instagram_manage_insights, instagram_manage_comments, pages_show_list, pages_read_engagement (business_management
  also added by the use case; NOT requested in the token, so the app never gets the "Sourabh Saxena" / "Tweksen"
  business portfolios).
- Graph API Explorer token flow: Page "Sourabh Anime" (1308642492340554) selected; the Instagram step said
  "You don't have any Instagram accounts": @sourabh.anime is NOT linked to the Facebook Page yet. Next: Sourabh links
  it (Page settings > Linked accounts > Instagram > Connect, log in as sourabh.anime), then regenerate the token.
- 2026-10-08 (later, done by Claude in his Chrome; his Facebook password and Instagram login were entered by him):
  @sourabh.anime linked to the Page "Sourabh Anime" (Page settings > Linked accounts; this put both into a new
  business portfolio "Sourabh Kumar", only he has access). Token generated in Graph API Explorer with exactly:
  instagram_basic, instagram_content_publish, instagram_manage_insights, instagram_manage_comments, pages_show_list,
  pages_read_engagement; granted for 1 Page (1308642492340554) and 1 IG account (17841417232067873) only.
  Extended in the Access Token Debugger (user token valid to 2026-12-07), then the Page token (expires_at 0 = never)
  fetched with GET /{page-id}?fields=access_token (me/accounts returns empty because the Page now sits in a business
  portfolio). Saved in `.env.instagram` (chmod 600, git-ignored by `.env.*`): IG_USER_ID, FB_PAGE_ID, FB_APP_ID,
  FB_USER_TOKEN, FB_USER_TOKEN_EXPIRES, FB_PAGE_TOKEN. Calls go to graph.facebook.com/v26.0 with the Page token.
- Verified read-only: profile (5,825 followers, 4 posts), content_publishing_limit (quota 100 per 24 h, used 0),
  part 1 insights (views 2,515,551; reach 2,002,366; likes 199,430; comments 2,472; shares 34,538; saved 12,636;
  avg watch 56.2 s).
