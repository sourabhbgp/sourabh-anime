# Scene brief: building one scene of "Mummy ka birthday" part 1 (v8)

For builder agents. S1 was built this way (2026-10-02) and is the model: `video/compositions/s1.html`,
`video-v8/s1/`, `out/v8-s1.mp4`. Read first: `script-roman.txt` (approved script, the scene's SEE notes are the
creator's intent), `storyboard.md` (style wrapper, modes, S1 table), `POSTMORTEM.md` (what failed before),
`docs/research/sad-emotion-visuals.md`, `sad-emotion-sound.md`, `emotional-shorts-pacing.md` (for sad scenes),
`.claude/skills/reel/SKILL.md` step 6 (framing gate). All paths below are relative to
`/Users/sourabh/Desktop/instagram-brand/projects/everyday-ai-mummy-birthday-hi/` unless they start with `scripts/`
(repo root `/Users/sourabh/Desktop/instagram-brand/`).

## Hard rules

- The audio is FINAL and approved: `media/voice/part1/voice-full.wav` (114.6 s); scene and beat start times are in
  `media/voice/part1/assembly.json`. Never re-record or re-time. Slice your scene's window from it.
- Characters at most about HALF the frame, MEDIUM-WIDE or wider, the room always visible; camera scale at or under 1.10.
- Every talking shot has lip flap (only the speaking face moves). Narrator, Ask Maps and Neha are voice-over.
- Everything moves: one slow move per shot (push, drift), nothing frozen.
- No em-dashes or en-dashes anywhere. No real UI or logos (Google Maps, BGMI): draw our own.
- Never print Devanagari in the terminal.
- LIGHT scenes (S1 to S3): cuts every 1.5 to 3 s, a soft Hinglish sticker at most where the script asks.
  SAD scenes (S4 to S7): shots 2 to 4 s plus the script's holds, NO stickers, NO pops or bouncy easing, NO comic SFX,
  cooler darker grade, only quiet real sounds, one sad piano cue ("Heartbreaking", Kevin MacLeod), her small in frame.
- Faces match the voice intensity.
- NO looped room tone or hum (amb-bedroom, amb-night): the creator heard it as a machine running (S1, 2026-10-02).
  Piano plus voice plus a few real foley sounds only.
- Do not rush: let reactions breathe (S1 felt rushed; its gaps were lengthened). Timings come from assembly.json,
  which is rebuilt by `video-v8/assemble.py` (edit only the gaps there).

## Steps

1. **Plan.** Add a section `## S<n>` to `storyboard.md` in the S1 table format: shots with times (from
   assembly.json), panel, move, voice; sound; art list (2x2 grids of four).
2. **Art** (ChatGPT image in Sourabh's Chrome, the reel's art chat
   https://chatgpt.com/c/6abe9f07-c184-83ee-9edd-8ec03d343660). Use the claude-in-chrome tools (load them with
   ToolSearch in one call: tabs_context_mcp, tabs_create_mcp, navigate, computer, find, javascript_tool, file_upload,
   browser_batch, tabs_close_mcp). Gotchas found on S1:
   - `find` "file input" gives a ref (it was ref_336); `file_upload` the sheets from `brand/characters/`
     (`mummy-beta-sheet.png`, `mummy-saree-sheet.png`, `home-location-sheet.png`, `home-night-sheet.png` for night) to it.
   - Typing into the `find` textbox ref can go to a hidden box. Instead click the visible composer (about x 680,
     y 755 to 780 in a 1456x829 viewport; take a screenshot first), type, then press Return or click the send arrow.
     Check with a screenshot that the message really went.
   - Generation takes 1 to 2 minutes; check with javascript_tool: `[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>800).length`
     grows by one and `document.body.innerText.includes('Creating image')` is false.
   - Save the newest image: javascript_tool `const imgs=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>800);
     const im=imgs[imgs.length-1]; const b=await (await fetch(im.src)).blob(); const a=document.createElement('a');
     a.href=URL.createObjectURL(b); a.download='NAME.png'; document.body.appendChild(a); a.click();` then move it from
     `~/Downloads/NAME.png` into `media/art/`.
   - Prompt = the storyboard's style wrapper verbatim (change MORNING/NIGHT, outfit as the script says), then the four
     panel lines, talking panels with the talking-panel suffix. Look at the grid yourself (resize with sips to ~1000 px
     and Read it) and redo a panel that breaks framing or continuity.
   - Crop and upscale: `.venv-parler/bin/python scripts/crop_grid.py media/art/<grid>.png media/art <n1> <n2> <n3> <n4>`
     then `scripts/upscale_art.sh media/art/<names>.png` (makes `*-hd.png`, 1440 wide). Name panels `s<n><a|b>-<what>`.
3. **Mouths** (each talking panel): find the face on the hd panel (draw a 100 px grid on a preview and Read it), then
   `.venv-parler/bin/python scripts/align_mouths.py crop <panel-hd.png> <x> <y> <size> media/art/mouths/<panel>`
   (x, y = top-left of a square box around the whole face, chin included). Upload `face-1024.png` to the art chat with:
   "Mouth grid for lip sync. Make ONE image: a clean 2x2 grid of four EQUAL square panels with thin white gutters. Every
   panel is the SAME uploaded face, exactly the same pose, framing, size, eyes, eyebrows, hair, earrings, lighting and
   background; ONLY the mouth changes. Keep <the expression>. Top-left: mouth closed (as uploaded). Top-right: mouth
   slightly open. Bottom-left: mouth open, saying 'o'. Bottom-right: mouth wide open saying 'aa', jaw a little lower.
   No text." Save as `media/art/mouths/<panel>/grid.png`, then
   `.venv-parler/bin/python scripts/align_mouths.py cut media/art/mouths/<panel> media/art/mouths/<panel>/grid.png <mx> <my>`
   (mouth centre in face.png pixels; takes up to 3 minutes, use a 600 s timeout). Check `check.png`.
   Overlay position in the 1080x1920 frame: s = 1080/W, off = (H*s - 1920)/2, left = x*s, top = y*s - off, size = size*s.
4. **Scene.** Copy hd panels to `video/assets/img/v8/<name>.png` and mouths to `video/assets/img/mouths/<panel>/`.
   Slice the scene voice: `ffmpeg -i media/voice/part1/voice-full.wav -ss <start> -t <dur> video-v8/s<n>/voice.wav`.
   Mouth states: `/Users/sourabh/Desktop/instagram-brand/.venv-voice/bin/python scripts/lipflap.py video-v8/s<n>/voice.wav > video-v8/s<n>/states.json`
   (states per 30 fps frame from the slice start; slice the array per talking shot).
   Write `video/compositions/s<n>.html` by copying the structure of `video/compositions/s1.html` (shots, `.kb` push per
   shot, mouth imgs inside the shot's `.kb`, `lipflap()` per talking shot, hard cuts; for sad scenes slow dissolves of
   0.4 to 0.6 s are fine). Composition id `s<n>`, root id `s<n>-root`, all ids prefixed `s<n>-`, one paused gsap timeline
   registered at `window.__timelines["s<n>"]`, no Math.random, no Date, no CSS animation. Add `video/specs/s<n>.json`
   `{"duration": <dur>}`. Check frames: `cd video && zsh tools/scene_snap.sh s<n> <t1,t2,...>` then Read
   `/tmp/scene-snap/s<n>/snapshots/contact-sheet.jpg` (resize first).
5. **Sound.** Music: `media/music/hand-trolley.mp3` (light), for sad scenes download "Heartbreaking" from
   incompetech (`https://incompetech.com/music/royalty-free/mp3-royaltyfree/Heartbreaking.mp3`) into `media/music/`.
   SFX in `media/sfx/` (check each file's length; loop short beds with `-stream_loop -1`). Mix like S1 (ffmpeg:
   music about 0.16 volume under voice with sidechaincompress, effects low, loudnorm I=-14 TP=-1.5) into
   `video-v8/s<n>/mix.wav`. Sad scenes: music enters AFTER the hurt lands, fades in over about 2 s; real quiet sounds only.
6. **Render.** Make `video-v8/s<n>/render/` like `video-v8/s1/render/` (index.html host with the one composition and
   `assets/audio/mix.wav`; copy compositions, `assets/img/v8`, the scene's mouths, `assets/fonts`), then
   `npx --yes hyperframes@0.8.78 render --quality high --output ../../../out/v8-s<n>.mp4` (from the render dir).
   Verify mouths in 2 or 3 rendered frames (ffmpeg -ss, crop the face, Read).
7. **Report** to the orchestrator: what you made, file paths, any departure from the script and why. Close any Chrome
   tab you opened. Do not commit.
