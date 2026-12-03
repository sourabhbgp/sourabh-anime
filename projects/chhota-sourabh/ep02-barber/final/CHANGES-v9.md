# Ep 02 final v9 (builder notes, 2026-11-28)

Brief: `../V9-BRIEF.md`. Base = v7 (not v8). Cue sheet: `v9-cues.md`. v7 and v8 files untouched (`final/timing.json`
is not rewritten; v9 writes `timing-v9.json`).

| File | What |
|---|---|
| `out/preview-sarjo-v9.mp4` | PRIVATE: picture + sounds + the song from frame 0. 13.43 s, -15.1 LUFS, TP -2.7 |
| `out/final-v9-nomusic-clean.mp4` | Edits base: sounds only. -19.5 LUFS, TP -2.0. Song start: source 59.09 (just before the 2nd "Sar jo tera") at reel 0 |
| `out/final-v9-sheet.jpg` | Every 9th frame with frame number and time |
| `v9/look/blind-*.png/.txt` | The blind Codex strips (360 px) and answers |

## What changed from v7
1. **Hair = 7 loose clumps, not a texture** (`v9/gen_hairmap9.py` -> `v9/hairmap9.json`, `v9/hair.py` = v6's API + `wmin`/`wmul`).
   Each clump is 4 to 7 long dark near-parallel hairs with one shared bend (no radiating "spider"): cheek, brow, lashes,
   one past the right cheek outline (snip 1); one across the nose bridge, one on the upper lip edge, one past the left jaw
   (snip 2). They fall as whole locks (one transform per clump, 10 to 11 frames), so no scattered "crack" strokes cross the
   face, and they sit in the same places on every later face (one map, each face's landmark affine; 1.6 to 1.7x thicker on
   the small wide faces). 190 hairs -> 36.
2. **Physical itch in the first 2 s** (`v9/open/build_open_v9.py`): cross-eyed at the hair (0.83 s), nose scrunch-and-wiggle
   (2-frame pulses, 0.83 to 1.47), near-sneeze (new in-place edit `OF-sneeze`: eyes squeezed, nostrils flared, "aah";
   frame tips up, 1.47 to 1.80), then the head-shake try: new whole-plate drawing `OT-tilt` (head tilted, shoulders hunched
   under the cape, the barber's fingers pressing) held 12 frames with a jolt and a 2-frame shimmy, then back with a press.
   No half-lid "bored" face. Opening 105 -> 92 frames.
3. **Hope**: the wide is 30 frames (was 48) and is now brush > barber > brush (`S1-03Wr2`, cleaned by Codex, new hair).
   Bigger pickup smile `FA-big` (cheeks up, chin up a touch, eyes open). Close stare 24 -> 27 (sets P on the song).
4. **Betrayal in steps** (`v9/B/build_B9.py`): stroke 1 `B-s1` (smile still, one brow up, eyes on the brush), stroke 2
   `B-s2` (frozen, slipping grin, sweat drop), stroke 3 `FB-shock` + a 4-frame snap push-in to 1.30x that lifts his face
   clear of the bottom UI (mouth at about y 1320) and keeps the forearm strokes in frame. Hit sound on it.
5. **Shorter tail + topper**: C 30 -> 21, D 20 -> 12, E 24 -> 14 (-0.9 s). Last shot 60 -> 55: the barber cuts on, a
   fresh clump falls 9 frames from the blades onto his nose tip, dry tick, his brimming eyes cross at it (`L-cross`),
   deadpan hold, hard cut to frame 0. The v7 pff/tuft hop is gone.
6. **Brush insert**: 7 cut hairs on the bristles, 6 on the counter around the base.
7. Kept: hard cuts only (the two tilt swaps are drawing swaps, no dissolve), brush above y 1500, kada LEFT, one brush,
   the brush never touches the boy, faces only in-place feature edits (the tilt is the one whole-plate drawing).

New Codex images: 7 (`v9/draw/jobs-v9.json`, all first try; registered by `v9/faces9.py`, ECC shifts under 2.5 px).

## Song
P = 173 puts frame 0 at source 59.09, so the reel opens ON "Sar jo tera chakraaye" (a phrase start, 0.08 s fade-in)
and "aaja pyaare" lands on the pickup cut, "paas hamaare" on stroke 1, "kaahe ghabraaye" on stroke 3 (the hit), the
second "kaahe ghabraaye" on the last shot's start. Fade over the last second (12.33 to 13.33). The loop restarts on "Sar".

## Checks
- **Blind Codex** (fresh `codex exec`, the 360 px strip alone):
  - Opening (7 frames): "The boy feels itchy and uncomfortable as loose hair clippings land on his face during the haircut. He squeezes his eyes shut and scrunches up his face, then looks annoyed."
  - Wide (one frame): "There are small black hair clippings on the boy's face. They're scattered across his cheeks and near his mouth."
  - Strokes (4 frames): "The barber brushes loose hair off his forearm. The boy goes from curious to shocked and frightened."
  - Last shot (5 frames): "The barber has just cut his hair, leaving clippings scattered over his face and cape. The boy goes cross-eyed trying to look at the hairs tickling his nose."
- **Technical**: 403 frames, 1080x1920, no black frames. Hard cuts at 92, 116, 146, 173, 221, 301, 322, 334, 348 plus the
  intended drawing swaps at 54 and 66 (tilt) and the 3-frame snap push at 280 to 282. Held identical frames only 349 to
  352 (camera ease start, as v7). All 13 sound cues peak within 2 frames of their picture (stroke 2 is masked by stroke 1's
  tail, as v7). Song rides as v7 (3 dB under snips, strokes, knock, tick; 2 dB under the early soft snips).
- Full-size checks: opening frames 46, 56, 82; B 57 to 79; insert 100; last shot 360 to 400 (after the fix below).
  360 px: opening strip, B strip (`v9/B/look/strip-360.jpg`), whole-reel sheet.
- Fixed during the build: the sneeze edit left the old brows at the ellipse edge (paste ellipse widened); the push-in
  first moved his face INTO the bottom UI (window direction reversed); the topper first landed between the brown eye and
  the nose (now targeted on the drawn nose tip and turned to lie across it).
- Not heard by ear. No full blind panel run (that is for the orchestrator).

## Known
- Reel is 13.4 s, under the 15 to 18 s in STORY.md's decisions (the brief's trims plus the song alignment).
- The sneeze edit keeps two faint lid-crease arcs above the closed eyes (Codex's creases); fine at 360 px.
- In the opening the brow clump sits close to the brown eye's brow; at 360 px it can read as a bushier brow.
- The tilt frame's hair uses landmarks read by eye (350,985 / 535,935 / 470,1075); placement is approximate.
- Stroke 2 is still about 12 dB under strokes 1 and 3 (v7 levels).

## Rebuild (from `ep02-barber/`)
```
uv run --with numpy python final/v9/gen_hairmap9.py
uv run --with opencv-python-headless --with numpy python final/v9/faces9.py
cd final/v9/open && uv run --with opencv-python-headless --with numpy --with scipy python build_open_v9.py && cd ../../..
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v9/end/build_end9.py
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v9/B/build_B9.py
uv run --with opencv-python-headless --with numpy python final/build_v9.py
../../../.venv-voice/bin/python final/v9/sound/mix_v9.py
```
