---
name: reel
description: Use when making an Instagram reel (and its YouTube Shorts twin) end to end, or changing, re-voicing or re-rendering one. The proven path is a Hindi cartoon family story (only the characters it needs, deep narrator) about an everyday AI use: script with emotion approved by Sourabh, a real ChatGPT run, each character in their own ElevenLabs voice, a researched storyboard, ChatGPT-image art in 2x2 grids with lip-flap mouths on talking panels, free sounds and CC BY music, parallel HyperFrames scene agents, fresh-eyes reviews, the safe-zone gate, a designed cover, a short caption with the music credit, staging the post in Chrome, then the YouTube version.
---

# Reel, version three

Proven on reel three, `projects/everyday-ai-fridge-dinner-v2-hi/` ("Kuch bhi ki saza", posted
2026-09-30 on Instagram and YouTube, pre-publish 7.5/10, lip flap on every talking shot). Reel two
(`projects/everyday-ai-ac-16-hi/`) is the model for a three-character fight. Copy their structure.
Improve this file after every reel.

## Non-negotiables

- **Everything shown is real.** Every prompt and AI answer (on screen or said by the narrator as
  the AI's answer) comes from a real ChatGPT run, saved in `media/runs/`, listed in `facts.md`.
  Shortened is fine, invented never. Need a clearer explanation? Ask a real follow-up in the
  same chat.
- **Nothing private on screen.** Generic characters. Fictional prop amounts only.
- **No third-party app filmed.** The chat is our own light UI, "ChatGPT" as plain text, no logo.
- No em-dashes. Plain spoken Hindi. Ideas: the **reel-idea** skill. Scripts: the **reel-script** skill.
- **ElevenLabs is for voices only** (limited credits). Sounds and music come from free sources.
  ChatGPT (his Chrome, his account) makes the art and the AI run.
- **Posting is always Sourabh's action.** Stage everything, stop at Share. A WhatsApp message is not posting approval.
- **WhatsApp:** watch with the free title watcher (`scripts/wa_watch.sh`), no timed polling; send files as Document.
- **API agents:** cap $10, render before polish, notify at 70 % of the cap (a $4 cap stopped one mid-task).
- **Git: one branch per reel** (`reel/NN-slug`, see CLAUDE.md), one batched commit per session.

## The path and its gates

```
0 branch     git switch -c reel/NN-slug; .claude/skills/reel/scripts/new_reel.sh <campaign>-<slug>
1 idea       reel-idea skill                                                     gate: Sourabh picks
2 real run   ChatGPT in his Chrome; save prompt, answer, screenshot              gate: every AI line has a run
3 script     reel-script skill (writers, blind critics, merge)                    gate: SOURABH APPROVES the text
4 voice      eleven_dialogue.py -> split_take.py -> timing.json                  gate: judge agent + edges quiet
             complete audio on a listening page                                   gate: SOURABH APPROVES the audio
5 storyboard director agent + critic (shots, silent beats, sound, safe zones,    gate: critic 8/10
             each scene's characters and places)
5a refs      characters (scene costume and state) + places, in Studio            gate: SOURABH APPROVES every ref
             "Characters and places": MANDATORY, no scene frame before it       (Studio + codex_image.py enforce)
6 art        sheets -> 2x2 grids -> crop -> upscale_art.sh                        gate: contact sheet checked
             talking panels -> one mouth grid each -> align_mouths.py            gate: check.png clean
7 sound      reel-sound skill (sound sheet, free SFX, CC BY music, one reel-wide mix)
8 scenes     make_specs.py, 4 parallel scene agents                               gate: each snapshotted, lint 0
9 render     draft -> fresh reviewer -> fixes (x2 to 3) -> pre-publish -> final  gate: postable, aim 8/10
                                                                                  gate: safe-zone sheet clean
10 cover     designed cover (see below)
11 caption   publish.md (docs/research/captions.md)
12 post      Chrome, instagram.com; credit in the caption; stop at Share          gate: live on the profile
13 youtube   only after he approves the Instagram MP4; subscribe ending; stop at Publish
14 clean     once live: scripts/clean_reel.sh projects/<reel> --yes (frees renders, drafts)
```
**Audio is final before any video work starts.** Sourabh reviews the script (text), the audio
(listening page) and then only the finished MP4. "Show nothing in the middle, only the full film" (2026-12-22): the
orchestrator accepts pictures and scenes with fresh checkers.

### 2 and 3. Run and script
- Load the **reel-script** skill first, every time (story, language, emotion, process).
- Line format: `[SPEAKER, mood, pace] text` (SPEAKER = a key of `brand/voice/cast.json`),
  plus `# SEE:` visual notes, `# HOLD n` (silence after a line) and `# LEAD n` (silence before
  the first line, for an establishing shot). Keep `script-roman.txt` in step with `script-hi.txt`.

### 4. Voice (cast in `brand/voice/cast.json`)
```bash
python3 scripts/eleven_dialogue.py projects/<reel>/script-hi.txt projects/<reel>/media/voice/take.mp3
.venv-voice/bin/python scripts/split_take.py projects/<reel> projects/<reel>/media/voice/take.mp3 \
    projects/<reel>/script-hi.txt 01-x 02-y ...   # one beat id per spoken line
```
- One Text to Dialogue request for the whole scene (natural hand-offs), stability from
  `cast.json` (`0.0`, creative, for expression). About 600 credits a take.
- `split_take.py` transcribes in short chunks (Whisper drops stretches of long files), cuts in
  the middle of real pauses, fades edges, applies HOLD/LEAD and the pace tempo.
- **Gate: a judge agent** reads `heard.txt` (script vs what Whisper heard per beat, romanized) and
  checks every beat starts and ends in silence. Digits and English words scoring low are fine;
  a key word misheard in two takes is real.
- **Fix single lines, not the take:** regenerate that line 2 to 4 times INSIDE its scene (same
  script around it; lone-line takes lost the tone, reel nine), keep one Whisper confirms, splice
  only it into the approved audio at the pause (new words go in front of kept audio), re-split. A line that ENDS a request
  gets its last word cut off: add a throwaway guard line from another voice after it and cut
  that off at the pause.
- Give him the COMPLETE audio (all beats joined) on a local listening page, never a sample.
- **A script change after the take** (he re-plotted the fridge opening twice): record ONLY the
  new lines as their own small take (the line before as context, a guard line after, 3 takes),
  split it, level each new beat to the matching old beat with a LUFS gain (ebur128), then rebuild
  `timing.json` with the new beats and every later beat shifted (`media/voice/opening/` in the
  fridge remake). Mark the new lines NEW on the listening page.

### 5. Storyboard
- **Characters and places first (Sourabh, 2026-11-15, hard gate).** Before any scene frame: every character (in the
  costume and state the scene needs: soaked, sick, night clothes) and every place (a character-free master) that the
  scene uses is drawn as a ref and approved by him in Studio's "Characters and places" section. The director lists
  each scene's characters and places; a scene's frames are drawn only after all of its refs are approved.
- **REQUIRED:** the director agent and the critic load the `reel-direction` skill first (scene plan, new characters,
  comedy staging, 9:16 composition, panel wording, storyboard check).
- **Camera with a reason (Sourabh, 2026-10-12, reel five experiment):** an angle changes only when the story's point of
  view changes; at most one camera move per scene (a tilt that IS the reveal, a push toward the moment that matters).
  A moving shot needs its own single upscaled image larger than the frame. Record what the angles did in LEARNINGS.
- A director agent writes `storyboard.md` from `docs/research/filmmaking-shorts.md`: every shot
  with time, background, shot size, expression, camera move, sticker, SFX and music cue; silent
  beats (establishing heat, a "trapped" look left and right, a frozen reaction); the ART LIST in
  grids of four; the SOUND LIST. Then a critic applies fixes (buildable from still panels?).
- Silent beats become `# HOLD` / `# LEAD` lines and a re-split: no re-recording.
- **Showing the board frames to Sourabh: Studio** (load the `studio` skill): konte.json slots, drawers write into
  them, he approves and rejects live on localhost:4747, his rounds reach the art agent through the wait loop.

### 6. Art (ChatGPT image, the art chat in `brand/characters/README.md`)
- **REQUIRED:** every art agent loads the `reel-art` skill (`.claude/skills/reel-art/SKILL.md`) before its first image, and every art brief says so.
- **NEVER UPLOAD A WRONG IMAGE (Sourabh's hard rule, repeated many times on 2026-10-07).** To fix a panel, never upload
  that panel or any image (or crop) that contains the mistake: ChatGPT copies it and the same error comes back. Upload only
  character-free backgrounds and the character sheets; describe the pose in words (which hand, where, how it holds what);
  to place a character into a scene, give ChatGPT the character-free background AND a correct character/costume reference
  in one message and let ChatGPT draw her into it (Sourabh, 2026-10-07: local compositing of separately drawn pieces
  looked wrong and wasted time); local compositing only for tiny props. Before every upload,
  name the file and confirm it has no mistake in it. Every art-agent brief repeats this rule.
- **Pack images:** full panels 4 per 2x2 grid, small fixes (faces, mouths, inserts) 6 to 8 per image; count before generating.
- **Physics and seams:** for every panel, which hand holds what and would it really work; diff every patched panel
  against its pre-edit file (changes only inside the intended box, no straight seam lines).
- **FRAMING GATE (Sourabh's standing rule; he must never have to repeat it).** Characters fill at most about
  half the frame; the room, house or street always shows; camera push-ins end at or under 1.10x (exception, 2026-10-12: a moving shot over its own larger image may travel
  further, marked `/* moving-shot */`, as long as the character stays at most half the frame at every moment). Never ask
  for "waist-up" or "close" framing in an art prompt: talking panels are MEDIUM-WIDE (head to knees, character
  about half the panel height, room on both sides). A small lip flap is the accepted trade-off (reel four,
  2026-10-02: waist-up prompts plus 1.2 to 1.3x pushes made Beta and Mummy fill 70 to 80 percent of the frame
  and he caught it). Gate after the contact sheet: a separate checker agent judges ONLY framing on every
  panel; any panel over half is redrawn before scenes start. Gate before every render:
  `python3 scripts/check_framing.py projects/<reel>` must pass (it fails on any camera scale over 1.10).
- **Characters fill at most about half the frame; the room, house or street always shows.**
  Medium or wide shots only, no face-filling close-ups. Push-ins on character shots at or
  under about 1.1x.
- **Faces match the recorded voice at the same intensity** (mildly annoyed = raised eyebrow,
  tight lips; only a shouted line gets a shouting face).
- **The avatar's key:** every panel with him shows the small dull brass key on a black thread
  (subtle, not highlighted; spec in `brand/characters/sourabh/README.md`). Attach `face-final.png`
  to every prompt with him and check that the jaw has not gone slim. The glow in the
  `script-rules.md` key beat is a scene effect, not drawn.
- **Continuity:** the AC is OFF (warm light) until it is switched to 24, then ON (cool blue). Say
  it in every prompt.
- Sheets first (a new character, the location sheet), then "a clean 2x2 grid of four EQUAL
  vertical 9:16 panels, thin white gutters, no text or numbers anywhere, faces in the middle
  band". Clocks, displays and bills blank: we draw numbers as overlays.
- Save: `fetch(img.src)` in the page, `<a download>`, move from ~/Downloads. Crop with
  `.venv-parler/bin/python scripts/crop_grid.py`, then **`scripts/upscale_art.sh`** (panels come
  out ~464 px wide; Real-ESRGAN makes them sharp at 1440). Keep an `ART-MAP.md` (which grid slot
  is which panel) so `video/assets/img/` can be rebuilt.
- Check all panels on one contact sheet before scenes.
- **Talking panels get lip flap** (approved 2026-09-30, `lab/lip-flap/`): waist-up, face about a
  third of the panel width (under ~300 px on the 1080 frame the flap reads small), mouth closed and
  clear. Per panel: `scripts/align_mouths.py crop` the face box, upload `face-1024.png` to the art
  chat for a 2x2 mouth grid (closed, slightly open, open, wide, in the panel's mood), then
  `align_mouths.py cut` (lines up, skin-matches, feathers; check `check.png`). States per beat:
  `scripts/lipflap.py <beat.wav>` (`--cap` keeps a hum closed). Write `video/LIPFLAP.md` (positions
  in cam space plus the snippet) for the scene agents; model: the fridge remake's.
- In the art chat, send with the Send button, not Return (a long typed prompt was lost once);
  download only after the new image's alt appears (a too-early fetch saved the previous grid).

### 7. Sound and music
- Load the **reel-sound** router (sources and licences, order of work, sound sheet, modes), then its sub-skills:
  **sound-ambience** (beds, outside heard from inside, pauses), **sound-sfx-comedy** (foley, hits, comic timing),
  **sound-mix** (voices, music ducking, loudness, phone check). Commons downloads use a generic User-Agent (no personal email); files
  go in `media/sfx/` with `CREDITS.md`, where `build_mix.py` looks before the shared library.

### 8. Scenes
- `python3 scripts/make_specs.py projects/<reel>`; four agents in one message
  (`references/scene-agent-brief.md`), each owning a storyboard section, told: the storyboard,
  the voice lines, the art list, the real run (`video/assets/data/run.json`), the sound names.
- Agents are resumable with SendMessage: send review fixes to the same agent. Cross-scene seams
  (a stamp that carries over a cut) must be agreed between the two agents.
- Every picture is synced to its line; the speaker's face need not show (a back view, off screen, hands, or the
  listener are all fine; Sourabh 2026-11-03); everything moves; stickers in Latin Hinglish, Baloo 2 800, inside x 60 to 940.
- **No panel carries more than about 4 s of lines in a row.** The fridge opening sat on one
  Mummy panel for 13 of 14 s and the reviewer called it not postable; four new panels (tired,
  hands up, writing the note, Beta's shrug) fixed it. Plan panel variety in the storyboard.
- **Frame 0 carries text** (the feed preview is the paused first frame), and every sticker lands
  on or just before its word.

### 9. Render and review
```bash
node scripts/collect_sfx.mjs projects/<reel>/video > projects/<reel>/video/assets/sfx-cues.json
python3 scripts/build_mix.py projects/<reel> --music projects/<reel>/media/music/music-<name>.mp3
python3 scripts/build_video.py projects/<reel>
cd projects/<reel>/video && npx hyperframes lint
python3 ../../../scripts/check_framing.py ..   # framing gate: must pass
npx hyperframes render --quality standard --output ../out/draft-N.mp4
npx hyperframes render --quality high --output ../out/final.mp4
.claude/skills/reel/scripts/safe_zone_sheet.sh out/draft-N.mp4 /tmp/sheet.png   # every draft
```
- **QA first:** an independent agent runs the `reel-qa` skill on every render (scene or full) before the taste review.
- Fresh reviewer each round, no context (`references/review-prompts.md`: no subtitles, reply
  without Devanagari, state his deliberate choices so they are judged as executed). Picture-only
  fixes go straight to the scene agents; anything that changes his decisions (story, opening,
  audio) goes to him as a short choice with a recommendation.
- **Anatomy check at full size** (reel four, 2026-10-03: Beta's headphone cup sat behind a bare ear, "two ears", and
  passed the art agent and four reviews because contact sheets are too small to show it; it went out on YouTube).
  The art agent and every reviewer crop each character's face and hands at full size: ears, eyes, fingers, phone
  grip (screen toward the holder, never toward us), headphones, tears. "Headphones half on" prompts drew the near cup
  behind the ear: ask for the near cup ON the ear. Reviewer scores are necessary, not sufficient: a lenient review
  gave a hook 8.8 that Sourabh rated 6; I look at the key frames myself before he sees anything.
- Safe zones: nothing that matters in y < 230, y > 1500, x > 940 between y 900 and 1500, or the
  60 px side margins, including during tilt and shake.

**Watermark (Sourabh, approved 2026-12-23): every new video, from reel 17 on, carries `brand/watermark/watermark.png`** (SA logo with
"Sourabh Anime" under it, white, about 62 % visible). He leaves the place to us; it must never hide anything. Rules for the place:
`brand/watermark/README.md` (empty area inside the picture, tested against every frame, off the most emotional shots). Check it on the
final render, on both the Instagram and YouTube files.

### 10. Cover
A designed cover, not a raw frame: the key character panel full-bleed with the room visible, a
clear question as the title (reel two: "AC kitne pe chalayein?" / red 16 vs blue 24 badges /
"Jaldi thanda kaun karega?"). No repeated taglines or series pills across reels (Sourabh, 2026-09-30:
"Ghar ki bahas, AI ka faisla" was reel two's; each cover gets its own line, e.g. a tease of the tip). All text
auto-sized inside the margins and inside the 3:4 profile-grid crop (y 240 to 1680), faces clear.
The title must read as natural Hindi on its own: no half-phrases.
Start from the hook's strongest approved frame and a line heard in the film (reel 16: the push, "Jao yahan se!"); he
rejected three quiet covers first.

Never answer the film's question in the cover or caption (reel ten "TIME HEALS" + "sab theek hone lagta hai" told the
ending before the first frame).

### 11. Caption (`publish.md`, rules in `docs/research/captions.md`)
- Short and simple, clean punctuation and spacing: a one-line hook question, one line only the
  video cannot say (the caveat), one open question, one AI-disclosure line, 2 to 5 hashtags
  (#AIjugaad is the fixed brand tag). Never retell the video. No share/tag/comment asks.
- The CC BY music credit is the caption's LAST line (researched 2026-09-30, see step 12).

### 12. Post (API `insta-upload` skill, or desktop Chrome as in 12b: both proven)
- **Always the designed cover** via `--cover-url` (tmpfiles JPEG), never a video frame; open `cover.png` for Sourabh to
  SEE before his go (reel five, 2026-10-13: he asked four times and was shown only a description). If the plan changes
  (trial failed, re-post), redo the whole checklist: cover, caption, settings.
- Trial reels: the API flag did not work (reel five went out normal); a trial goes through the phone app.
- **Post every new reel as a TRIAL first** (Sourabh, 2026-11-18; Edits' share sheet has the trial toggle, manual
  graduation). Read at 24 h; share to followers only if skip is in our 27-35 % range. Edits-library songs are
  Instagram-only: a YouTube upload needs a version with free music in their place (never the Edits export).

- **Once the reel is live, clean up** (Sourabh, 2026-10-14): `.claude/skills/reel/scripts/clean_reel.sh
  projects/<reel> --yes` deletes render frames, join-tmp and draft MP4/WAVs (~45 GB over five reels). It keeps
  the final MP4s (Instagram re-compresses, so its download is not a master), art, voices, music and tracked code.

#### 12b. Post in desktop Chrome (@sourabh.anime)
- Reel eight went out this way (2026-11-09, chrome-devtools, 171 MB MP4; settings in
  `projects/everyday-ai-totli-zabaan-hi/publish.md`). The web composer has no Share-to-Facebook option: Facebook goes
  separately (`docs/facebook.md`).
- instagram.com in his Chrome is logged in; several accounts are signed in, so check the top-right
  name is sourabh.anime (switch from the account switcher, no password). Create, Post.
- **Upload with chrome-devtools** (`take_snapshot`, then `upload_file` on "Select From Computer"):
  no size limit (a 117 MB MP4 went in, 2026-09-30), so no drag needed. Same for the cover.
- **Caption by a synthetic paste event** (keeps line breaks, no hashtag autocomplete; typing once swapped #AIjugaad
  for #jugaadu), then check it in the snapshot.
- **After he taps Share, do not touch that tab** until Instagram says "Your reel has been shared"
  and the reel is on the profile. Navigating the tab away mid-upload lost the first share of the
  fridge remake (2026-09-30); it had to be staged again.
- **Music credit goes in the caption** (last line), not a pinned comment (researched 2026-09-30:
  guides for Reels say caption; Sourabh: follow what most do). Format: titles, Kevin MacLeod
  (incompetech.com), CC BY 4.0 with the licence link, "Cut and mixed under our voices".
- Crop "Original"; Next; cover via "Select From Computer" (file upload); Next; caption; "Add AI
  label" ON; alt text (Accessibility); Advanced: comments ON, auto-captions OFF. Stop at Share.
- Going Back to change the cover keeps the caption; re-check it with the page's text.
- Fallback: AirDrop to his phone and stage through iPhone Mirroring (paste captions in chunks,
  Photos "Limit Access").

### 13. YouTube Shorts (@thesourabhanime, rules in `docs/research/youtube-shorts.md`)
- **Only after Sourabh approves the Instagram final MP4** (his rule, 2026-09-30: building both at
  once means redoing both if anything is wrong). No YouTube voice line, scene or render before that.
- Same MP4; a "subscribe karo" ending is his call per reel (reel eight went up unchanged,
  `projects/everyday-ai-totli-zabaan-hi/publish-youtube.md`). If wanted, re-voice only the last line; reel two re-voiced only
  its last line (`projects/everyday-ai-ac-16-hi/youtube/`, a context line before it and a guard
  line after it, 3 takes, keep one Whisper hears exactly, pad to the old beat length).
- Render the variant in a copy of the reel (scratchpad), never over `final.mp4`; output
  `out/final-youtube.mp4`, upload text in `publish-youtube.md`.
- Studio (chrome-devtools, his Chrome): switch to the channel first
  (`youtube.com/channel_switcher?next=https://studio.youtube.com/channel/UC6JqCn5_hmCc8SjBTrWXadA`;
  Studio opens on another channel by default). Set the title with `fill`, not select-all and type
  (Studio prefills the file name and select-all missed it once: "final youtubeAaj..."). Follow the Scrapemill flow (`/Users/sourabh/Desktop/scrapeforge-videos/.claude/skills/youtube-publish/SKILL.md`):
  save as Unlisted (if Studio leaves it a draft while checks run, Edit draft and save Unlisted again after
  "Checks complete"), an independent agent verifies the logged-out page against publish-youtube.md, then he makes it
  Public. Upload, title (the caption's first line), description
  (caveat, question, AI line, full music credit, hashtags), Not made for kids, paid promotion
  No, altered or synthetic content No (fully animated; AI line in the description), language Hindi, category
  Education (Sourabh), comments On. Upload
  `cover/cover.png` as the thumbnail BEFORE handing over (channel is phone-verified since
  2026-09-29); if an upload is ever refused, stop and tell him before he publishes. Stop at
  Publish. After he publishes, check it logged out yourself (public, playable, no claims). No pinned comment on a
  story reel unless he asks (then: insertText into `ytd-commentbox #contenteditable-root`, the thread's menu, Pin,
  the dialog's Pin; check "Pinned by @thesourabhanime").

## Settings that matter

- `narration.json`: `"burnCaptions": false` (no subtitles), Baloo 2 fonts; every scene declares
  `@font-face` (the render machine has no system fonts; the ₹ sign needs the Devanagari subset).
- `brand/voice/cast.json` is the fixed cast; `brand/characters/` holds the character and location
  sheets.

## Traps

- HyperFrames scopes each `<script>`; ids start with a digit, so select with `[id="05-x-root"]`;
  fonts on wrappers, not the root. Lint warns on digit ids: harmless.
- Zero-time `tl.set` is reverted when seeking to 0: set initial state with `gsap.set` too.
- Sub-compositions cannot load local scripts: paste shared code between BEGIN/END markers.
- `build_mix.py` and `split_take.py` import from `build_video.py` / `build_voice.py`: keep them.
- ffmpeg: seek on the INPUT (`-ss` before `-i`) when you add filters, or filter times use the
  take's clock (this once silenced every beat after the first).
- ElevenLabs Text to Dialogue ignores the `speed` setting; pace is applied in `split_take.py`.
- No OS screen recorder: build visuals, don't record them.
- `split_take.py` word times can be off by up to about 1 s on some beats (fridge remake 06, 07,
  09): the lip flap is safe (it reads loudness), but stickers keyed to spec words land late. Tell
  scene agents to check word times against the beat wav's loudness before timing a sticker.
- Cover: build it as HTML (`cover/cover.html`, Baloo 2 from `video/assets/fonts`) and render with
  headless Chrome (`--headless=new --window-size=1080,1920 --screenshot`), so it can be edited.

## Reel four lessons (2026-10-02, part 1 v8; v5 had scored 2/10)

- **Emotional reels need two modes.** LIGHT (quick cuts, soft stickers) and SAD (shots 2 to 4 s, one or two long holds,
  no stickers, pops, bouncy easing or comic sounds, cooler grade, real quiet sounds only). Research:
  `docs/research/sad-emotion-visuals.md`, `sad-emotion-sound.md`, `emotional-shorts-pacing.md`; post-mortem in the
  reel's `POSTMORTEM.md`. Tears are allowed where the emotion calls for them (Sourabh, 2026-11-14). The voice track needs real pauses for the holds.
- **Music and room sound:** the **reel-sound** router and its sub-skills (one reel-wide mix, crossfades, ducking, no looped tone).
- **Never warp part of a still** (hand waves, sways, bobs shake the room); swap drawn poses or use whole-panel moves.
  Gestures only on the speaker's own line; continuity of props and outfits across scenes.
- **Agents do the work**, with a written builder brief and a fresh reviewer per scene and for the full reel; show him
  only 8.5+. One Chrome user at a time; fresh ChatGPT chat per batch; time caps on art retries.
- **Covers are posters:** an image that tells the conflict, the title plus one short curiosity hook, bold readable
  font (audience mostly women 24 to 40), never cursive.
- **Hook:** the first 3 s must carry the strongest image or question (part 1 opened on a calendar; he flagged it).

## Reel seven lessons (2026-10-30, "Nani ghost", posted DfHabF9BgC8)

- **Feedback one issue at a time:** he gives a list, then we fix and approve each item before the next (one page, one
  question). Collect all his notes before a full rebuild; trial versions side by side (MORE/LESS music, A/B/C takes).
- **Music in a 2.5 min story:** few tracks from one family, changes only on story turns, scares on silence; he picked
  by ear from auditions over the real scene (`media/sfx/score/*/audition_*.py`, horror catalogue page). The ending after a
  shock gets NO music and NO ambience; slow cosine fades, never a squared ramp (it reads as an instant stop).
- **QA misses he caught:** a broken door-lever grip and mixed mouth styles in one shot. Both are now reel-qa rules
  (hands and grip physics in EVERY shot; one mouth source per shot). Animate any moving part with the in-between method
  (reel-art: start + end frame, all frames in one ChatGPT sheet).
- **Faces follow the story beat, not neutrality:** after a terrifying night he wakes shaken, then uneasy; breathing
  matches the face (fast with lips parted, calming with lips closed). Do not read "he looks normal" as an instruction.
- **Lines must match the picture:** "Phone rakho" was cut because he was not on his phone (cut the phrase from the take,
  room tone in the gap, lips closed over it: no new voice needed).
- **Cover for a twist reel:** no spoiler. He wanted a night, light-suspense cover (scared face + "Raat 3 baje Nani ka
  call?"), not the ghost; the caption stays spoiler-free too (no horror emoji or tag).
- **Delivery:** the master render is 1.3 GB (grain); post a two-pass 6 Mbps copy (~120 MB). Chrome posting: the caption
  goes in with a synthetic paste event (keeps line breaks, no hashtag autocomplete), crop Original, cover from file.

## Reel eight lessons (2026-11-09, "Bai...tho" short version, posted DfhYOhANsIk, YouTube nP46QtPdP6Y)

- **CTA:** short, Nani style: three asks each landing on its own, generic ("Apno ko share kijiye, comment kijiye, aur
  aisi kahaniyon ke liye follow kijiye"), never his name. On screen, our own Latin text button
  pills (white Share and Comment, pink Follow) stack in the upper third, each popping on its spoken word; not symbols
  (ENDING4 replaced the icon version).
- **Shorter = cut whole beats, never trim inside them** (Scene 1 43 s to 28 s); polish an approved scene, never
  restage it (both from-scratch redos were rejected: "the previous was better").
- Skills updated from this reel: `reel-direction` (coverage, visible moves, walks), `reel-expression` (head locked,
  features only), `reel-art` (left/right per shot, face reference, Codex floor), `sound-mix`, `reel-qa`.

## Reel 13 lessons (2026-12-02, "Poora", copied from a reference; detail `projects/reel13-story-copy/LEARNINGS.md`)

- **Copying a reference reel: frame by frame** (Sourabh 2026-12-01). Per cut: extract the reference frame
  (`ffmpeg -ss <t> ... -frames:v 1`), put it FIRST in the image job as the composition ref, draw ours (our cast, made
  Indian), show a pair page (ref left, ours right). Same shots, order, staging, expressions and tears; lines = the
  reference's lines in plain Hindi. Trim its dead air (Scene 3: 41.6 s to 24.5 s, 0.45 to 0.8 s between speakers).
  The 10 steps per scene: `projects/reel13-story-copy/HANDOFF.md`.
- **Orchestrator only** (Sourabh 2026-12-02): the main session reads reports, decides and briefs; every job (drawing,
  sound, voice, build, QA, even a page or a crop check) is a herdr agent with a written `*-BRIEF.md`. Independent
  scenes and parts run in parallel (planners for three scenes at once; draw and build agents split by shot).
- **Render only what changed:** build scripts take `--from/--to` (or one scene) and the full reel is joined from
  unchanged scene files; never re-render the whole reel for a one-shot fix.
- **View copies:** he watches files in `media/view/` (`PART1-vN`, `PART2-vN`, `FULL-vN`); builders never write to a
  file he may have open, and never overwrite an approved file (new name per version).
- **Image budget across all agents:** at most about 90 images an hour and 6 in flight in total (`codex_image.py`
  enforces it and stops on a 429). Say the share in every multi-agent art brief; the job that blocks him goes first.
- **Ending:** no card, no narrator, nobody looks at the camera; a continuous pull-back from the last close into an
  approved wide frame, the CTA text pills (Share, Comment, Follow) fading in together with one soft fade.
