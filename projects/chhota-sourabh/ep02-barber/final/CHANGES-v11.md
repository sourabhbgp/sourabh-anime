# Ep 02 final v11 (builder notes, 2026-11-28)

Brief: `../V11-BRIEF.md`. Base = v10. Cue sheet: `v11-cues.md`. Earlier versions untouched (v11 writes `timing-v11.json`).

| File | What |
|---|---|
| `out/preview-sarjo-v11.mp4` | PRIVATE: picture + sounds + the song from frame 0. 15.07 s, -15.5 LUFS, TP -2.7 |
| `out/final-v11-nomusic-clean.mp4` | Edits base: sounds only. -15.3 LUFS, TP -2.0. Song start: source 59.15 (the 2nd "Sar jo tera") at reel 0 |
| `out/final-v11-sheet.jpg` | Every 9th frame with frame number and time |
| `v11/look/faces-360.jpg` | The new and changed beats at 360 px |
| `v11/look/blind-*.png/.txt` | The blind Codex strips (360 px) and answers |

## What changed from v10 (brief order)
1. **The sneeze revenge ending.** Last shot 57 -> 56 frames but the lock lands sooner (frame 18, was 24) and the build is
   shorter; then the SNEEZE (`L-sneeze`, Codex in-place edit: eyes squeezed, mouth wide "choo"): the frame kicks (10 % punch
   in + shake), every hair on his face (the L-pre2 set + the nose lock, 31 strands) bursts off in 6 frames toward the
   barber's forearm beside his head, big and haloed in the air, landing lying along the arm; the frame widens to show the
   arm (two strays stay on his face). Then: **forearm insert** (15 f) on a sharp Codex redraw of the plate's own forearm
   crop (`draw/out/ARM.png`), covered in short clippings lying along the arm, the last ones landing on frames 0 to 2;
   **barber close** (18 f) smug (`BCU-bliss`) -> stunned/annoyed (`BCU-stun`: eyes snapped open, down at his arm, brows
   up, moustache drooping), framed low so his hair-covered forearm is in the bottom of the same shot; **wide** (12 f): his
   hand reaches (DA1, 3 f) and grips the brush again in the same spot (DA2), the boy nearly clean with eyes closed and a small
   relieved sniff (`FA-sniff`), then the hard cut to frame 0. **Loop choice:** end on the grip, not on the sniff: the
   barber about to dust himself AGAIN is the topper, and frame 0 opens on the same boy with a clean face (the sneeze cleaned
   it), so the cut reads as "and it starts all over". New beat 1.83 s (sneeze 0.33 + insert 0.50 + barber 0.60 + wide 0.40).
   Tail trimmed: C 17 -> 12, D 12 -> 9.
2. **The barber's bliss big.** B is now wide (stroke 1) > a **close on the barber** (20 f, 0.67 s: eyes shut, smug little
   smile, stroke 2 heard, then the proud puff with puff lines) > close on the boy (his smile freezes) > jaw-drop close. The
   close is a sharp Codex redraw of the wide's barber crop (`BCU`), with in-place feature edits (`BCU-bliss`, `BCU-puff`).
3. **The swept clump readable.** Map group 4 is now a 7-strand clump (was a 2-strand wisp). Stroke 3 at the top of the boy
   close sweeps it off the arm; it falls 15 frames (0.5 s), up to 2.5x bigger in the air with a pale halo, lands on his face
   (tick), he flinches (4 frames). Sound: a tiny whoosh under the fall and the tick.
4. **The middle.** The wide (3.60 to 4.17) is cut; its 18 frames went to the close (42 -> 60) so "aaja" still lands on the
   pickup: stare, two squirms (`BUL` effort face, pasted as a face only, + a side-to-side wriggle), nose twitch, the
   puppy-eyed "please?" (`C-up2`: big shiny eyes, brows up hard, a small pout), back to the brush. The opening's sly side-eye
   is now needy (`F-need`: inner brow ends up, same gaze). The brush idea is 2 shots (insert, close).
5. **Fixes.** The close's eyes (`S03`): both the same size, amber picture-left, brown picture-right, as the master; every
   close state is built on it (the v10 twitch's nose/mouth re-pasted onto it). The pickup smile's picture-right iris was
   golden: recoloured brown (`faces11.brown_iris`, bright-gold pixels only; FA and FA-sad were already brown). Face hair:
   new map `v11/hairmap11.json` (`gen_hairmap11.py`): 4 to 5 longer strands per lock with 2.3x wider gaps and a stronger fan
   (was 7 to 10 packed strands), so they read as separate hairs; the pickup smile keeps its locks.
6. Kept: hard cuts only, no two-head dissolves, brush above y 1500 (the last wide uses C's padded camera; DA1's lowest rows
   come from DA2 so the pad band does not smear red), kada LEFT, one brush, safe zones.

New Codex images: 11 (`v11/draw/jobs-r1.json` 8, `jobs-r2.json` 3), all first try except `BUL`, whose cape bumps read as a
chest and were not used (its effort face only). Registered by `v11/faces11.py` (ECC shifts under 0.8 px; only changed pixels
inside a face mask are pasted). Weekly Codex limit: 1 %.

## Checks
- **Blind Codex** (fresh `codex exec`, the 360 px strip alone):
  - Sneeze sequence (12 frames, sneeze to the hand on the brush): "The boy sneezes during his haircut, blowing loose hair onto
    the barber's hand and arm. The barber notices with a startled look and reaches for a brush. The joke is for the viewer:
    the boy looks innocent and content while the stern barber gets the messy surprise."
  - Barber close (strokes): "The grey-haired barber looks calm and pleased with himself, with his eyes closed and a slight
    smile. In frames 4 and 5, he purses his lips and blows air toward his outstretched arm."
  - Stunned barber (sneeze, insert, smug, stunned): first three tries read "shocked ... noticed something wrong with the
    haircut"; after framing his hairy forearm into the bottom of the stunned close: "The barber looks shocked and confused in
    frame 4, with wide eyes and raised eyebrows. He seems startled by all the hair on his forearm after cutting the boy's hair."
- **Technical**: 452 frames, 1080x1920, no black frames. Cuts at 92, 108, 168, 220, 256, 276, 304, 330, 342, 351, 407, 422, 440
  plus the drawing swaps at 54/66 (tilt); the squirm wriggle (114 to 125) and the sneeze kick are camera moves. Held
  identical frames only 352 to 355 (as v10) and 405 to 406 (end of the sneeze shot). The "CHOO" consonant onset is on frame
  397; the sneeze's "ah" sits under the L-pre2 inhale face.
- Full-size checks: the sneeze burst frames 397 to 406, the insert, the stunned close, the last wide (fixed: red pad smear,
  a stray DA2 thumb), B frames 62 to 84 (clump fall), the eye fixes, the pickup iris. 360 px: `v11/look/faces-360.jpg`, sheet.
- Not heard by ear. No full blind panel run (that is for the orchestrator).

## Known
- The sneeze sample is a CC0 "cute anime girl sneeze" (Freesound 686480, DarkNightPrincess): high and cute, reads as a small
  child, not a man; its loud "oo" tail runs 0.25 to 0.55 s after the frame (over the burst). Not checked by ear.
- The barber's drop has silence (no "huh"): the song has faded there, which leaves the stunned face alone.
- `BCU-bliss` redrew his face a little smoother than the wide (fewer lines); faint light swirl remnants near his moustache in
  the barber close are visible at full size only.
- The squirm is a face + wriggle; the "hands bulging under the cape" option was dropped (the drawn bumps read as a chest).
- The sneeze face's brows pinch down (V shape): intense, still cute at phone size.

## Rebuild (from `ep02-barber/`)
```
uv run --with numpy python final/v11/gen_hairmap11.py
uv run --with opencv-python-headless --with numpy --with scipy python final/v11/draw/prep.py      # Codex inputs (already done)
uv run --with opencv-python-headless --with numpy python final/v11/faces11.py
cd final/v11/open && uv run --with opencv-python-headless --with numpy --with scipy python build_open_v11.py && cd ../../..
uv run --with opencv-python-headless --with numpy --with scipy --with pillow python final/v11/end/build_end11.py
cd final/v11/B && uv run --with opencv-python-headless --with numpy --with scipy --with pillow python build_B11.py && cd ../../..
uv run --with opencv-python-headless --with numpy python final/build_v11.py
../../../.venv-voice/bin/python final/v11/sound/mix_v11.py
```
