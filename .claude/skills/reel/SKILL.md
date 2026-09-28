---
name: reel
description: Use when making an Instagram reel end to end, or changing, re-voicing or re-rendering one. Covers the idea and hook, real AI runs for anything shown on screen, the script, the cloned voice with word timings, parallel motion-graphic scene agents, burned-in captions, the sound mix, fresh-eyes review and the 9:16 HyperFrames render.
---

# Reel, version zero

Adapted from the Scrapemill `tutorial-video` skill (three YouTube videos shipped with it). The
voice, mix, caption, scene-agent and review steps are proven there; the 9:16 layout, the chat
engine and everything Instagram-specific are **new and unproven**. Improve this file after every
reel; cut what a better approach replaces.

## Non-negotiables

- **Everything shown is real.** A prompt on screen was typed into a real AI tool, and the answer
  shown is what it returned (shortened is fine, invented is not). Save each run in
  `media/runs/`, list it in `facts.md`.
- **Nothing private on screen:** no real names, phone numbers, addresses, account details,
  medical or money data of a real person. Use made-up but realistic examples.
- **No third-party websites or apps filmed** without consent. Rebuild the chat as our own
  animation (chat engine, below) rather than screen-recording a product. Naming a tool
  ("ChatGPT", "Gemini") in the voice is fine.
- No em-dashes. Plain English a non-technical viewer follows.
- **Sourabh judges the finished reel, not pieces.** Script approved, then straight through to a
  rendered, reviewed MP4.
- Free and open-source tools only. One batched commit per session.

## The phases, each with its gate

```
0 scaffold   .claude/skills/reel/scripts/new_reel.sh <campaign>-<slug>
1 idea       one everyday problem, one result; hook line          gate: advisor agrees it stops a scroll
2 real runs  do the task in a real AI tool, save prompt + answer  gate: every on-screen line has a run
3 script     narration.json, 20 to 45 s, one phrase per segment   gate: Sourabh reads it
4 voice      build_voice.py -> wavs + timing.json                 gate: flagged lines checked
5 scenes     specs from timing, one agent per scene               gate: each scene snapshotted
6 sound      collect_sfx, build_mix, build_video (host)           gate: lint 0 errors
7 render     draft -> fresh-eyes review -> fixes -> final         gate: pre-publish "postable"
```
Then the cover frame and the caption text (`publish.md` in the project). Posting is always
Sourabh's action.

### 1. Idea and hook
- One reel, one use. The viewer should be able to copy it today.
- The hook is the result or the pain in the first 1 to 2 seconds, on screen and in the voice,
  not an intro. Look at what similar creators' strongest reels open with before writing it.
- End with a one-line payoff and a reason to follow (the next use in the series).

### 3. Script
- `narration.json`: `"size": [1080, 1920]`, `"burnCaptions": true`, beats of one idea each.
- Pace is faster than the YouTube videos (those used `"tempo": 0.93`); try 1.0 to 1.05 and let
  the review judge it. One phrase per segment, each with a `"tone"` and a short `"pause"`.

### 4. Voice
```bash
.venv-voice/bin/python scripts/build_voice.py projects/<reel>
```
Check every flagged line with `whisper-large-v3-turbo` before acting; most flags are spelling.
**Hindi reels use Chinku (ElevenLabs v3)**: one request for the whole script
(`projects/everyday-ai-fridge-dinner/hindi-audio-test/eleven_hi.py <script.txt>`, needs the key in
`.env`), then `.venv-voice/bin/python scripts/split_take.py projects/<reel> <take.mp3> <script.txt>
<beat-id>...` for per-beat wavs, `timing.json` and the per-line Hindi gate.

### 5. Scenes
- **Chat engine: not built yet.** The core visual for AI-use reels is a chat that looks real:
  the prompt types in, the answer streams out, the camera pushes in on the useful line. Build it
  once as a reusable sub-composition in `templates/video/lib/` (the Scrapemill Console engine
  in `scrapeforge-videos/.claude/skills/tutorial-video/templates/video/lib/console-engine.js`
  shows the camera, cursor and typing ideas), then every reel feeds it a run from `media/runs/`.
- Other scenes go to parallel agents (`references/scene-agent-brief.md`). Write each
  `video/specs/<id>.json` from `timing.json` first (`python3 scripts/make_specs.py projects/<reel>`) (duration, words with times relative to the
  scene start). Split a beat into two scenes with `video/specs/_splits.json`, the second named
  `NNb-`.
- After a re-voice, retime instead of rebuilding: keep originals in `video/originals/`, then
  `python3 scripts/retime_scene.py projects/<reel>/video <ids>`.

### 6. Sound and assembly
```bash
node scripts/collect_sfx.mjs projects/<reel>/video > projects/<reel>/video/assets/sfx-cues.json
python3 scripts/build_mix.py projects/<reel>
python3 scripts/build_video.py projects/<reel>
cd projects/<reel>/video && npx hyperframes lint && npx hyperframes snapshot --at <times>
```

### 7. Render and review
```bash
npx hyperframes render --quality standard --output ../out/draft-1.mp4
npx hyperframes render --quality high --output ../out/final.mp4
```
Fresh-eyes reviewer with no context (`references/review-prompts.md`) on the draft, fix, then the
pre-publish prompt on the final.

## Learned on reel one (fridge to dinner, 2026-09-28)

- **Chat engine, first version:** `projects/everyday-ai-fridge-dinner/video/lib/chat-engine.js`
  and `.css` (our own generic chat, "ChatGPT" as plain text title, no logo). HyperFrames
  sub-compositions cannot load a local script, so it is pasted between `chat-engine BEGIN/END`
  markers in each chat scene. Promote to `templates/video/lib/` once reel two reuses it.
- **Give one agent the whole chat sequence**, one the photo scene, one the hook and CTA (so it
  can pixel-match the loop). Three agents, about 12 to 20 minutes each.
- **Images:** ChatGPT image generation in Chrome works for stand-in photos. Save with a page
  `fetch` of the `<img>` src plus an `<a download>` (the page's CSP blocks localhost). Images
  below the fold stay 0x0 until scrolled into view; fetch the src anyway.
- **Hindi words in the voice:** a two-word segment like "Paneer bhurji." babbles. Put dish names
  in one longer line ("Egg fried rice, paneer bhurji, and palak paneer.").
- **The voice must read the prompt shown**, or a viewer copying from the screen gets a
  different result from what they heard.
- **Layout:** captions at y 1300 (band 1290 to 1480), content fills y 230 to 1280. The first
  draft left the bottom third empty; the review caught it.
- **Hook:** full-bleed before and after beats a small card. Reviewer: "would not stop" on the
  card version.
- Draft render at standard quality: about 1 minute for 35 s.

- **Hindi script craft:** `docs/research/hindi-reel-scripts.md` has the checklist. A translated
  English script sounds robotic in any voice; write in Hindi from a family moment, friendly and
  funny, with an emotion tag on every line so the voice is not one flat tone.
- **Never print Devanagari in the terminal** (replies, diffs): it garbles Sourabh's screen and
  looks like a hang. Write Hindi to files and show it on a browser page (Artifact), with audio.
- **Hugging Face downloads:** gated models 403 until he clicks "Agree" on the model page (open it
  for him with `open <url>`). A Xet download stalled at 270 MB; `HF_HUB_DISABLE_XET=1` fixed it.
  Delete models with `huggingface_hub.scan_cache_dir().delete_revisions`, since blobs live in a
  shared store outside the model folder.

## Learned on the Hindi fridge reel (session four)

- **Art:** ChatGPT image in Sourabh's Chrome, one character sheet (`brand/characters/`), then 2x2
  grids in the same chat; `scripts/crop_grid.py` cuts panels. About two images per voice line.
- **No subtitles** for Hindi reels (`"burnCaptions": false`); Hinglish stickers carry muted viewers.
- Ship fonts (`"fonts"` in narration.json and `@font-face` in scenes): the render has none.
- Review order of costs: slow setup, fast how-to step, flat chat block, unreal chat UI. See STATE.

## Traps carried over

- HyperFrames scopes each `<script>` separately; ids start with a digit, so select with
  `[id="05-x-root"]`; fonts must be set on wrappers, the root rule is ignored.
- Zero-time `tl.set` is reverted when seeking back to 0: apply initial state with `gsap.set` too.
- Same-time timeline children render in insertion order.
- `build_mix.py` imports `load` and `scene_list` from `build_video.py`: they travel together.
- No OS screen recorder (no macOS permission): build visuals, don't record them.
