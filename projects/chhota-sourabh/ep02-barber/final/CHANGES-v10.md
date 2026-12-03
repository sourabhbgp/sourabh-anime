# Ep 02 final v10 (builder notes, 2026-11-28)

Brief: `../V10-BRIEF.md`. Base = v9. Cue sheet: `v10-cues.md`. Earlier versions untouched (v10 writes `timing-v10.json`).

| File | What |
|---|---|
| `out/preview-sarjo-v10.mp4` | PRIVATE: picture + sounds + the song from frame 0. 13.47 s, -15.1 LUFS, TP -2.9 |
| `out/final-v10-nomusic-clean.mp4` | Edits base: sounds only. -17.3 LUFS, TP -1.9. Song start: source 59.15 (the 2nd "Sar jo tera") at reel 0 |
| `out/final-v10-sheet.jpg` | Every 9th frame with frame number and time |
| `v10/look/faces-360.jpg` | One frame per face state across the reel at 360 px (the hair-map check) |
| `v10/look/blind-*.png/.txt` | The blind Codex strips (360 px) and answers |

## What changed from v9 (brief order)
1. **Hair on the pickup smile.** Cause: in v9 the `FA-big` smile's blush failed the skin-colour test, so every clump was
   dropped. Now it has its own landmarks and the skin mask of the plain FA face (open mouth excluded). Checked on one
   frame per face state (`v10/look/faces-360.jpg`): every face after the landings carries the map; none looks cleaned.
2. **The barber enjoys his own arm.** Codex in-place edits of his face only: `BAR1` (eyes half closed, small pleased
   smile, still looking at his forearm) from just after stroke 1; `BAR2` (lips pushed out, cheeks puffed, three small
   puff lines toward his arm) after stroke 3, with a puff sound. He never looks at the boy.
3. **One swept hair lands on the boy.** On stroke 2 a 2-strand wisp leaves the forearm, drifts down (drawn bigger high
   up, with a pale halo so it reads over his black hair), settles on his upper face; he flinches (`S2-blink`, 3 frames).
   It stays on his face in every later shot (map group 4). The brush never touches him.
4. **Bigger faces in B.** B is now wide (forearm, stroke 1) > close on the boy (stroke 1's confusion, stroke 2's frozen
   grin, the hair landing, the flinch) > wide (stroke 3, the barber's puff) > jaw-drop close with a 3-frame snap in,
   held 26 frames (v9: 22 frames, mostly small in the wide). Closes are crops of the same plate (face about half the
   frame width), with the hair rendered at output resolution.
5. **Ending as a second laugh.** E (look back at the brush) cut (-0.47 s); C shortened 21 -> 17. Last shot 55 -> 57: the
   lock floats down over 15 frames (was 9), his eyes roll up to it (`L-up`), it lands on the nose tip (tick), a true
   cross-eye (`L-cross2`: irises pressed to the inner corners, brimming eyes), one nose twitch (`L-twitch`), the sneeze
   builds (`L-pre1` squint and flare, `L-pre2` eyes squeezed, big "aah"), hard cut to frame 0 on the inhale (sniff
   67167, chopped). Frame tips up a little during the build.
6. **Middle.** Insert 24 -> 16 frames, redrawn with the shop wall behind the brush (Codex edit `INS`, the shutter and street
   gone), one cut lock drops onto the counter. Wide 30 -> 18 (brush look only; the tiny "please?" glance cut). Close
   27 -> 42: stare, a nose twitch (`C-twitch`), the "please?" look up at the barber as a close (`C-up`), back to the brush.
   Total before the pickup 173 -> 168 frames (the song fixes it: frame 0 on "Sar" and "aaja" on the pickup are 5.7 s
   apart, so the middle can only shrink by about half a beat; "aaja" now sings 3 frames after the cut).
7. **Hair reads as hair.** New map `v10/hairmap10.json` (`v10/gen_hairmap10.py`, renderer `v10/hair.py`): each lock is 7 to 10
   finer strands with staggered lengths, a slight fan, a blunt cut end and a long tapered loose tip, 2 loose strays, a
   light rim on the upper side. The brow lock moved off the brow to the temple, steep; the lip lock turned diagonal at the
   mouth corner (it read as a moustache). Same 7 places otherwise.
8. **Small.** The flat-hand drawing (DR) is gone from A (starts on the grip) and C (ends on the brush on the counter).
   Opening scissors: open held 6 frames, half 2 + 2 on each snip (was 4 + 1 + 1). Strokes matched by RMS (now -15.1 /
   -15.8 / -15.2 dB). Sneeze drawing: the lid-crease arcs filled with flat skin (`v10/fix_sneeze.py`).
9. Kept: hard cuts only (the tilt swaps are drawing swaps), brush positions and cameras of A/C as v9, kada LEFT (same B
   plate), one brush, safe zones.

New Codex images: 11 (`v10/draw/jobs-v10.json`, all first try; registered by `v10/faces10.py`, ECC shifts under 1.4 px;
only pixels the edit changed inside the face ellipse are pasted).

## Checks
- **Blind Codex** (fresh `codex exec`, the 360 px strip alone):
  - Smile frame: "The boy's face has small dark hair clippings scattered across his cheeks and nose, so it isn't completely clean."
  - Strokes (8 frames): "The barber brushes loose hair off his forearm above the boy, looking stern at first, then calmly pleased with himself. The boy starts curious and cheerful, watching the brush. As hair falls toward him, he grows tense and wide-eyed, then opens his mouth in shock. Finally, the barber leans down with the brush, looking serious, while the boy slumps miserably in the chair."
  - Last shot (7 frames): "The boy watches loose hair tickle his nose as the barber keeps snipping, going cross-eyed before scrunching up his face and drawing a big breath. He's about to let out a sneeze."
- **Technical**: 404 frames, 1080x1920, no black frames. Hard cuts at 92, 108, 126, 168, 220, 258, 280, 292, 318, 335, 347 plus
  the drawing swaps at 54 and 66 (tilt). Held identical frames only 348 to 351 (camera ease start, as v9). Every sound cue
  peaks within 2 frames of its picture except stroke 1 (+4 frames: the sweep's body peaks late in the sample, as v9).
- Full-size checks: the sneeze fix, every new face (contact sheet of crops), B frames 47 to 57 (the wisp), the last shot
  40 to 56 (the floating lock), the insert drop. 360 px: face-state strip, B strip (`v10/B/look/strip-360.jpg`), sheet.
- Fixed during the build: the first v10 strands were too fine and vanished at 360 px (thickened 1.95x); the falling lock
  and the wisp were invisible over his black hair (pale halo while in the air); the first sneeze-crease fill smeared
  brown (now flat skin, black lines protected).
- Not heard by ear. No full blind panel run (that is for the orchestrator).

## Known
- The barber's pleased face and puff are small in the B wide (his head is about 1/4 of the frame width); the blind check
  read "calmly pleased", but a judge at phone size may still miss the puff lines.
- "aaja" lands 0.1 s after the pickup cut (was on it), the price of the shorter middle.
- The wide (3.60 to 4.17) shows the hair small; the close that follows carries it.
- One faint forehead crease stays at the far left of the sneeze drawing (under the fringe).
- Hair locks are drawn on one map per face, so they do not shift with expression changes inside a shot (as v9).

## Rebuild (from `ep02-barber/`)
```
uv run --with numpy python final/v10/gen_hairmap10.py
uv run --with opencv-python-headless --with numpy python final/v10/fix_sneeze.py
uv run --with opencv-python-headless --with numpy python final/v10/faces10.py
cd final/v10/open && uv run --with opencv-python-headless --with numpy --with scipy python build_open_v10.py && cd ../../..
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v10/end/build_end10.py
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v10/B/build_B10.py
uv run --with opencv-python-headless --with numpy python final/build_v10.py
../../../.venv-voice/bin/python final/v10/sound/mix_v10.py
```
