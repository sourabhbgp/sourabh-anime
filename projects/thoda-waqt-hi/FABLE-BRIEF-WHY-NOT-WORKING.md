# Brief: independent diagnosis, why "Time Heals" (reel 10) is not working (Fable). Never call the advisor.

You are an independent analyst. Nobody's earlier diagnosis is assumed true, including ours. Read-only: do NOT post,
share, delete, edit Edits projects, or commit. No em-dashes in anything you write. Never print Devanagari in the
terminal (romanize Hindi). Never put Sourabh's name or account details into web searches.

## The question (Sourabh, 2026-11-18 ~9 PM)
"Analyze the analytics and check why it is not working." Our channel @sourabh.anime (Hindi cartoon family stories,
audience mostly women 18-34, India) has had reels at 3.5M, 6M and 28M views. This one, a sad 2:19.9 story about a
young man left at a gate in the rain who slowly heals over time with family and friends, is far below them.

## What exists
- Live numbers (Meta API, read-only): `python3 scripts/ig_insights.py reels` (all reels side by side),
  `account --days 7`, `audience`, `comments Df4VH8itQuh` (JSON; do not paste Hindi to the terminal). How to read them:
  `.claude/skills/reel-analytics/SKILL.md` (note its rule: while views/reach > ~1.5 reach is lagging, do not trust skip).
- The live reel: shortcode Df4VH8itQuh, posted as a TRIAL 2026-11-18 4:21 PM IST, shared to followers and Facebook
  ~7-8 PM. An earlier upload of the same film with a slower opening (Df4BYGnpcQO, posted 1:30 PM) was deleted after
  ~2 h with skip 43-47 %, avg watch 15-19 s: numbers in `docs/analytics.md`.
- Retention curve from his phone at 8:57 PM (app only, not in the API), read off his screenshot: 100 % at 0:00,
  about 40 % by ~0:04, about 22 % by ~0:10, about 15 % by ~0:20, then a slow slide to about 8-9 % at 2:19.
  Who viewed: followers 38.1 %, non-followers 61.9 %. Comment rate 0.0 % ("Lower").
- The posted video (with its Edits music): `projects/thoda-waqt-hi/audio/edits-trial/TIME-HEALS-TRIAL-export.mp4`.
  Its script and scene plan: look in `projects/thoda-waqt-hi/` (script files, SCENES/STORYBOARD notes,
  `audio/edits-trial/NOTES.md` for music times). Caption and cover: `projects/thoda-waqt-hi/publish.md`, `cover/cover.png`.
- Our hits, to compare: R4 birthday p1 (DeCEQO_u4qh), R6 agli diwali (De1Ztc8NJf2), R8 totli zabaan (DfhYOhANsIk),
  R3 fridge remake. Their local MP4s are mostly gone; get each video through the API: find the media id in
  `scripts/ig_insights.py raw '{ig}/media' fields=id,shortcode limit=20`, then `raw '<id>' fields=media_url` and download
  that URL with curl into the scratchpad. Their scripts are in `projects/<reel>/`.
- Our own past learnings (read AFTER you have formed your own view, then say where you agree or not):
  `docs/analytics.md`, `projects/thoda-waqt-hi/LEARNINGS.md`, `projects/thoda-waqt-hi/DIRECTOR-HOOK-OPTIONS.md`.

## Do
1. Watch the posted reel as a viewer would: contact sheets of 0-30 s at 4 fps and the rest at 1 fps, plus what is heard
   (voice lines, music, silence) second by second for the first 30 s. Do the same for the first 15 s of R4 p1, R6, R8.
2. Read the curve: what plays at 0-1 s, 1-4 s (the 60 % cliff), 4-10 s, 10-20 s. Name what a thumb-scrolling viewer sees
   and hears at each drop and why they would leave.
3. Compare the hits' openings (first frame, first sound, first line, when the conflict is clear, face size, text) with
   this one. Also the premise itself: is "breakup, then time heals" a story this audience wants, compared with what
   worked (mother, family, comedy-with-heart)? Cover, title, caption, posting time, trial-vs-normal as factors.
4. Web research (deep, cite sources): what makes sad or story reels in India hold in the first 3 s; breakup/heartbreak
   content performance; trial reel behaviour after sharing to followers; reels over 2 min.
5. Judge his idea for a second trial, honestly (agree or not, with reasons): a SHORT version = Scene 1, then straight
   to Mummy bringing food, Scenes 3-5, ending on the tea-stall laugh as the camera pulls out (Scene 2 and Scenes 6-7 cut).
6. Write `projects/thoda-waqt-hi/FABLE-WHY-NOT-WORKING.md`: the verdict in 3 lines first; then causes ranked by
   evidence (each with the number or frame that proves it, and how sure you are); what is NOT the cause; 3 to 5 concrete
   changes for a re-post of this film (exact seconds, which shots, which lines), and what to change for the next reel.
   Plain English, short sentences, no jargon.
Time box 60 min. Reply with only the path.
