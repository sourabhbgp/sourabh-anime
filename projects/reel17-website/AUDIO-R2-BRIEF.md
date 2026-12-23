# Brief: audio round 2 for reel 17

You are a worker agent. Work alone: start no other agents, never call an advisor; if stuck, report and stop.
Read `PLAN.md`, `AUDIO-BRIEF.md` (all its rules still hold), `audio/REPORT.md` and `audio/mix_r1.py`. Load `reel-sound`, `sound-mix`,
`sound-ambience`, `sound-sfx-comedy`. Sourabh's notes on r1: add a goodbye, proper pauses, proper background music, check with Earshot.

## Start now, before the director's plan is there (do these side by side)
- **Earshot** (github.com/Leonxlnx/earshot, MIT): `git show lab/earshot:lab/earshot/README.md` has the install, what it is good at and what to
  ignore. Reuse an existing install or model cache if there is one. If not, install in `lab/earshot/` in its own venv (keep it out of git);
  Sourabh asked for this tool, so its about 1.1 GB of models may be downloaded. Read what its install runs before running it.
- **Music:** find 5 or 6 new instrumental tracks, CC0, CC BY or public domain, never NC. Not "Simple Duet" and nothing used in an earlier reel
  (check each reel's CREDITS and captions). Check the licence on each track's own page. Rank them with Earshot against the director's description.

## When `DIRECTOR-R2.md` exists (wait for it with an until-loop)
- **Voice:** same BETA voice, one new full take with all five lines so the tone stays one piece; words of lines 1 to 4 unchanged, goodbye as the
  director wrote it. At most 3 takes and 600 credits. Same checks as r1. Take real pauses from the performance where you can.
- **Mix:** follow the director's pauses and music plan. The music should be felt as music in the gaps and sit under him while he talks, shaped to
  the beats, not one flat level. Keep what worked in r1: film to small speakers, key tap, chair, rain, the loop.
- **Check:** all r1 checks again, plus Earshot `timeline` and `sheet` on the finished mix: no dead stretch, nothing sudden, music present in the
  gaps. Trust its measurements and picture, not its tags. Compare against r1. Fix what you find before you report.

## Deliver in `audio/` (never overwrite r1)
`reel17-audio-r2.wav` and `.mp3`, `mix_r2.py`, `timing-r2.json`, updated scripts and `CREDITS.md`, `earshot-r2.png`, and `listen-r2.html`: one player,
the script beside it with times, no options. `REPORT-R2.md`, first 5 lines: verdict; length; take and credits; music (title, author, licence,
why it won); worst remaining weakness. Say plainly what no one has judged by ear. Open nothing on his screen, commit nothing. No em-dashes.
