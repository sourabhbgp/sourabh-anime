# Reel 14 Darwaza: hook v7c, independent technical QA (reel-qa + continuity-check)

Render: `video/hook/hook-v7c.mp4` (12.20 s, 366 frames). Reviewer: independent (did not build it). First pass on the
picture and sound alone; then read `director/PLAN-hook-v2.md`, `board/frames/` (S0-hall-old, H3, H9),
`sound/hook/CUES.md`, `sound/hook/hook-v2.json`, `video/hook/NOTES.md`; the builder's `reviews/qa-hook-v7c.md` last.
Frame numbers are 0-based reel frames at 30 fps (frame n = n/30 s). Evidence: `reviews/qa-hook-v7c-frames/`.

## 1. Verdict: FAIL

1 critical (a continuity break: the runner and her left slipper change sides between H3 and H9), 3 majors (the H9
reach does not read on a phone; two faces/bodies under Instagram's right-hand buttons), 10 minors. Everything else is
clean: no black, frozen or flash frames, every cut and SFX within a frame, the fall reads as one fall, lip sync works.
The known placeholder (last 1 s dissolve) is noted, not failed.

## 2. Issues (by time)

| # | Time (frames) | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 2.07 to 3.07 (62 to 91) vs 9.20 to 11.20 (276 to 335) | **critical** | continuity (left/right, prop) | H3 (camera behind her, looking at the door) has the runner on HER LEFT (picture left) and her LEFT toe catching its curled corner (H3c). H9 (same direction, behind her, door ahead) has the runner on HER RIGHT (picture right): she lies left of it, her bare LEFT foot is on the side AWAY from the runner, and the lost slipper lies under the curled corner on the far side of the runner, about 400 px from that foot. A slipper cannot cross the runner; the trip side flips. Also the loose slipper is near-white grey while the one on her right foot is dark slate grey-blue (the pair was one colour in H1 to H4). Frames: `H3-runner-on-her-left_f065-f074-f084.png`, `H9-slipper-across-runner_f299.png`, `H9-phone-size_f299.png`. | Redraw H9a (then H9b, H9c as hand edits) on the same H9 plate with her lying on the OTHER side: to the RIGHT of the runner (the runner on picture left of her body, between her and the shoe rack), head toward the door, her bare LEFT foot nearest the curled corner at the lower right, and her grey-blue slipper (the same colour as the one still on her right foot) hooked on that corner right beside the bare foot. This matches H3, F2 (left slipper left on the corner) and the plan's "left foot catches". Do it in the same redraw as #2. (Mirroring H3 instead is worse: it moves the door and shoe rack.) |
| 2 | 9.20 to 11.20 (276 to 335) | major | focus action / framing | The ending's one action, her LEFT hand reaching for the door, is about 60 px wide at 1080 and moves about 25 px; at phone size (360 wide) the hand is a 6 px dot at the left edge and the reach is invisible. The shot reads as "a woman lying in a dark hall", not "reaching for a door nobody opens". Frames: `H9-hand-reach_f276-f299-f335.png`, `H9-phone-size_f299.png`. | In the #1 redraw, stage her bigger and nearer the lens: her head and reaching hand at least about 15 % of the frame width (hand about 150 px at 1080), hand in the centre-left third, the light line under the door above it in frame. Or keep the wide and start H9 on a tighter push (z about 1.6 on her head, hand and the door line, still easing in). |
| 3 | 6.60 to 7.45 (198 to 223) | major | safe zone | H6c: the smallest boy's (blue shirt) FACE sits in the right button column (x about 935 to 1050, y about 1000 to 1120). The builder graded this minor; the rubric makes anything that matters under the UI major, and a face is the eye's target on "bhaag". Frame: `H6-H8-button-zone_f164-f209-f249-f274.png` (panel 2). | Redraw H6c with the two near boys shifted about 140 px left (blue boy's face wholly left of x 920 at the shot's widest framing), ringer and plate unchanged. |
| 4 | 8.20 to 9.20 (246 to 275) | major | safe zone | H8: the red-shirt ringer (the boy who pressed the bell) runs inside the right button column for the whole shot (x about 920 to 1060, y about 880 to 1240), behind the like/comment/share icons. Missed by the builder's QA. Frame: same file, panels 3 and 4. | The boys are cut-outs on the clean plate: shift the trio's whole track about 150 px left (red boy x 900 or less on every frame), or start the pull framed about 150 px further right. No redraw. |
| 5 | 9.57 to 9.73, 10.07 to 10.23 (287 to 294, 302 to 309) | minor | double exposure | The 8-frame H9 hand crossfades show two sets of fingers for about 3 frames (`H9-hand-crossfade_f288-f291-f304.png`). Invisible at phone size today, visible if #2 makes the hand bigger. | With the bigger hand: hard swaps on 291 and 306 (on the slide sound) or a 3-frame blend. |
| 6 | 3.27 to 3.47 (98 to 104) | minor | body pop | F2 to F3: her slippered right foot jumps from under her front (picture left) to behind her next to the bare foot (picture right), about 400 px in one swap. In the 0.95 s fall it reads as part of the collapse; noticed only stepping frames. | Accept, or add one in-between (front knee dropping, foot sliding back) for 3 frames. |
| 7 | 2.70 (81) | minor | costume | H3c's saree is a warmer, more saturated salmon with a different fold texture than H3a/H3b (same garment, visible tone step on the swap). | Colour-match H3c's saree to H3a (hue and saturation on the saree region only). |
| 8 | 4.93 to 5.33, 6.20 to 6.40 (148 to 160, 186 to 193) | minor | flicker | The H6a/H6b laugh bob alternates every 4 frames; the blue boy's hand jumps between his chin and over his mouth each swap (7.5 changes a second), more jitter than laugh. | Keep his hand at the same place in H6b (only the head and shoulders bob), or swap every 6 frames. |
| 9 | 6.60 to 7.47 (198 to 224) | minor | held pose | After the turn the two boys hold one mid-run pose, frozen, for 0.87 s (only the camera pulls). | Accept (under 1.5 s), or add a second pose (a lean or a first step) at about 7.10. |
| 10 | 8.30 to 8.60 (250 to 258, passing pose) | minor | cut-out edge | The blue boy's passing pose has a pale halo around the outline and a small background remnant cut square at his left shoulder (about x 510, y 1030). Tiny on a phone. | Re-cut the passing-pose mask on the dark outline and paint out the remnant. |
| 11 | 7.80 (234) | minor | ghost frame | One 55 % faded arm frame after H7c (a see-through arm over the jamb). | Accept, or cut from H7c straight to the plate. |
| 12 | 1.73 to 1.93 (52 to 58) | minor | physics | The phone slides from her thigh BACK toward her hip, uphill as her hips rise (gravity would take it toward her knees). | Accept (placement physics is nice to have), or slide it forward-down off the knee side of the seat. |
| 13 | 3.07 to 3.66 (92 to 109) | minor | lip | Under "aa rahi hoon!" (2.84 to 3.66) her mouth is a held open drawing per fall drawing (changes every 6 to 10 frames), no syllable flap. Fine for a shout during a fall. | Accept. |
| 14 | 4.00 vs 9.20 | minor | hair | H5 shows her bun loosened with hair spilling on the tile; H9 shows a neat bun with a few strands. | In the #1 redraw, a loosened bun with strands on the tile, as in H5. |
| 15 | 11.20 to 12.20 (336 to 365) | note | placeholder | Dissolve to the H9 plate graded bright (her body fades out, the line under the door still glows). Known placeholder. | Scene 2's real first frame. |

Notes, not issues: H9 is darker and bluer than H1 to H5 (the plan's "later dusk": the orange sky in H8 then a blue
hall reads as time having passed, which the plan wants). Beta's photo at the end of the H1 push (frame 46) touches
y 1500 and x 940 but stays out of the UI zones (H1 face and photo clear). H5's palm is above y 1500 (only the wrist
reaches x 940).

## 3. Say-see

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.15 to 1.12 | (effort grunt, two pants) | H1a to H1c, hope face, lips parted | MATCH |
| 1.14 to 1.55 | "Aa rahi..." | H1c: closed 1.13, open "aa" 1.17 to 1.27, parted "ra" 1.30 to 1.37, open "hi" 1.40 on; visible per syllable at phone size | MATCH |
| 1.55 to 1.88 | "...hoon..." | H2 her hand on the armrest, phone sliding (off face) | MATCH |
| 2.05 to 2.84 | (pants) | H3 feet | MATCH |
| 2.84 to 3.66 | "...aa rahi hoon!" | H3c catch, F1 mouth open calling, F2, F3 gasp | MATCH (minor #13) |
| 4.36 to 4.80 | (winded breath) | H5 her face on the tile, mouth open | MATCH |
| 4.55 to 4.90 | (muffled giggles through the door) | H5 | MATCH (J-cut) |
| 4.95 to 5.27 | (ringer's laugh) | H6a/b, ringer's open laugh | MATCH |
| 5.27 to 7.41 | "Aa rahi hai! Bhaag, bhaag!" | ringer's mouth (closed grin, half, open) changes through the line, closed grin in the gap about 6.20; the boys turn on the first "bhaag" (6.60); finger lifts after the line (7.53) | MATCH |

## 4. SFX on picture (stems `sound/hook/stems/v2/`, onsets measured; mp4 audio = `hook-v2.wav`, correlation 0.9999, offset 0)

| Cue | Sound | Visual event | Offset |
|---|---|---|---|
| doorbell | from 0.00, ding every 1.24 s | H1 frame 0 | 0 |
| creak | 1.55 | cut to H2, hand pushing the armrest (1.567) | 0 |
| phone drop | 1.94 | phone lands on the seat, frame 58 (1.933) | 0 |
| slipper slap | 2.30 | H3b land, frame 69 | 0 |
| catch / rug | 2.74 | H3c toe under the corner, frame 81 (2.70) | +1 frame |
| knee knock | 3.44 to 3.47 | F3 knees and palms down, frame 104 (3.467) | 0 |
| gasp | 3.66 | F3 mouth open | 0 |
| THUD | 4.000 (50 % at 4.002) | hard cut into H5, frame 120 | 0 |
| snap | 4.90 | hard cut to H6, frame 147 | 0 |
| bell stop | ring down 20 dB from 7.51 to 7.53 | H7b finger off, frame 226 (7.533) | under 1 frame |
| chappals | from 8.07 | soft cut into H8 (designed 4-frame lead), boys running | 0 |
| cut into silence | 9.20 | hard cut to H9, frame 276 | 0 |
| hand slide | 9.70 to 9.84 | H9a to H9b crossfade 291 to 298 | 0 |
| crow | 10.3 | off screen (through the walls, written in the plan) | n/a |
| young bell | 11.40 | inside the dissolve | as planned |

No sound without a cause; no click, cut word or splice heard in the levels. Chappals play only under the run (none in
H7). No music.

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 366 frames, 12.20 s = `hook-v2.json` length 12.2.
- blackdetect (d 0.2, pix 0.10): none. freezedetect (n 0.003, d 1.5): none. silencedetect (-45 dB, 1.0 s): none
  (the H9 silence keeps room tone).
- `flicker_scan.py`: 366 frames, 0 flash frames. `dropout_scan.py`: 0 suspect frames.
- ebur128: -13.6 LUFS integrated, true peak -1.7 dBTP, LRA 19 LU (designed loud hook into a quiet end).
- `check_framing.py`: ok (all camera scales at most 1.1). Safe-zone overlay of a frame from every shot: issues #3, #4
  only.
- Every cut stepped from 6 before to 12 after (per-frame difference scan plus strips): cuts at 47, 62, 92, 120, 147,
  224, 244 to 247 (soft), 276, dissolve 336 to 365; no uncovered strip, no pop, no wrong-shot frame. Locked plates hold
  under every drawing swap (H1, H3, H4 backgrounds measured flat across the swaps).
- Not done: a QuickTime play (single render, not a join; all 366 frames decoded and checked).

## 6. Checks asked for in the brief

- **Fall (F1 to F4 plus H5):** reads as one fall on a phone: pitch over the caught toe, knees buckle with hands thrown
  down, the 10-frame hands-and-knees hold, the arms give, hard cut on the thud into the forehead on the tile. Hands
  have five digits in every drawing. Only pop: the right foot in #6.
- **H5 contact:** cut exactly on the thud, forehead on the tile, left palm flat, decaying jolt. Pass.
- **Lip sync "Aa rahi hoon" (1.14 to 1.88):** pass (table above); the ringer's line 5.27 to 7.41: pass.
- **Boys' legs:** two legs and two chappals each on every H6 and H8 frame checked at full size (H6a, b, c; H8 stride
  and passing, frames 250 to 275). The ringer on his toes has two legs, heels out of his chappals. Pass.
- **Continuity:** saree and blouse match across H1 to H9 (minor #7); slippers: see #1; hair: #14; front door shut in
  every shot; switch on the right of the door in H6, H7 and H8, the ringer's left arm from picture left in both H6 and
  H7, the pillar button untouched; phone on the chair seat through the fall; stool (glass, two pill strips, Beta's
  photo) unchanged; light: see the note in section 2. One break: #1.
- **Safe zones:** #3, #4.
- **Loudness:** pass.

## 7. Genuinely good (do not break)

- Frame 0 is her hope face with the bell already ringing; she is moving by 0.40 s.
- The H1 lip sync is clean and readable; "hoon" lands on the hand insert.
- The phone visibly slides and lands on its sound; the three-step walk with the catch on its sound.
- The fall is heavy and human (no airborne dive), and every hit sits on its frame: knee 3.47, thud 4.000 on the cut.
- The snap outside, the laugh, the turn on "bhaag", then the finger lift with the bell dead on the same frame: the
  turn of the hook works.
- The hard cut into silence at 9.20 and the light line under the shut door.
