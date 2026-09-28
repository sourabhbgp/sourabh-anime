---
name: reel
description: Use when making an Instagram reel end to end, or changing, re-voicing or re-rendering one. The proven path is a Hindi cartoon story reel (Mummy and Beta) about an everyday AI use: a real AI run, ChatGPT-image art in 2x2 grids, the Chinku ElevenLabs voice split into beats, parallel HyperFrames scene agents, Hinglish stickers (no subtitles), the sound mix, fresh-eyes reviews, the 9:16 render with a safe-zone check, and staging the post on his phone.
---

# Reel, version one

Proven on reel one, `projects/everyday-ai-fridge-dinner-hi/` (2026-09-28, Sourabh satisfied,
final review 7/10, postable). Copy its structure. Improve this file after every reel.

## Non-negotiables

- **Everything shown is real.** A prompt on screen went into a real AI tool; the answer shown is
  what it returned (shortened fine, invented never). Save the run in `media/runs/`, list it in
  `facts.md`. If the reel says "bol ke poocha", ask by voice in the run, or say typed.
- **Nothing private on screen.** Characters are generic (no real likeness).
- **No third-party app filmed.** Rebuild the chat as our own light, plain chat UI, "ChatGPT" as
  plain text, no logo.
- No em-dashes anywhere (voice, stickers, chat text, caption). Plain Hindi a non-technical
  viewer follows.
- **Sourabh judges the finished reel only.** Decide routine things yourself; he asked Claude to
  make the art and do the AI run itself, in his Chrome.
- Free tools, except ElevenLabs (his paid Starter plan) and ChatGPT (his account). One batched
  commit per session. Posting is always Sourabh's action.

## The path

```
0 scaffold  .claude/skills/reel/scripts/new_reel.sh <campaign>-<slug>
1 idea      one everyday problem a Hindi family has, one AI result          gate: advisor agrees
2 real run  in ChatGPT (his Chrome), save prompt + answer + screenshot      gate: on-screen text has a run
3 script    Hindi, 85 to 95 words, 35 to 40 s, "[mood, pace] text" lines   gate: one critic round
4 voice     eleven_take.py -> split_take.py -> timing.json                   gate: per-line Hindi match
5 art       character sheet chat -> 2x2 grids -> crop_grid.py              gate: ~2 images per line
6 scenes    make_specs.py, 4 parallel agents (3 to 4 beats each)            gate: each snapshotted
7 sound     collect_sfx, build_mix, build_video, lint                       gate: 0 errors
8 render    draft -> fresh-eyes review -> fixes -> final -> pre-publish     gate: "postable", aim 8/10
                                                                             gate: safe-zone sheet clean
9 post      AirDrop to phone -> iPhone Mirroring -> stage in the app        Sourabh taps Share
```
Then `cover/cover.png` (a strong early frame) and `publish.md` (Hinglish caption, 5 hashtags,
music credit, review trail).

### 1 to 3. Idea, run, script
- Tell it as a family moment (Mummy asks, Beta dodges, jugaad, Mummy's punchline), funny, never
  formal. `docs/research/hooks-and-length.md` and `docs/research/hindi-reel-scripts.md`.
- **Structure that reviewers rewarded:** frame one is the problem, face-close, with the question
  as a sticker; the payoff flashed by 1 s; the AI named by 8 to 10 s; the how-to step slow enough
  to copy (tap "+", Photos or Camera, send); a character reaction every ~2 s through the chat;
  the punchline sticker; share line that loops back to the hook; follow line last.
- The voice reads the prompt exactly as the chat shows it.
- Hindi is written by subagents into files, never printed in the main thread (it garbles his
  terminal). Ask them to reply romanized.

### 4. Voice (Chinku, ElevenLabs v3)
```bash
python3 scripts/eleven_take.py projects/<reel>/script-hi.txt projects/<reel>/media/voice/take.mp3
.venv-voice/bin/python scripts/split_take.py projects/<reel> projects/<reel>/media/voice/take.mp3 \
    projects/<reel>/script-hi.txt 01-hook 02-... (one beat id per script line)
```
About 600 to 700 credits a take (Starter: 38,758 a month). Lines under 0.8 match: have a
subagent romanize what Whisper heard; Latin "ChatGPT" and the flapped "jugaad" score low but are fine.

### 5. Art (ChatGPT image, Sourabh's Chrome)
- Reuse `brand/characters/` (sheet, prompt, and the art chat link). Keep asking in that chat.
- Ask for "a clean 2x2 grid of four EQUAL vertical 9:16 panels, thin straight white gutters, no
  text, main action in the top two-thirds", four scenes per message. Cartoon only, props too.
- Save: in the chat page, `fetch(img.src)` to a blob, `<a download>` into ~/Downloads, then move
  into `media/art/`. Chrome must allow chatgpt.com multiple downloads (done once).
- `.venv-parler/bin/python scripts/crop_grid.py media/art/gridN.png media/art s05 s06 s07 s08`,
  then copy the panels into `video/assets/img/`.

### 6. Scenes
- `python3 scripts/make_specs.py projects/<reel>` writes each beat's duration and word times.
- Four agents in one message (`references/scene-agent-brief.md`): story open, idea + photo, the
  whole chat sequence, the ending. Give each the romanized voice lines, the image list with what
  each shows, the real run (`video/assets/data/run.json`) and the look: full-bleed Ken Burns, hard
  cuts every 1 to 2 s, punch-ins, comic shake, drawn SVG doodles, Hinglish stickers in Baloo 2 800.
- Agents are resumable with SendMessage: send review fixes and new specs to the same agent.
- Chat look: copy the light chat from reel one's `05-jugaad.html` / `08-prompt.html` (panel 738x954
  at 1.3x, y 240 to 1480, text 52 px+, plain numbered answer, highlighter swipes, no cards).

### 7 and 8. Sound, render, review
```bash
node scripts/collect_sfx.mjs projects/<reel>/video > projects/<reel>/video/assets/sfx-cues.json
python3 scripts/build_mix.py projects/<reel>
python3 scripts/build_video.py projects/<reel>
cd projects/<reel>/video && npx hyperframes lint
npx hyperframes render --quality standard --output ../out/draft-1.mp4   # about 75 s
npx hyperframes render --quality high --output ../out/final.mp4
```
Fresh reviewer each round, no context (`references/review-prompts.md`, adapted: no subtitles,
reply without Devanagari). Stop after about three rounds and hand over the MP4 with the
remaining points in `publish.md`.

**Safe-zone gate (every draft and the final):**
`.claude/skills/reel/scripts/safe_zone_sheet.sh out/draft-N.mp4 /tmp/sheet.png`, then look at the
sheet. Nothing that matters (sticker, chat text, face, "Follow") may touch red or the frame edge.
Reel one failed this once posted: the hook sticker ran off the left edge, "Samajhdar phone" was
cut at the right, and the chat panels and "+ Follow" sat under the right-side buttons. Build
stickers inside x 60 to 940 from the start; tilt and shake must stay inside too.

### 9. Post (Sourabh taps Share)
- Handle @sourabh.anime (Creator). Web login fails for this account; post from the phone app.
- Files to the phone: select the MP4 and cover in Finder, then Share, AirDrop (the phone must be
  unlocked, so iPhone Mirroring off). Then open iPhone Mirroring and stage the reel: select the
  video, no suggested audio, caption, cover from camera roll, "Add AI label" on. Stop at Share.
- Mirroring input: typing garbles (the key press-and-hold accent menu), and long pastes get cut.
  Paste the caption in 2 or 3 chunks and check each; add hashtags with the Hashtags button plus
  a pasted word. Instagram allows 5 hashtags at most.
- Photos permission: always "Limit Access", select only our files, never browse his library.
- **Caption: rethink before reel two.** Reel one's caption retold the whole video like a
  subtitle. Sourabh wants it researched (what a caption should do that the video does not):
  write the findings to `docs/research/captions.md` before writing reel two's.

## Settings that matter

- `narration.json`: `"burnCaptions": false`, `"fonts"` (Baloo 2 woff2 in `video/assets/fonts/`)
  and `"captionFont"`. The render machine has no system fonts; every scene declares `@font-face`.
- Instagram zones: keep text out of y < 230, y > 1500, x > 940 between y 900 and 1500, and a
  60 px side margin (research numbers; confirm once against a real posted reel on his phone).
- Music: `brand/music/` (Kevin MacLeod, CC BY, credit in the caption).

## Traps

- HyperFrames scopes each `<script>`; ids start with a digit, so select with `[id="05-x-root"]`;
  fonts on wrappers, not the root. Lint warns on digit ids: harmless.
- Zero-time `tl.set` is reverted when seeking to 0: set initial state with `gsap.set` too.
- Sub-compositions cannot load local scripts: paste shared code between BEGIN/END markers.
- `build_mix.py` imports from `build_video.py`: they travel together.
- No OS screen recorder: build visuals, don't record them.
- Hugging Face: gated models 403 until he clicks "Agree"; delete models with
  `huggingface_hub.scan_cache_dir().delete_revisions` (shared blob store).
- The English test reel (`projects/everyday-ai-fridge-dinner/`) used the older English path
  (`build_voice.py`, VoxCPM2, burned-in captions). Kept for reference only.
