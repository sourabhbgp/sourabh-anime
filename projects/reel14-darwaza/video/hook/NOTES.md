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
