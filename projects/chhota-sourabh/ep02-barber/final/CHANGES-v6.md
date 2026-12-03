# Ep 02 final v6 (builder notes, 2026-11-28)

Brief: `../V6-BRIEF.md`. Story unchanged. Built by ep02-v6 with three helper agents (v6-arm, v6-end, v6-sound; panes
closed). Their notes: `v6/B/NOTES.md`, `v6/end/NOTES.md`, `v6/sound/NOTES.md`. Shared plan: `v6/PLAN.md`.

## Outputs
| File | What |
|---|---|
| `out/final-v6-nomusic-clean.mp4` | For Edits. 1080x1920, 30 fps, 564 frames, 18.80 s. Foley only, no song, no bed. -18.9 LUFS, true peak -1.8 |
| `out/preview-sarjo-v6.mp4` | PRIVATE preview: the same foley, the song from the pickup on. -15.3 LUFS, true peak -2.9 |
| `out/final-v6-sheet.jpg` | Every 9th frame, frame number and time on each |
| `v6/look/open-strip-a.jpg`, `-b.jpg`, `arm-strip.jpg`, `end-strip.jpg` | 360 px strips (the blind-check inputs) |
| `v6/look/blind-open.txt`, `blind-arm.txt`, `tech.json` | Codex blind answers, frame checks |

Length: 18.80 s (v5 17.90). The opening grew from 4.53 to 6.87 s; the ending after the strokes lost 1.7 s.

## Timeline (frames at 30 fps; `timing.json`, opening numbers in `v6/timeline.py`)
| Frames | Seconds | Shot |
|---|---|---|
| 0 to 79 | 0 to 2.67 | Opening main: clean face, landing 1 (forehead), beat a; landing 2 (brown eye's lashes and cheek), beat b |
| 80 to 98 | 2.67 to 3.30 | Insert: nose close-up, the tuft lands on his nose tip and trembles with his breath |
| 99 to 135 | 3.30 to 4.53 | Opening main: beat c (cross-eyed, pff, the tuft hops and lands back), then the frustrated scrunch |
| 136 to 159 | 4.53 to 5.33 | Insert: the barber's stern face above him, eyes on the scissor tips, one snip |
| 160 to 205 | 5.33 to 6.87 | Opening main: beat d, the give-up (held still 1 s), eyes slide to the brush |
| 206 to 301 | 6.87 to 10.07 | Brush insert 24, wide 48, close 24 (v5 cameras, faces in the new hair) |
| 302 to 349 | 10.07 to 11.67 | A: pickup, he smiles (P = 302) |
| 350 to 429 | 11.67 to 14.33 | B (new): three strokes along the barber's own forearm, contacts 376, 392, 408 |
| 430 to 503 | 14.33 to 16.80 | C set-down 30, D looks up 20, E looks back at the brush 24 |
| 504 to 563 | 16.80 to 18.80 | Last shot: the barber cuts on; push in on the boy; pff, the tuft hops and lands back; hard cut to the loop |

## The brief, point by point
1. **Sound and song.** 0 to 10.07 s has no song and no bed: ear snips (4 dB over v5, blade slide into a dry click),
   dry ticks on the three landings (the nose tuft clearest), sniff, soft palm thump, cape rustle, breath in and out on
   the nose close-up, pff, flutter, tick when the tuft lands back, exhale, then **digital zero from 5.50 to 6.37 s**
   on the give-up hold. The song fades in from the bar line at 9.74 s so **"aaja" starts on the pickup cut (10.07)**,
   "paas hamaare" on stroke 1 (12.53, the word 4 frames after the bristles), "kaahe ghabraaye" on stroke 3 (13.60), the
   second "kaahe ghabraaye" on the cut to E (16.07), equal-power fade over the held note 17.30 to 18.55.
   **In Edits:** put the song on `final-v6-nomusic-clean.mp4` so its clip starts at **9.74 s** (the bar before "aaja";
   "aaja" then falls on 10.07), shortest fade-in, let it run uncut, fade out 17.30 to 18.55. Scripts:
   `v6/sound/mix_v6.py`, `check_v6.py`; all 31 cues pass by level (`v6/sound/CHECK.md`).
2. **Hair.** New shared look, `v6/hair.py` + `v6/hairmap.json` (`v6/gen_hairmap.py`): 190 short fine tapered hairs with
   a sheen and a contact shadow, in drifts, a few across the nose bridge, lip and lashes, six past the outline; 6 of
   the 190 are the longer nose tuft. No hatch clumps anywhere. Frame 0 has 3 tiny hairs. Each landing falls from the blades as a clump
   (5 to 8 frames in the air): forehead at frame 13, brown eye's lashes and cheek at 41, the tuft at 85 (inside the
   nose close-up); more arrives with snips 4 and 5. By the give-up the face carries all 190. Every later face was
   cleaned (one Codex in-place edit each) and carries the same map: level 1.0 on close faces, 0.6 on the five small wide
   faces (at full level they read as a dark mass at 360 px).
3. **Three itch beats.** a: one nose twitch (15 to 18), then frozen with his eyes up at his own forehead to 30 (0.4 s).
   b: the "> <" scrunch with a shrug and a head jerk (42 to 51), eyes up at the hand, then his hand pushes up under the
   cape (drawn as a hand shape, 59) and stops at the collar (62), held to 77 (0.5 s); the camera tilts down 45 px with
   it so the hand stays above y 1500. c: cross-eyed at the tuft 99 to 116 (0.6 s), pff 117, the tuft hops 112 px up,
   turns once and lands back on the same spot at 129; his eyes follow it up and down. Added: a hard frustrated scrunch
   with a small tremble (130 to 135) as the peak before the barber's calm face. d: shoulders drop, lids half down,
   mouth corners down, held 162 to 191 (1 s), eyes slide to the brush at 195.
4. **Two inserts.** Nose close-up (redrawn sharp from a crop of the plate, hair and tuft from the map). Barber's face:
   new drawing from the approved B sheet, low angle, eyes on the scissor tips, scissors open then closed on the snip.
   First draw had the scissors on the other side from the main shot; redrawn with both hands from picture-right as in
   the plate (`v6/open/draw/INS-barber3.png`). Its cape is stretched 110 px at the bottom so the boy's face sits above
   y 1500.
5. **Pinned head.** Head jerk at 42, the palm presses it back at 46 to 48 (down 14 px past centre, then back), a soft
   thump, his eyes flick up to the hand 52 to 58. Whole-frame nudge, as v5.
6. **Forearm.** New closer shot (`v6/B/`): the barber's LEFT forearm straight out, level, palm down, wall above and
   below it; the brush runs wrist to elbow three times, the clippings clear stroke by stroke and fly off. The boy's
   head is about 40 % of the frame width: smile, 4 frames of stun, then the big shock. In the join the shot moves up
   110 px (his shock mouth sat about 40 px inside the bottom 420 px) with a slow 3.5 % push.
7. **Ending.** 185 to 134 frames after B (-1.7 s). 08r1 (front close-up with tears) is dropped. No tear on any cheek:
   a wet waterline inside the lower lid only (D, E, last shot). Last shot: cold snip, then a push in on the boy and the
   opening's gag as a callback: pff, the tuft hops and lands back, tick; hard cut to the clean frame 0.
8. **Kept from v5.** Hard cuts only (13 cuts, one frame of change each, nothing blended: `v6/look/tech.json`). Brush
   head above y 1500 in 02, 03W, 03c, A, C, E (v5 cameras) and in B (above y 1100). Kada and red thread on the LEFT
   wrist in every shot that shows it. One brush. Pickup smile kept.

## Checks
- **Full size and 360 px:** every new opening drawing and state, both inserts, the hop frames, the reframed B, the
  last shot's push; helpers checked their own drawings (notes above). No black or flash frames. Identical frames: 461
  (one) and 505 to 511 (the last shot's ease start, 0.23 s).
- **Codex blind, opening (final frames):** "He feels itchy and increasingly uncomfortable as cut hair lands on his
  face." Clear at strip frame 8 (1.4 s). Marks: "loose hair clippings sticking to his skin". Size: medium.
- **Codex blind, B:** "The man brushes the black hairs off his own outstretched forearm with the white brush."
- **Codex blind, whole reel (94 frames at 300 px, told what the sound does): 6/10 overall**, watch 7, laugh 5, send 5
  (v5: 4, 3, 2). Irritation "medium" (v5 weak). It still calls the ending slightly long and sad; that read was before
  the last shot's push-in, and at 5 fps it saw the pff only as "briefly opens his mouth".

## Open, for whoever judges it
1. **The 7.5 gate is not shown by my proxy** (6/10 on silent frames). The fresh blind QA with sound is still owed;
   a worker cannot start it.
2. **Not heard by ear.** Levels, loudness and cue times only. First thing to listen for: the ear snips (`SNIP_PEAK` in
   `v6/sound/mix_v6.py`) and the zero beat.
3. **No independent continuity checker ran.** Known: B is a new camera angle (side wall) between A and C; the barber
   insert and the nose close-up have a plain or no background.
4. The reel is 0.9 s longer than v5. Fastest trims if wanted: the 03W wide (48 frames, v3's extra look at the brush)
   or E (24).
5. Strokes 2 and 3 play at v4's levels (15 and 23 dB under stroke 1 in the clean file), unchanged.
6. The last shot's push-in enlarges 08r2 about 1.8x: fine at phone size, a little soft at full size.

## Rebuild (from `ep02-barber/`)
```
uv run --with opencv-python-headless --with numpy python final/v6/gen_hairmap.py
cd final/v6/open && uv run --with opencv-python-headless --with numpy python reg6.py && uv run --with opencv-python-headless --with numpy --with scipy python build_open_v6.py && cd ../../..
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v6/end/faces6.py
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v6/end/build_end6.py
cd final/v6/B && uv run --with opencv-python-headless --with numpy --with scipy --with pillow python build_B.py && cd ../../..
../../../.venv-parler/bin/python final/build_v6.py          # v6/render, timing.json, out/final-v6-nomusic.mp4 (silent)
../../../.venv-voice/bin/python final/v6/sound/mix_v6.py final/timing.json && ../../../.venv-voice/bin/python final/v6/sound/check_v6.py
```
v5's `timing.json` is kept as `timing-v5.json`. Codex weekly limit: 26 % after the run (25 % before).
