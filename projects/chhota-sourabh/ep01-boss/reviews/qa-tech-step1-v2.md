# Technical QA: ep 01 "Ghar Ka Naya Boss", step 1 v2 (2026-11-27, round 2)

Render: `step1/out/step1-v2.mp4` (board frames on audio A2, pushes, dissolves and two in-shot pose crossfades). Reviewer
did not build it. Judged as step 1: no lip sync, blinks or in-betweens are failed; they are listed for step 2 in section 7.
Evidence frames: `reviews/qa-tech-step1-v2/t<seconds>.jpg`. Every frame was extracted (1447); every cut stepped 6 before
to 12 after; every new or changed frame checked at full size.

## 1. Verdict: FAIL

0 critical, 5 major, 8 minor. No MISMATCH in say-see. The fail comes from 5 majors (more than 3) and one prop
continuity break (the biscuits). Every v1 critical is fixed. Format, black, freeze, flicker, dropout, loudness and
silence checks are clean. The new problems are mostly the new crossfades (two bodies on screen at once) and the
shot 08 push.

## 2. Issues (by time)

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 2.38 | minor | sfx | Glint SFX on the cut to 03, but no glint is drawn (v1 #3, still open). | Step 2: light sweep over the lenses 2.38 to 2.85. |
| 2 | 7.88-8.30 | **major** | transition / sfx sync | Shot 05: the pose change 05a > 05 is a 10-frame crossfade (8.07-8.30). For about 7 frames there are two boys on screen: one seated, one standing, both see-through (`t8.17.jpg`). The chair-slide sound plays at 7.88-8.09 while he is still seated and is over before the standing drawing shows. The picture is about 0.3 s late on its key sound. | Step 1: in `build.py` MOVE["05"], change the pose at 7.86 (SFX onset) and use a hard swap (no crossfade), or a 2-frame swap. Step 2: 3 or 4 slide drawings between 7.88 and 8.09, landing on the sound's end. |
| 3 | 8.7-10.29 | minor | prop | S1-06: the sunglasses seen from behind read as a thin wire, not the chunky frame seen in 03 and 05 (the board notes already say this). They show the correct side now (v1 #5 fixed). | Accept for step 1, or thicken the frame in a paint fix. |
| 4 | 10.29-14.9 | **major** | camera / framing | Shot 08 pushes 1.00 to **1.18** (MOTION-PLAN says 1.04; the gate cap is 1.10). It is the fastest move in the reel (mean frame diff about 6 per frame against 4 to 5 elsewhere). By 14.87 Mummy's bun and the back of her head are cut by the left edge, the side table with its plate and glass is gone (`t14.87.jpg`), and the 941 px source is blown up 1.35x, so it goes soft. This is the "zoomed, why do we need that" kind of move. `check_framing.py` reports "ok (all <= 1.1)" only because it reads `video/compositions/*.html`, not `step1/build.py` (a false pass). | MOVE["08"] = (1.00, 1.06, 0.58, 0.45). If the finger needs a push, do it in step 2 with the finger rising on "zyada" (11.13), not with the camera. Make the gate read `step1/build.py` MOVE values too. |
| 5 | 14.9-17.8 | minor | sfx / step 2 | Phone set-down SFX at 15.52 (measured), but her hand has been resting on the flat phone since the 14.9 cut, so nothing happens on the sound (v1 #9, still open). | Step 2: the hand lowers the phone and it touches at 15.52 (hand-action method, `plates/S1-09-plate.png`). |
| 6 | 16.43-16.67 | minor | transition | 09m > 09n crossfade: two of her arms (one on the phone, one reaching) for about 6 frames (`t16.53.jpg`). The plate and biscuits are also redrawn 1 px apart between the two drawings (they shimmer slightly in the fade). The notes say 09m and 09n are pixel-identical outside the arm; they are not, around the plate and phone. | Step 2 replaces this with in-between arm drawings on the one plate. For step 1, a hard swap at 16.45 reads cleaner than the ghost. |
| 7 | 15.67 > 18.67 | **major** | continuity (prop) | The biscuits change shape across the 09 > 11 cut: flat round dotted crackers in 09m/09n (`t15.67.jpg`) and round brown lumps in 08 and 11 (`t18.67.jpg`). Same plate, same table, 2 s apart, and 09 is the shot that points the eye at them. | Paint 08 and 11 biscuits as the same flat dotted crackers (the plate area only, feathered paste). |
| 8 | 23.87-23.93, 26.07-26.13 | minor | transition | Dissolves 13 > 14 and 14 > 15 lay one body over another for 3 to 4 frames: legs over the shadow, then legs over the boy seen from behind. No face sits over a face, so this is only a ghost. | Acceptable. A 4-frame dissolve would shorten the overlap. |
| 9 | 24.63 / 25.39 | minor | sfx / step 2 | Both cloth rustles (step, retreat) play on one still drawing of S1-14 (foot already lifted). | Step 2: foot out on 24.63, back on 25.39 (GIF method). |
| 10 | 28.23-28.37 | **major** | transition | Dissolve 15 > 16 (6 frames): the boy seen from behind over the wide shot with Mummy and the boy seen from the front, so two boys are visible for about 4 frames (`t28.30.jpg`). This is the same face-over-figure fault v1 #15 fixed at 16 > 17 and 17 > 18. | MOVE["16"] dissolve = 0 (hard cut at 28.28, on the cloth rustle at 28.45). |
| 11 | 37.73 > 37.77 | **major** | continuity (cut) | 17 > 18 is a hard cut from the same angle at almost the same size (18 is now only about 1.15x wider than 17 since the redraw). Mummy jumps from bending to a deep crouch, and the boy from clasped hands to rubbing his head and tugging his hem. It reads as a jump cut, not a cut-in (`t37.73.jpg`, `t37.77.jpg`). It was v1 #16 (minor) and the wider 18 makes it worse. | Step 2: open 18 on her sinking into the crouch during the 2 s pause (37.76-39.8), his hand going up to his head after it. Step 1: start MOVE["18"] at 1.12 to 1.18 so the size change reads as a clear cut-in, or a 6-frame dissolve (no face lands on a face here: check it). |
| 12 | 25.0 | minor | continuity | S1-14 bedroom: the teddy and star blanket are not in the bedroom ref (v1 #12, accepted). | Accept or paint out. |
| 13 | 45.8-47.1 | minor | music | Reunited is audible only from about 44.2 to 46.3. Its fade runs 45.75 to 48.25 (linear in dB), so it is inaudible by about 47.0, before the picture fade (47.05-48.25) even starts. The last hold on the hands is room tone only. | (An audio call; the audio was approved.) If he agrees: music fade = the picture fade (47.05-48.25), so the piano and the picture go out together. |

Not failed (checked at full size): gold eye on his right eye (picture-left when he faces camera, the near eye when he
faces right) in 01, 03, 05a, 05, 08, 11, 16, 16b, 17, 18. Finger and toe counts are right in 01, 05a, 05, 08, 09m, 09n,
11 (her hand above the plate: 5, back of the right hand, thumb on picture-left; his stop palm: 5), 16b (both hands over
the door edge), 17, 18, 19. The phone is in her hands in 06 and 08, face-down on the table in 09 and 11. Sunglasses are
on in 03 and up from 05a to 11. The table is at the sofa's left end in 08 and 11 (v1 critical #7 fixed). Night sides:
13 and 15 show the door leaf on picture-left from inside, 16 shows him by the leaf on picture-right from the corridor,
and in 16, 16b, 17 and 18 he is picture-left and she is picture-right (v1 critical #13 fixed).

## 3. v1 issues: status

| v1 # | Issue | v2 |
|---|---|---|
| 1 | S1-01 scowl | Fixed: proud small smile, a good frame 0 |
| 2 | 02 insert 0.42 s | Fixed: 0.60 s (1.80-2.40) |
| 3 | glint with no glint | Open (step 2), #1 above |
| 4 | chair slide with no cause | Partly: 05a seated start added, but shown as a ghost crossfade 0.3 s after the sound (#2) |
| 5 | 06 lens fronts | Fixed (thin-looking frame, #3) |
| 6 | 07 finger insert | Fixed: cut |
| 7 | 11 crossed geography (critical) | Fixed |
| 8 | 09 lap behind table | Fixed: replaced by the 09m/09n table plate |
| 9 | phone SFX, no event | Open (step 2), #5 |
| 10 | plate slide sound | Fixed: a rim tick at 16.85, after the fingertips reach the rim at 16.67 |
| 11 | comic dissolves 11, 12 | Fixed: hard cuts |
| 12 | teddy in 14 | Open, accepted |
| 13 | 16 side swap (critical) | Fixed |
| 14 | 16 dead 6 s, two speakers | Fixed: 16 (2.1 s, her line) + 16b (3.9 s, his line) |
| 15 | face-over-face 16>17, 17>18 | Fixed (hard cuts); but a new body ghost at 15>16 (#10) |
| 16 | 17>18 bend to crouch | Open and worse (#11) |
| 17 | 18 face cut at the right edge | Fixed: her face ends about x 880, clear of the button column and the margin |
| 18 | word times off by up to 0.5 s | Fixed: every voice onset now within 0.05 s of `timing-A2.json` |
| 19 | chair arms 03 vs 05 | Open, accepted |

## 4. Say-see (voice segments measured on `audio/stems/A2/voice.wav`)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.14-1.70 | Beta, ghar ka dhyan rakhna. | 01 Papa's hand on his head, he smiles up | MATCH (cut to 02 at 1.80, after the line) |
| 2.75-5.78 | Mummy, aaj se is ghar ka boss main hoon! | 03 sunglasses, arms crossed (from 2.40) | MATCH |
| 10.35-14.44 | Mummy, zyada phone nahi dekhna. Aankhein kharab ho jayengi. | 08 two-shot, finger up (cut 10.29, 0.06 s before "Mummy") | MATCH; 4.1 s on one drawing, the finger already up on frame one (step 2), the push is #4 |
| 18.01-19.90 | Pehle khana, phir biscuit! | 11 stop palm, her hand frozen above the plate (cut 17.80) | MATCH |
| 26.56-27.56 | Mummy... | 15 from behind at the door | MATCH |
| 28.94-30.18 | Kya hua boss? | 16 she walks in from the right | MATCH (cut to 16b at 30.41, 0.15 s after "boss?") |
| 30.85-33.86 | Bathroom jaana hai... saath chalo na. | 16b close on him at the door edge | MATCH |
| 34.56-37.51 | Lekin is ghar ke boss toh aap ho na? | 17 she bends, he clasps his hands (cut 34.30) | MATCH |
| 39.82-42.14 | Raat mein aap boss ho. | 18 he rubs his head, she smiles (from 37.76) | MATCH |

No cut lands mid-word. Visual change gaps over 3.5 s, all on a single drawing with only a push: 03 (3.8 s), 08 (4.6 s),
16b (3.9 s), 18 (5.2 s), 19 (5.3 s): see section 7.

## 5. SFX (onsets measured on `audio/stems/A2/sfx.wav`)

| Cue | json | Measured | Picture event | Offset / verdict |
|---|---|---|---|---|
| glint | 2.38 | 2.38 | cut to sunglasses 2.40 | on the cut; nothing glints (#1) |
| chair slide | 7.75 | 7.88-8.09 | ghost crossfade 8.07-8.30 | picture about 0.3 s late, and a ghost (#2) |
| phone set down | 15.45 | 15.52 | hand already on the flat phone | no event (#5) |
| rim tick | 16.85 | 16.85 (peak) | fingertips reach the rim at 16.67 | 0.18 s after the reach lands: OK |
| cloth: step | 24.40 | 24.63 | still (foot lifted) | step 2 (#9) |
| cloth: retreat | 25.35 | 25.39 | same still | step 2 (#9) |
| cloth: Mummy | 28.28 | 28.45 | she is in frame from the 28.28 cut | OK |

Music: Hand Trolley starts at 2.38 (audible about 2.55) on the sunglasses cut. It is one continuous placement through
the 1.41 s trim (no edit at 6.2) and stops hard at 21.88-21.92 on the night cut, in the track's rest. No music at night
until Reunited (in 42.6, audible about 44.2; see #13). The day bed runs 0-21.9, the night bed 21.9-48.25, and there is
no digital silence.

## 6. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264 yuv420p, AAC 48 kHz stereo. Video 48.233 s (1447 fr), audio 48.25 s = `timing-A2.json` total (1 frame short, inside 0.1 s). Pass |
| blackdetect d=0.2 | only 48.00-48.20 (the end of the designed 1.2 s fade). Pass |
| freezedetect n=0.003 d=1.5 | none. Pass |
| flicker_scan | 1447 frames, 0 flash frames. Pass |
| dropout_scan | 1447 frames, 0 suspect. Pass |
| ebur128 | -14.2 LUFS integrated, true peak -1.7 dBTP, LRA 11.3. Pass |
| silencedetect -45 dB 1 s | none. Pass |
| check_framing.py | prints "ok (<= 1.1)" but does not read this build: MOVE["08"] is 1.18 (#4). **False pass** |
| safe_zone_sheet | no text in the reel. No face in a red zone; 16b's door hand and 19's lower arm touch the bottom and right zones, which is fine (the grip itself is clear). 08's end push brings the boy's hip to the right column (fix #4 cures it) |
| Every cut, 6 before to 12 after | hard cuts are single-frame (01>02, 02>03, 03>04, 04>05, 05>06, 06>08, 08>09, 09>11, 11>12, 12>13, 16>16b, 16b>17, 17>18); dissolves at 13>14, 14>15, 15>16, 18>19 plus the pose crossfades in 05 and 09 (#2, #6, #8, #10) |
| QuickTime play-through | a single encode (not a join); all 1447 frames decode in order |

## 7. Step 2: where motion must come (and what will still read dead)

- The action each shot exists for: 05 the slide on 7.88-8.09; 08 the finger rising on "zyada" (11.13), since the 07
  insert is gone and nothing raises it now; 09 the phone lowering to 15.52, then the reach landing at about 16.8; 14 the
  foot out on 24.63 and back on 25.39; 16 Mummy walking in (two poses at least); 18 her sinking into the crouch in the
  2 s pause; 19 the small hand reaching and curling round her fingers from 42.95 (it opens already gripped).
- Lip sync on the measured words (timing-A2 is now right): 03, 08, 11 (boy); 16 (Mummy); 16b (boy); 17 (Mummy); 18 (boy).
  04 needs the brow to rise; 12 the held-in laugh to build (lips press, then shoulders).
- Dead even with lips and blinks: 18 (5.2 s, 2 s of it silent) unless her crouch and his look-away are drawn; 19
  (5.3 s) unless the grip is animated; 08 (4.6 s) without the finger and her phone lowering.

## 8. Good: keep it

- Both v1 criticals are fixed cleanly: the table and boy geography in 11 matches 08, and the night sides in 15, 16, 16b,
  17 and 18 all agree.
- The 16/16b split works: her line on the wide, his plea on the close-up, with the cut 0.15 s after "boss?".
- The word times are now true to the voice (within 0.05 s everywhere), so step 2 lip sync can build on them.
- The music trim is invisible (one continuous Hand Trolley), and the night hard cut sits in the track's rest.
- The comedy hard cuts into 11 and 12 land well; 12's held-in laugh reads at phone size.
- S1-01's smile makes a better frame 0. 18 now keeps Mummy's whole face clear of the UI.
- Loudness, true peak and beds are clean, with no clicks or dropouts.
