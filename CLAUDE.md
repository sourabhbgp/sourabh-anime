# instagram-brand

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

- **Decide it yourself.** Make routine calls, state the assumption, and use the advisor or an
  independent critic agent (given this repo's rules as the rubric) instead of asking him. Ask
  only for side effects: spending money, downloading big things, posting, logging in.
- **Brief answers.** Answer what was asked, lead with it, no recap of the project.
- **He reviews the finished video only**, not partial samples. Script approved, then straight to
  a rendered, reviewed MP4.
- **Everything moves.** A still frame under narration is the failure he named on video one.
- **Lean default context.** This file and `STATE.md` say only what is used now. Research goes in
  `docs/research/` and is read on demand.

## Hard rules

- **Nothing posts itself.** The pipeline produces the MP4, cover and caption text. Posting is
  Sourabh's action.
- **Everything shown is real:** every prompt and AI answer on screen comes from a real run, saved
  in the reel's `media/runs/` and listed in its `facts.md`.
- **Nothing private on screen:** no real person's name, number, address, money or health data.
- **No third-party websites or apps filmed** without consent. Rebuild UI as our own animation.
- **No em-dashes** anywhere: script, caption, on-screen text.
- **Plain spoken Hindi** (and Hinglish stickers) a non-technical viewer follows.
- Free and open-source tools only. Exceptions (Sourabh's call): the voice is ElevenLabs (Starter
  plan), and the art and AI runs use ChatGPT in his Chrome (his account).
- One batched commit at the end of a session.

## Where to look

| File | Read it when |
|---|---|
| `docs/STATE.md` | **Always, first.** What exists, open questions, what is next |
| `docs/BRIEF.md` | The goal, the audience, how campaigns work |
| `.claude/skills/reel/SKILL.md` | Making any reel: phases, gates, commands |
| `docs/PIPELINE.md` | Changing the build scripts |
| `campaigns/<name>/README.md` | Working on that campaign |
| `brand/voice/README.md` | The narration voice (Chinku on ElevenLabs v3, Hindi) |
| `brand/characters/README.md` | The two cartoon characters and how to draw new scenes |
