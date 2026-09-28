# Pipeline

Copied 2026-09-28 from `scrapeforge-videos` (version two, which made three YouTube tutorials),
re-laid for 9:16. The phase-by-phase workflow is the `reel` skill; this file is the script
reference.

## The idea

A reel is a HyperFrames composition (HTML and GSAP rendered to MP4). Narration is a cloned TTS
voice with word timings; every scene, caption and sound cue is timed from those words. Scenes
are hand-built motion graphics, one per beat. Nothing is screen-recorded.

## Scripts, in run order

| Step | Command | Reads | Writes |
|---|---|---|---|
| voice | `.venv-voice/bin/python scripts/build_voice.py projects/<r>` | `narration.json` | `media/voice/<beat>.wav`, `timing.json` |
| specs | `python3 scripts/make_specs.py projects/<r>` | `timing.json`, `_splits.json` | `video/specs/<scene>.json` (duration, word times) |
| retime | `python3 scripts/retime_scene.py projects/<r>/video <ids>` after a re-voice | `video/originals/`, new specs | scenes and sfx remapped word by word |
| sfx | `node scripts/collect_sfx.mjs projects/<r>/video > projects/<r>/video/assets/sfx-cues.json` | `compositions/*.sfx.json` | cue map |
| mix | `python3 scripts/build_mix.py projects/<r>` | voice, cues, `brand/music/` | `video/assets/audio/mix.wav` (about -14 LUFS) |
| host | `python3 scripts/build_video.py projects/<r>` | timing, scenes, mix | `video/index.html` with burned-in captions |
| srt | `python3 scripts/build_srt.py projects/<r>` | timing | `captions-en.srt` (only if a platform takes one) |
| check | `node scripts/check_scene.mjs <compositions/x.html>`, `video/tools/scene_snap.sh <id> <times>` | | errors, frames |
| render | `cd projects/<r>/video && npx hyperframes render --quality high --output ../out/final.mp4` | | the MP4 |

`build_video.py` options in `narration.json`: `"size"` (default `[1080, 1920]`),
`"burnCaptions"` (default true), `"captionTop"` (default 1180), `"chapters"`, `"progressBar"`
(both default off).

## One-time setup on this Mac

```bash
cd scripts && npm install                     # puppeteer-core, for collect_sfx and check_scene
/opt/homebrew/bin/python3.12 -m venv .venv-voice
.venv-voice/bin/pip install mlx-audio==0.5.6 mlx-whisper==0.4.3 soundfile
```
Needs Google Chrome at `/Applications/Google Chrome.app`, ffmpeg, and the HyperFrames skills in
`~/.agents/skills/` (sfx library: `~/.agents/skills/media-use/audio/assets/sfx`).

## What was left behind, and where it is

The Apify Console capture (DOM snapshots, `render_snaps.mjs`) and the Console engine (camera,
cursor, live typing over real UI stills) stayed in `scrapeforge-videos`. The engine is the best
reference for building the chat engine here:
`scrapeforge-videos/.claude/skills/tutorial-video/templates/video/lib/console-engine.js` and its
API notes in `.../references/console-engine-api.md`. Its traps are in
`scrapeforge-videos/docs/PIPELINE.md`.

## Project layout

```
projects/<campaign>-<slug>/
  narration.json   the spoken text, segments, tones and pauses, canvas options
  facts.md         every on-screen prompt, answer and claim with its source
  publish.md       caption text, hashtags, cover choice, posting checklist
  media/runs/      the real AI runs shown on screen (prompt, answer, screenshots)
  media/voice/     wavs and timing.json
  video/           the HyperFrames project (DESIGN.md, compositions/, specs/, tools/, assets/)
  cover/           cover frame
  out/             rendered MP4s
```

## Added in session four (Hindi story reels)

- `scripts/eleven_take.py <script.txt> <out.mp3>`: whole script to one ElevenLabs v3 take (Chinku).
- `scripts/split_take.py <project> <take.mp3> <script.txt> <beat-id>...`: take to per-beat wavs and
  `timing.json` (same shape as `build_voice.py`), Whisper Hindi gate per line, pauses capped 0.6 s.
- `scripts/crop_grid.py <grid.png> <out-dir> <names...>`: cut a ChatGPT 2x2 grid into panels.
- `build_video.py`: `"fonts"` / `"captionFont"` in narration.json ship woff2 fonts.
