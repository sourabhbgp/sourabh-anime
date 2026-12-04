# Reel 14 Darwaza: hook video (scene 1), build notes

Built 2026-12-04 by reel 13's method (plates, camera push or pull per shot, whole drawings swapped per frame, ffmpeg
pipe, no HyperFrames). Render: `.venv-parler/bin/python projects/reel14-darwaza/video/hook/build.py <new-name>`
(about 15 s; refuses to overwrite). Stills: `... build.py <name> --frames 0,120,225` (writes `work/`).
`.venv-parler` was a dead symlink after reel 13's close; recreated (numpy, pillow, scipy, opencv-python-headless).

## Files

| File | What |
|---|---|
| `build.py` | the build; every cut is read from `sound/hook/hook-final.json` at each render (thud = hard cut into H5, bell stop = finger lift, H8 = stop + 0.8 s, last 1.0 s = dissolve) and the mix is re-muxed from `hook-final.wav` |
| `mouths.py`, `mouths/` | Codex mouth edits of S1-H1 (closed, aa, oo) and S1-H6 (closed grin, half); only a feathered mouth ellipse is pasted on the approved plate (head locked, aligned on nose and eyes). `oo` not used (read as puckered lipstick lips) |
| `prep_h8.py` | H8: boys cut out of S1-H8 (mask = difference to the aligned S0-porch-old), clean lane plate, bright-afternoon placeholder grade |
| `drawings/` | 941x1672 drawings used; `hd/` = the same upscaled to 1440 wide (Real-ESRGAN, `scripts/upscale_art.sh`) |
| `lip-*.json` | lip-flap states (rebuilt inside build.py at each render) |

## Timing (final audio, 10.71 s, 30 fps)

| Shot | Frames | Seconds | Drawing(s) | Move |
|---|---|---|---|---|
| H1 | 0-50 | 0.00-1.70 | S1-H1 + mouths (closed / plate parted / aa) | push 1.00 to 1.05 on her face |
| H2 | 51-59 | 1.70-2.00 | S1-H2 | small tilt up |
| H3a | 60-77 | 2.00-2.60 | S1-H3, closer on the lifting heel (step 1, 2.10) | push 1.36 to 1.38 |
| H3b | 78-95 | 2.60-3.20 | S1-H3 wider: the toe under the runner (step 2 2.70, catch 2.93) | push 1.06 to 1.08 |
| H4 | 96-119 | 3.20-4.00 | S1-H4 (8 f), S1-H4ab (5), S1-H4b (4), S1-H4bc (4), S1-H4c (3): five whole drawings, faster toward the floor (v5 on) | accelerating follow down-left, 1.00 to 1.045 |
| H5 | 120-146 | 4.00-4.90 | S1-H5 (hard cut ON the thud) | 5-frame decaying jolt, push 1.00 to 1.012 |
| H6 | 147-221 | 4.90-7.40 | S1-H6 + boy A mouths (closed grin / half / plate laugh), moth at the lamp | pull 1.05 to 1.00 |
| H7 | 222-248 | 7.40-8.30 | H7 v002 (pressing) 3 frames, then S1-H7 (lifted) from frame 225 = 7.50 (bell dead 7.51) | push 1.00 to 1.012 |
| H8 | 249-321 | 8.30-10.71 | H8 clean plate + 3 boys, each a 2-drawing run (approved stride + passing pose `run/H8-run-pass.png`, swapped every 3 frames for the smallest, 4 for the others, out of step), receding down the lane, moth; 6-frame soft cut in; dissolve 9.70-10.71 into the afternoon grade | pull 1.55 to 1.00 from the door and lamp, through the dissolve |

**Changed from the plan, my calls:**
- **H1 runs to 1.70 (plan 1.30), H2 is a 0.3 s insert.** The approved take has an effort grunt and two pants
  0.15-1.12; the words "Aa rahi hoon..." are 1.14-1.88 (Whisper and the sound QA agree). At 1.30 the words would have
  played almost entirely over the hand. Now "aa rahi" is on her lips, the cut to the hand lands on "hoon", and the
  phone-drop sound (1.72) lands on the insert. The plan names H2 as the shot to cut if needed. During the pants her
  lips are only parted (lip-flap capped), so she breathes rather than talks.
- **H3's "two cuts, one per footstep"** are two framings of the one approved drawing (closer on the heel for step 1,
  wider for the catch). No new drawing.
- **H8:** the approved drawing has the boys running down the lane (not out of the frame bottom), so they recede toward
  the lane's far end in correct perspective (scale and position toward the vanishing point); since v5 their legs run
  (2-drawing cycle, below), the v4 sine bob is gone (the passing drawing lifts the body itself).
- **Dissolve target:** the H8 clean plate (registered exactly) in a bright-afternoon grade: PLACEHOLDER until scene 2's
  real "years earlier" frame (the lamp still reads lit; the real frame fixes that).

## Round 2 (v5, v6): fluid in-betweens

- **Fall:** two in-between drawings in Studio, `S1-H4ab` (between tip and airborne) and `S1-H4bc` (between airborne and
  hands reaching), added to konte.json cut S1-H4 in fall order; drawn with `codex_image.py --board`
  (`board/jobs-hook-inbetweens.json`). Set held exactly (top-third difference 0.1 %). Status: to review in Studio.
- **Boys' run:** a mirrored stride from this side-back view has the same silhouette as the approved one (the first
  edit, `run/H8-run-b.png`, came back near identical), so pose B is the run's PASSING pose (one foot under the hips,
  the other tucked up behind). Stride and passing alternating is the 2-drawing run cycle. Pose B is a Codex edit of
  S1-H8, aligned to it; the boys are cut out by difference to the clean plate (largest part only: the edit also
  regenerated a patch of the gate). Masks cut on the dark outline (v6; v5 had a faint road-colour halo).

## v7 (plan v2, `director/PLAN-hook-v2.md`, audio `sound/hook/hook-v2.wav`, 12.2 s)

`build.py` is now the v7 build (v1 to v6 in git history): it reads `hook-v2.json`, copies any board frame newer than
its `src7/` copy (late hand fixes land by name) and upscales it to `src7/<name>-hd.png`. Mouths: `mouths_v7.py`
(H1c closed/parted; the ringer's closed grin/half pasted on H6a, b and c, where he is pixel-identical).
Own QA: `qa_v7.py <mp4> <outdir>` (frames, cut strips, motion scan); report `reviews/qa-hook-v7c.md`.
Render: `hook-v7c.mp4` (the drafts before it were deleted: see the report for what each fixed).

| Shot | Frames | Drawings | Move |
|---|---|---|---|
| H1 | 0-46 | H1a 0, H1b 12, H1c 27 (lip sync from 1.13; parted for the pants) | push 1.00-1.05, anchored right (keeps Beta's photo out of the buttons) |
| H2 | 47-61 | H2a to 51; then S1-H2-nophone + the phone cut-out (flat from H2a, tipping, then on its edge from S1-H2), gravity, lands f58 on 1.93, 3 px settle f59 | z 1.08-1.10, fy 0.51-0.525 |
| H3 | 62-91 | H3a 62, H3b 69 (slap), H3c 81 (catch) | push 1.00-1.03 |
| H4 | 92-119 | F1 92, F2 98, F3 104 (10 f hold, knee knock), F4 114 | follow down-left, accelerating |
| H5 | 120-146 | S1-H5, hard cut on the thud | base 1.03, decaying jolt |
| H6 | 147-223 | H6a; H6b every other 4 frames in the laugh peaks (148-160, 186-193); H6c from 198 | pull 1.05-1.00 |
| H7 | 224-245 | H7a 224, H7b 226 (bell stop), 230 a blend smear of H7b/H7c, H7c 231-233, 234 half faded, plate 235 | 1.00-1.01 |
| H8 | 246-275 | H8-clean + boys cut from S1-H8-stride/pass with the drawer's labelled masks, receding; soft cut 244-247 | pull 1.12-1.06 |
| H9 | 276-365 | H9a, H9b 291, H9c 306 (8-frame crossfades); dissolve 336-365 to S1-H9-plate graded bright (PLACEHOLDER) | push 1.00-1.02 linear |

## v8 (FIX-HOOK-V8-BUILD-BRIEF.md + the independent QA on v7c): ON HOLD 2026-12-04

**Status: on hold.** Sourabh may cut the hook shorter (the fall by about 2 to 3 s). Do not render until the new cut
is decided. One interim draft exists, `hook-v8a.mp4` (11.60 s, 348 frames), built with the OLD drawings only (none
of the v8 drawings had landed). It is not the deliverable (`hook-v8.mp4` is not rendered yet). Delete v8a once v8 exists.

**Sound** (`sound/hook/mix_hook_v8.py` > `hook-v8.wav` / `hook-v8.json` / `stems/v8/`; v2 files untouched), -13.5 LUFS,
peak -1.9 dBFS:
- Boy's words (Whisper): "Aa rahi hai" 5.22-6.16, "Bhaag" 6.32-6.88, "bhaag" 7.02-7.42 (take and timing unchanged).
- Bell STOPS DEAD at 6.33 (first "Bhaag", frame 190); the button click on it. The ding at 6.20 never gets its dong.
- The boys' giggle runs on to the run and recedes with it (it used to end at the old 7.51 stop).
- H9 is no longer silent: her faint, shallow breaths (her own take's pants, 2 semitones down, dark, about -25 vs
  speech) at 8.80, 10.02, 11.10; a slow wall clock from 8.74, every 1.00 s (Freesound 666582, Greaseball, CC0, new
  in `src/`; one contiguous slice, each tick evened to +-1 dB, never looped); the far crow at 10.40; room tone +2 dB.
  A second, softer hand slide on the H9b > H9c swap.
- No young bell, no dissolve, no tail: picture and sound fade out together 11.20-11.60.
- If the fall is shortened, every time after it moves: edit the `T` dict (thud, breath, giggle_muff, snap, and all
  later keys are absolute reel times; the voice lines are asserted against `hook-final.json`, so a shift of the
  mummy's part 2 or the boy's line needs that assert changed too).

**Picture** (`build.py`, now the v8 build; v7 is in git history):

| Shot | Frames | v8 |
|---|---|---|
| H1 | 0-46 | H1a0 0 (her eyes on Beta's photo), H1a 12, H1b 20, H1c 27, once S1-H1a0 lands; until then as v7 |
| H3 | 62-91 | H3c replaced by `S1-H3c-cm` (saree colour-matched to H3a, saree pixels only: `saree_match.py`, re-run by the build when H3c changes; QA #7) |
| H4 | 92-119 | F1 92, F12 95, F2 98, F23 101, F3 104 (knee, held), F34 111, F4 114; each in-between used only once it is in board/frames |
| H6 | 147-187 | laugh drawings swap every 6 frames (QA #8); with S1-H6r1/r2 the laugh windows cycle r1 > b > r2 > a, and his open-mouth word frames use r1/r2 |
| H7 | 188-210 | H7a press 188, H7b lift ON the bell stop 190, smear 194, H7c 195-197, empty switch from 198 (no faded arm frame, QA #11) |
| H6C | 211-225 | the turn on the second "bhaag"; S1-H6c2 replaces H6c when it lands (needs the ringer's mouth pastes: add it to `mouths_v7.py` targets; the build warns) |
| H8 | 226-255 | 4-frame soft cut from H6c; the trio's track shifted 150 output px left (`BOY_DX`; red boy measured at about x 840-860 on the frames checked, QA #4) |
| H9 | 256-347 | floor-level face shot `S1-H9f-plate`/`H9fa`/`H9fb`/`H9fc` once all three land (camera z 1.06 > 1.10 centred: PLACEHOLDER, set it from the drawing); fallback = old H9 at z 1.50 > 1.56. Hand swaps at 271 and 286 with a 3-frame mix (QA #5). Fade to black 336-347 (no dissolve) |

- **H6c, QA #3 / brief item 6:** cannot be fixed by framing. The blue boy's face is at source x up to about 1400 of
  1440, so in any crop that stays inside the drawing it sits at about 85 % of the width or more (x about 970 at
  1080); framing cannot move it left of 920. It needs the S1-H6c2 redraw.
- Own QA on v8a (`qa_v8.py`, cuts 47, 62, 92, 120, 147, 188, 211, 226, 256, 336): no unexpected pops (largest step
  outside cuts = the H5 jolt, 5 px); only identical frames are 93-94 (F1 hold) and 347 (black). Cut strips:
  `work/qa-v8a/`. Not yet done: a frame-by-frame look at the strips, the safe-zone overlay, the full reel-qa pass.

## Short rough r1 (ROUGH-HOOK-SHORT-BRIEF.md + Sourabh's update, 2026-12-04)

`hook-short-r1.mp4`, 3.80 s / 114 frames (`build_short.py`; mix `sound/hook/mix_hook_short.py` > `hook-short-r1.wav/.json`, -13.3 LUFS, TP -1.9).
- Timeline (frames): H1b 0 (ding on 0), H1c 5-16 (one "aa rahi hoon!" from 0.20, part 2 of hac-panting, runs over the feet) | H3a 17, H3b 24 (slap), H3c 31 (catch) | fall F1 38, F12 42, F2 45, frame 46 smeared down along the accelerating follow | H5 ON the thud at 47 (1.567; thud 50 % point +2.7 ms in the MP4) | frame 113 black, every sound dead on it.
- H5 (Sourabh's update): jolt 20 px dy + 3 % z, decaying x0.55 over 6 frames; then an eased pull-out z 1.18 > 1.00 from tight on the forehead, still moving on frame 112.
- Thud: v8's layers + a low body-weight knock (72 > 46 Hz, 0.15 s) + a short dull crack (700-3200 Hz, 25 ms), driven into the limiter: same peak as v8, +0.4 dB low end, about 3 dB more above the bed around it. Bell muffled (her ears) from the thud and still ringing to the black (the 3.72 ding is cut dead). Winded breaths 2.02, 2.86; muffled giggle through the door 2.70 rising to the end.
- Cut: H1a, H2 (phone), F23, F3 hold, F34, F4, the knee knock, H6 to H9, the boys, the fade. No music.
- Still soft: the drawings never show her head going down; F2 has her kneeling with the head up, so the "head into the floor" is carried by the smear, the cut, the jolt and the sound. F1 and F12 are nearly the same drawing (38-44 reads as one pose for 7 frames). A drawn head-drop frame (face a hand above the tile, motion-stretched) between F2 and H5 would make it hit harder.
- Minor: on H1c the mouth stays one open drawing for frames 7-14 (the lip flap reads "aa rahi" as one open vowel).
- QA strips: `work/qa-short-r1/` (h1-0-17, fall-cut-36-59, end-104-113). No frozen or black frames except 113; frame steps only on the swaps, the fall and the jolt.
