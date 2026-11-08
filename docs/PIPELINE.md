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

## Hindi dialogue reels (from reel two)

- `scripts/eleven_dialogue.py <script.txt> <out.mp3>`: the whole scene to one ElevenLabs v3 Text to
  Dialogue take, each `[SPEAKER, mood, pace]` line in its cast voice (`brand/voice/cast.json`).
- `scripts/split_take.py <project> <take.mp3> <script.txt> <beat-id>...`: take to per-beat wavs and
  `timing.json`: chunked Whisper (Hindi), cuts at the middle of real pauses, edge fades,
  `# HOLD n` / `# LEAD n` silences, pace tempo (fast 1.0, normal 0.95, slow 0.92), 0.15 s lead-in.
- `scripts/codex_image.py --jobs <jobs.json>` (or `--prompt --ref --out`): generate images via Codex's built-in
  image_gen (ChatGPT plan, no browser), up to 6 in parallel, log in `codex-images.jsonl` next to the outputs.
- `scripts/crop_grid.py <grid.png> <out-dir> <names...>`: cut a ChatGPT 2x2 grid into panels.
- `scripts/upscale_art.sh <png>...`: Real-ESRGAN (cartoon model) 4x, down to 1440 wide (`*-hd.png`).
- `build_mix.py --music <file>`: music must be exactly the reel's length; SFX come from the reel's
  `media/sfx/` first, then the shared library.
- `build_video.py`: `"fonts"` / `"captionFont"` in narration.json ship woff2 fonts.
- `eleven_dialogue.py` also passes inline v3 tags in a line (`[sighs]`, `[gulps]`, `[laughs softly]`)
  and maps more moods (`TAG`); `split_take.py` strips inline `[tags]` before matching words.
- `build_mix.py`: a music file within 1 s of the reel's length plays as it is (no silence trim, no
  loop); longer or shorter files are still trimmed and looped.

## Lip flap (from reel three)

- `scripts/align_mouths.py crop <panel-hd.png> <x> <y> <size> <dir>`: cut a square face box, write
  `face.png`, `face-1024.png` (for the art chat) and `box.json`.
- `scripts/align_mouths.py cut <dir> <grid.png> <mx> <my>`: cut the ChatGPT 2x2 mouth grid, line each
  face up with `face.png` (scale and shift search on eyes and nose), match the skin tone, feather a
  mouth ellipse: `mouth0..3.png` plus `check.png`.
- `scripts/lipflap.py <beat.wav> [fps] [--cap START END MAX]`: mouth state 0..3 per frame from
  loudness (open on syllable peaks, half in dips, held on twos, closed in pauses, one frame early).
- Scenes place the four mouths inside the panel's camera wrapper and swap them with the `lipflap`
  snippet; positions and states per reel in `video/LIPFLAP.md`.
