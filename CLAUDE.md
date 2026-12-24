# sourabh-anime

Sourabh's personal brand on Instagram: short vertical videos (reels, maybe carousels later) that
grow an audience and influence around him. Content is run as **campaigns**: a campaign is one
content idea tested as a series. If one does not work, the next one is tried. The first is
`campaigns/everyday-ai/`: how ordinary, non-technical people use AI in daily life.

**Start every session by reading `docs/STATE.md`.** To make a reel, use the **`reel` skill**
(`.claude/skills/reel/`). The idea and goals are in `docs/BRIEF.md`.

The video pipeline (voice, captions, sound mix, motion-graphic scenes, HyperFrames render) was
copied from `/Users/sourabh/Desktop/scrapeforge-videos`, where it made three YouTube tutorials.
This is a separate project: nothing here is written back there, and Scrapemill (that channel's
brand) is not this brand.

## How Sourabh works (carried over)

- **Decide it yourself.** Make routine calls, state the assumption, and use the advisor (orchestrator
  session only; worker agents never call it and are started without it) or an independent critic agent (given this repo's rules as the rubric) instead of asking him. Ask
  only for side effects: spending money, downloading big things, posting, logging in.
- **Push back, never just agree.** His ideas and calls get the same honest critique as ours: say
  what is weak, what is risky and what you would do instead, even when he sounds sure. Agreeing
  by default is the failure he named (2026-10-12).
- **Brief answers.** Answer what was asked, lead with it, no recap of the project.
- **He approves three things:** the script (text), the complete audio, then the finished MP4.
  Never partial samples. The audio is final before any video work starts.
- **Everything moves.** A still frame under narration is the failure he named on video one.
- **Lean default context.** This file and `STATE.md` say only what is used now. Research goes in
  `docs/research/` and is read on demand.

## Hard rules

- **Nothing posts itself.** The pipeline produces the MP4, cover and caption text. Posting is
  Sourabh's action.
- **Every AI feature shown is real:** it exists and works the way the reel shows it. The AI's lines
  may be written for the story (Sourabh, 2026-10-06); a real run in `media/runs/` is the sanity check.
- **Nothing private on screen:** no real person's name, number, address, money or health data.
- **No third-party websites or apps filmed** without consent. Rebuild UI as our own animation.
- **Characters and places approved first (mandatory, Sourabh 2026-11-16).** No keyframe or scene frame is generated
  until every character and environment that scene uses is approved by him in Studio's "Characters and places".
- **No em-dashes** anywhere: script, caption, on-screen text.
- **Plain spoken Hindi** (and Hinglish stickers) a non-technical viewer follows.
- Free and open-source tools only. Exceptions (Sourabh's call): the voices are ElevenLabs (Starter
  plan, voices ONLY, never sound effects or music), and the art and AI runs use ChatGPT in his
  Chrome (his account). Music may also be generated with Google Gemini (Lyria) in his Chrome (approved
  2026-10-02, instrumental only; free CC BY tracks stay the default).

## Git: one branch per reel

- Every new reel starts on its own branch from `main`: `git switch -c reel/NN-slug` (reel two was
  `reel/02-ac-16`). All work for that reel (script, voice, art, scenes, skill and doc
  improvements) is committed there.
- One batched commit at the end of each session, on the reel's branch, pushed to `origin`
  (private repo github.com/sourabhbgp/sourabh-anime).
- When the reel is posted and the session's learnings are written into the skill and docs, merge
  the branch into `main` (fast-forward) and keep the branch name as the record of that reel.
- Git is the archive: delete superseded files (old takes, drafts, rejected art) instead of
  keeping copies around. Git keeps code and text only (script, run notes, scenes, docs); heavy media (art, mouths, voice takes,
  sounds, music, renders) goes to the private HF dataset `sourabhbgp1994/sourabh-anime-media` (Sourabh, 2026-10-27).
- Once a reel is live, first delete its drafts (old versions, rejected art, edit attempts, extra takes, frame dumps): trace
  what the final used (join script, compositions, mix scripts) and show Sourabh the delete list. Then `git add` the reel's
  text and code (briefs, plans, build scripts) BEFORE pushing: push and free treat every untracked file as media. Then take the keep set
  off the Mac: `.venv-voice/bin/python scripts/media.py push projects/<reel>`
  (uploads every untracked file, hash-checks it on HF, writes `MEDIA.json`: commit it), then `media.py free projects/<reel>`.
  `media.py pull projects/<reel>` brings it back. Only the active reel's media stays local.

## Where to look

| File | Read it when |
|---|---|
| `docs/STATE.md` | **Always, first.** What exists, open questions, what is next |
| `docs/BRIEF.md` | The goal, the audience, how campaigns work |
| `.claude/skills/reel/SKILL.md` | Making any reel: phases, gates, commands |
| `.claude/skills/reel-idea/SKILL.md` | Picking or judging the next reel idea |
| `.claude/skills/reel-script/SKILL.md` | Writing or critiquing any script (load it first) |
| `.claude/skills/reel-direction/SKILL.md` | Planning shots, camera angles, moves and staging (the storyboard) |
| `.claude/skills/cinematic/SKILL.md` | Making a scene cinematic: angles and heights, body language over faces, slow emotional beats (ma, pillow shots), light and weather, the per-shot critic checklist |
| `.claude/skills/studio/SKILL.md` | Storyboard frames on the live Studio page (localhost:4747): set up, art briefs, his approve/reject rounds |
| `.claude/skills/rough-board/SKILL.md` | Seeing a story before it is built: the storyboard (ChatGPT cut sheet on an HTML page) |
| `.claude/skills/reel-art/SKILL.md` | Any ChatGPT image or art-agent brief (load it first) |
| `.claude/skills/reel-expression/SKILL.md` | Any face or emotional pose: face recipes and wording before drawing, the expression review of every batch |
| `.claude/skills/reel-qa/SKILL.md` | Any render (one scene or the whole reel) before Sourabh sees it: independent QA |
| `.claude/skills/hand-action/SKILL.md` | Any hand/arm action with contact (reach, tap, eat, hand over): the approved kitchen method |
| `.claude/skills/hair-wind/SKILL.md` | Hair moving in wind or a breeze from a still (method, wind table, checks) |
| `.claude/skills/insta-upload/SKILL.md` | Posting a reel or trial reel by API, token, API errors |
| `.claude/skills/reel-analytics/SKILL.md` | Any reel numbers: how a reel did, drop-off, best reel, audience (live API) |
| `docs/PIPELINE.md` | Changing the build scripts |
| `campaigns/<name>/README.md` | Working on that campaign |
| `brand/voice/README.md` | The cast: each character's fixed voice (ElevenLabs), `cast.json` |
| `brand/characters/README.md` | Papa, Mummy, Beta and the home: sheets and the art chat |
| `docs/ideas.md` | Picking the next reel or campaign |
| `docs/analytics.md` | Reel numbers and what they teach; read when picking or writing a reel, add a reading after each check |
| `~/Desktop/sourabh-community/` | Audience work (comment/DM replies, fans, analytics dashboard): a separate project, work there |
| `~/Desktop/sourabh-explains/` | The teaching YouTube channel (his face and voice, AI in Hindi): a separate project, plan and work there |
| `~/Desktop/sourabh-website/` | The Sourabh Anime website (sourabhanime.com): a separate project, work there |
| `~/Desktop/ai-filmmaker/` | Sourabh's filmmaking learning (separate project): course, his notes, references. Check it when a reel needs a craft idea (cuts, shots, holds) |
