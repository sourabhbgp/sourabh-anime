# Ep 02 final v5: the irritation reads (builder notes, 2026-11-28)

Brief: `../V5-BRIEF.md`. Story unchanged. Everything from the brush insert on is v4's picture and timing, except the
hair restyle, the two joins and the safe zone.

## Outputs
| File | What |
|---|---|
| `out/final-v5-nomusic-clean.mp4` | For Edits. 1080x1920, 30 fps, 537 frames, 17.90 s. Only foley, no room bed. -21.3 LUFS, peak -2.0 dBFS |
| `out/preview-sarjo-v5.mp4` | PRIVATE preview with the song over the same foley. -15.2 LUFS, peak -2.8 dBFS |
| `out/final-v5-sheet.jpg` | Every 9th frame, frame number and time on each |
| `open/look/v5b-strip-a.jpg`, `-b.jpg` | The opening, every 6th frame at 360 px (the blind-check input) |
| `open/look/v5b-late-360.jpg` | 16 frames after the opening at 360 px |
| `open/look/v5b-blind-open.txt`, `v5b-blind-reel.txt` | Codex blind answers (opening on the final frames; whole reel on an earlier build) |

The reel is 1.33 s shorter than v4 (19.23 s to 17.90 s): the opening went from 176 to 136 frames (4.53 s).

## The new opening (frames at 30 fps; `open/timing-open5.json`)
Snips at 8, 41, 68, 90, 108: gaps 1.10, 0.90, 0.73, 0.60 s. The scissors open and close on each one.

| Beat | Cause | Reaction (held) |
|---|---|---|
| start | 6 clippings and a few small tufts already on his face at frame 0 | neutral |
| a | snip 1; a tuft of 5 hairs drops from the blades (9 to 20) onto his nose tip, tick at 20 | 23 to 34 (12 frames): "> <" squeezed eyes, wrinkled nose, crooked mouth; shoulders shrug up (24 to 35); a quick head shake (25 to 34); sniff at 24. The tuft stays |
| b | snip 2 at 41: the barber's hand shoves his head (whole-frame nudge, 41 to 47); a clipping lands in the lower lashes of the brown eye, tick at 52 | 54 to 65 (12 frames): that eye squeezed, mouth pulled to that side, small head jerk at 54 |
| c | the tuft is still on his nose; snip 3 at 68 | 69 to 117: eyes down on the tuft; his fist pushes up under the cape and cannot get out (3 cape drawings: low lump, high lump left, high lump right with an elbow bump, then back to the low one), shoulders hunched 73 to 91 |
| d | snip 4 at 90 (nudge again) | 98 to 108 (11 frames): small round "pff", no puffed cheeks. The tuft flies off at 100, everything else stays |
| e | snip 5 at 108 drops a new clipping across his nose bridge, tick at 116 | lips pressed from 113; exhale at 117 and the shoulders drop at 118; eyes slide to picture-left (blink 121, open 124, held 12 frames) and the cut to the brush at 136 |

- Camera: one ease-out push from the v4 framing (1.10) to 1.54: 1.24 at the scrunch, 1.44 in the cape struggle, 1.51 on
  the blow. Head nudges, the jerk and the shake are small whole-frame moves. Nothing is a cut-out part warp.
- New drawings (Codex in-place edits, `open/jobs-v5c.json`, `-v5d.json`, `-v5e.json`, registered by `open/reg.py`):
  `CB1`, `CB2`, `CB3` (cape struggle), `CS1` (shrug), `F-scrunch3`. The squint, cross-look, blow, pressed lips and
  side look are the first v5 pass's faces. Head locked, features only, as before.
- Built by `open/build_open_v5.py` (new). `open/build_open.py` still builds v4 and v3; its `HAIR=v5` branch is the
  first v5 pass and is superseded.

## Hair
- **Look:** bold tapered black clippings with a light rim on one side, the same look as the cut hair on the cape.
  26 of them in one fixed map (`open/strandmap.json`): across the nose bridge, in the lower lashes, one on the lip
  corner, one past each cheek outline, the rest in small groups on the cheeks, chin, jaw and forehead.
- **Opening:** the dense v4 hatch is down to three small tufts (picture-left cheek, chin, forehead): 2,108 px of the
  14,791 px v4 map (14%). The nose and eye area carries no hatch.
- **Every face from the brush on** (`v5/faces5.py`, 11 faces): the lighter v3 clump face, none of the dense v4
  additions on the face, 34 to 56% of the clump strokes removed (eyes, brows and mouth protected), then the same 26
  clippings placed from three landmarks per face. `v5/strand-skip.json` lists clippings left off a head where they
  would float or cross an open mouth.
- **This is more than the "about half" in the brief.** With half the hatch left, two blind reads still said "dirt,
  scratches or whiskers". The last blind read says "short black hair clippings: little curved strands, prickly dashes
  and small tangled tufts".

## Technical fixes (QA-V4-TECH)
- **Joins:** hard cuts at 136 (opening to insert), 160 (insert to wide), 208 (wide to close), 232 (close to pickup).
  Measured: one frame of change at each, nothing blended either side. No two heads, no ghost brush.
- **Safe zone:** brush head ends at y 1425 to 1430 for the whole wide (03W) and y 1474 to 1482 in the close (03c).
  The wide is now one slow push (the first v5 pass whip-pushed over its last 7 frames and took the brush under y 1500).
  Pickup and set-down keep the first v5 pass's 250 px lift (`v5/build_betrayal5.py`): head above y 1500.
- **Pickup smile kept.**
- No black, frozen or flash frames in either file.

## Sound
- No room bed. Opening cues (CC0 Freesound, sources in `../step1/sfx/src/sources.json`, levels in
  `v5/sound/v5cues.py`): 5 snips rising in level and pitch, ticks at 20 (the tuft, clearest), 52 and 116, sniff at 24,
  "pff" at 98 with a faint flutter at 100, exhale at 117 (new cue). All confirmed present in the mix by level.
  Sounds after the opening are v4's, at v4's gain.
- **Song:** same rules as `MUSIC-PREVIEW.md`. The opening is two beats shorter (40 frames against 1.315 s), so the
  first snip now lands on beat 3 of the fill bar instead of its downbeat and every line lands on the same picture
  event as v4, 18 ms earlier: "Sar" 1.58 s, "aaja" about 7.2 s (pickup cut 7.73), "paas hamaare" on stroke 1 (9.67),
  "kaahe ghabraaye" on stroke 3 (10.73) and again as he looks up (12.93), fade 14.90 to 17.30 over the held note,
  cold snip at 17.10. Fade-in 0.4 s from frame 0.
- **In Edits:** place the song so the second "Sar jo tera chakraaye" starts at about 1.6 s.

## Checks
- **Full size and 360 px:** every opening drawing and all 11 later faces viewed at full size, the opening and the later
  shots as 360 px strips. Found and fixed at full size: the thinning had nicked the outer end of an eyebrow on the last
  face; the lash clipping started inside the eye on the big-eyed faces; kept bits of v4 hatch read as dark spots;
  clippings crossed the eyebrows.
- **Codex blind, opening, final frames:** "He feels tickled and irritated by loose haircut clippings landing on his
  face." Clear at frame 5 of the strip (0.8 s). It lists every beat in order, including "squirms and hunches again"
  and "purses his lips and blows at the hairs". Size: "Medium overall, with a couple of big face scrunches."
- **Codex blind, whole reel (72 frames at 300 px): 6/10, four builds in a row.** It first sees discomfort at 1 s. Its
  weakest three on the last run: the clippings are ambiguous (run before the last two hair fixes), repeated beats
  stretch a simple joke, the ending holds disappointment with no second payoff. The last two are the part the brief
  locks. I did not rerun the whole-reel read after the final hair fixes.

## Open, for whoever judges it
1. **The 7.5 gate is not met by my own proxy.** The opening now reads, but Codex scores the reel 6/10 because of
   length after the reveal and the ending. That needs a call on the locked second half.
2. **Beat a sits at the top of "medium".** The scrunch plus the shoulder shrug is the biggest moment; Sourabh found
   v1's faces too much. Lighter in one line each: `scrunch="F-scrunch"` in `FACES`, or drop `(24, "CS1"), (36, None)`
   from `CAPE`.
3. **The barber's push is a whole-frame nudge**, so the room moves with the head. It reads as a small bump. A drawn
   head-tilt frame would be truer.
4. **Not heard by ear.** Sound was checked by cue times, levels and loudness only.
5. **No independent checker ran** (a worker cannot start one). The continuity-check gate is still owed.
6. Later-face clippings are placed by a three-point fit, so on the two turned heads they sit a few pixels off the
   opening's spots.

## Left in place from the first v5 pass (superseded, not deleted)
`open/V5-CHECK.md`, `open/look/v5-*`, `open/draw/F-scrunch.png`, `v5/sound/CHECK.md`, `CHECK-NOTES.md`, `check.py`
(all describe the 176-frame opening), `v5/render-part1/`, `out/mix-nomusic-v5.wav` (19.23 s, with the bed).

## Rebuild (from `ep02-barber/`; `.venv-parler` and `.venv-voice` live at the repo root, so prefix them with `../../../`)
```
cd final/open && uv run --with opencv-python-headless --with numpy python reg.py CB1 CB2 CB3 CS1 F-scrunch3
uv run --with opencv-python-headless --with numpy --with scipy python build_open_v5.py        # open/frames5, timing-open5.json, strandmap.json
cd ../.. && uv run --with opencv-python-headless --with numpy --with scipy python final/v5/faces5.py
HAIR=v5 .venv-parler/bin/python betrayal-test/build2.py && HAIR=v5 .venv-parler/bin/python final/v5/build_betrayal5.py
HAIR=v5 CUT=v5 OPEN5=1 .venv-parler/bin/python final/build.py                                  # final/render, timing.json
ffmpeg -framerate 30 -i final/render/f%04d.png -c:v libx264 -crf 15 -pix_fmt yuv420p final/out/final-v5-nomusic.mp4   # picture only
.venv-parler/bin/python final/mix_clean.py v5 && .venv-voice/bin/python final/mix_preview.py v5 v5 -1
```
`final-v5-nomusic.mp4` is only the silent picture the two mix scripts read; I deleted it after each build.
