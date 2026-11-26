# Technical QA: ep 01 "Ghar Ka Naya Boss", step 1 v1 (2026-11-27)

Render: `step1/out/step1-v1.mp4` (19 board frames on audio A, pushes and dissolves only). Reviewer did not build it.
Step 1 is judged as step 1: no lip sync, blinks or in-betweens are failed here; they are listed for step 2 at the end.
Evidence frames: `reviews/qa-tech-step1-v1/t<seconds>.jpg`.

## 1. Verdict: FAIL

2 critical (both left/right continuity breaks), 7 major, 10 minor. No MISMATCH in say-see. Audio, format, loudness,
black, freeze, flicker and dropout checks are all clean; the fails are in the picture.

## 2. Issues (by time)

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0:00-1:98 | minor | expression | S1-01: while Papa pats him lovingly the boy scowls (brows knit down, flat frown). Frame 0 = the preview, reads grumpy, not cute. | Soften brows to neutral-up, small proud closed smile (face edit only, head locked). |
| 2 | 1.98-2.40 | minor | timing | S1-02 feet insert is 0.42 s: too short to read the dangling feet gag. Papa's line ends 1.73 (measured). | Move cut 01>02 to 1.80 (0.60 s insert). 03 still starts 2.40, before "Mummy" at 2.75. |
| 3 | 2.38 | minor | sfx | Glint SFX on the cut to the sunglasses, but nothing glints. | Step 2: light sweep across the lenses 2.38-2.85. |
| 4 | 7.60-9.40 | major | sfx/picture | Chair-slide SFX at 8.18 (measured onset; the json cue says 8.05) plays on S1-05 where he is already standing in front of the chair. Sound with no visible cause. `t8.5.jpg` | Step 2: start 05 with him on the seat edge and slide him down landing at 8.18-8.50, or drop the SFX. |
| 5 | 9.40-10.60 | minor | continuity | S1-06: glasses on his head show their lens fronts to a camera behind him (should show the back of the frame). | Paint fix on S1-06 or crop the glasses out. |
| 6 | 10.60-11.70 | **major** | hands/gesture | S1-07 finger insert: back of the right hand to camera, one finger up, thumb curled over three knuckles. At phone size this silhouette reads as the rude middle-finger gesture (the board notes already called it close). It also repeats the gesture S1-08 shows 1.1 s later, and Mummy behind is headless at the right edge. This is the "zoomed one finger, why do we need that" Sourabh caught. `t11.2.jpg` | Cut S1-07. Give its 1.1 s to S1-06 (OTS 9.40-11.70, 2.3 s with a slow push) so S1-08 opens with the finger already up as the line starts at 11.76. If an insert must stay, palm side to camera, finger wagging, her face in frame. |
| 7 | 11.70-16.31 / 19.21-21.81 | **critical** | continuity (geography) | S1-08: side table at the LEFT end of the sofa, Mummy right of it, the boy right of Mummy. S1-11 (same wall: arch left, painting, window right): table under the window in front of the sofa and the boy LEFT of the table, i.e. on the far side of it from where he stood. Table and boy both jump. `t15.0.jpg` vs `t20.5.jpg` | Redraw S1-11 from the S1-08 layout: table at the sofa's left end with plate, glass and face-down phone, Mummy's hand reaching from picture-right of it, boy standing right of her (or a reverse angle that keeps him on her far side). |
| 8 | 16.31-17.81 | minor | continuity | S1-09: her lap sits right behind the table (table in front of her); in 08 and 10 the table is beside her right hip. | Accept for the board, or re-crop 09 so her lap is off frame right as in 10. |
| 9 | 16.93 | minor | sfx/step 2 | Phone set-down SFX lands 0.62 s into S1-09 where the phone is already flat under her hand. | Step 2: animate the phone lowering, touching at 16.93. |
| 10 | 18.34 | **major** | sfx/picture | "Biscuit plate slide" SFX (measured 18.34-18.83) while her hand reaches toward the biscuits; the plate never moves, and in 11 her hand is frozen above it. Wrong sound for the action. `t18.5.jpg` | Replace with a soft fingertip tick on the steel rim timed to a step 2 touch, or delete it (the reach is silent). |
| 11 | 19.13-19.29, 21.71-21.91 | minor | transitions | The two comic beats (reach > "Pehle khana", line > Mummy's held smile) use 5 and 6 frame dissolves; boy's face ghosts over Mummy's close-up at 21.8. Comedy wants clean hard cuts. | MOVE["11"] and MOVE["12"] dissolve = 0. |
| 12 | 25.31-27.51 | minor | continuity | S1-14 bedroom behind the feet has a teddy and star blanket not in the bedroom ref (board notes know). | Accept or paint out. |
| 13 | 27.51 > 29.69 | **critical** | continuity (left/right) | S1-15 from inside: door leaf on picture-LEFT, he grips its free edge, so from the corridor he must stand by the door leaf on picture-RIGHT. S1-16 from the corridor: the door leaf is on the right but he peeks from the LEFT jamb. He swaps sides of the doorway across the cut. `t28.6.jpg` vs `t32.7.jpg` | Mirror the boy's position in S1-16 (him by the door leaf on the right, Mummy entering from the right toward him), or redraw 15 with him at the right jamb. Then 17 and 18 (him picture-left, her picture-right) need the same check. |
| 14 | 29.69-35.71 | **major** | dead still / sync | S1-16 is one drawing for 6.02 s carrying both "Kya hua boss?" (30.35-31.49) and "Bathroom jaana hai... saath chalo na" (32.26-35.28): 4.9 s of speech from two speakers, both mouths closed, Mummy frozen mid-stride. Over the 4 s per panel limit even with lip sync. `t32.7.jpg` | Split: 16a 29.69-31.9 (she walks in from the right, her line), 16b 31.9-35.71 a closer shot of him at the jamb for his line (a crop of 16 only if it holds at size). |
| 15 | 35.62-35.81, 39.07-39.27 | **major** | transitions | Dissolves 16>17 (6 fr) and 17>18 (6 fr) are face over face: two Mummy heads and two boys overlap for about 4 frames. `t35.71.jpg`, `t39.17.jpg` | Hard cuts on both (MOVE["17"], MOVE["18"] dissolve = 0); keep soft dissolves only where no face sits over a face. |
| 16 | 35.71 > 39.17 | minor | continuity | Mummy goes from bending standing (17) to a deep crouch (18) across the cut during a 2 s silent pause; reads as a jump. | Step 2: let her sink into the crouch at the head of 18, or redraw 17 already crouching. |
| 17 | 39.17-44.36 | **major** | framing/safe zone | S1-18: Mummy's face, the soft smile the ending needs, is cut by the right frame edge (about x 780-1080, chin near y 920): inside the 60 px side margin and touching Instagram's right button column. The push focus x 0.45 pushes her further out. `t41.8.jpg` | Set MOVE["18"] focus x to about 0.60 with zoom 1.00>1.02; if still cut, redraw/outpaint S1-18 wider on the right. |
| 18 | 44.36 | **major** | data (step 2 blocker) | `audio/timing-A.json` word times disagree with the voice stem by up to 0.5 s: "Pehle" 19.08 vs measured 19.42; "biscuit" ends 21.93 vs 21.45; "kya" 30.13 vs 30.35; "Mummy..." 28.23 vs 27.97; "raat" 41.04 vs 41.22; "Mummy," 2.62 vs 2.75. Beat start/end are within 0.06 s; the words are not. Lip sync built on them will flap off the voice. | Re-align words against `audio/stems/A/voice.wav` (forced alignment or onset detection) before step 2; regenerate the words in timing-A.json. |
| 19 | 3.0, 6.9, 37.4 | minor | continuity | S1-03 vs S1-05 chair: big S-scroll arms vs short flat scroll arms (same crest). | Accept (different angle) or match arms in 05. |

Not failed (checked): gold eye on his RIGHT (picture-left) in 01, 05, 08, 11, 16, 17, 18; sunglasses on in 03 only, up from 05 to 11; phone in hand 04/06/08, face-down on the table 09-11; day warm, night blue with warm spill; finger and toe counts in every shot; S1-19 has 5 + 5 digits and he holds her index + middle as planned.

## 3. Say-see (measured voice onsets from `audio/stems/A/voice.wav`)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0.14-1.73 | Beta, ghar ka dhyan rakhna. | 01 Papa's hand on his head (Papa off screen) | MATCH (boy's scowl: issue 1) |
| 2.75-5.80 | Mummy, aaj se is ghar ka boss main hoon! | 03 sunglasses, arms crossed, cut at 2.40 | MATCH (mouth open through the 2.86-3.36 gap: step 2) |
| 11.76-15.86 | Mummy, zyada phone nahi dekhna. Aankhein kharab ho jayengi. | 08 two-shot, finger up | MATCH (starts 0.06 s before the 07>08 dissolve ends; 4.1 s on one panel, at the limit) |
| 19.42-21.45 | Pehle khana, phir biscuit! | 11 palm out, her hand frozen (cut 19.21) | MATCH (cut 0.21 s before "Pehle", line ends 0.36 s before cut to 12) |
| 27.97-28.99 | Mummy... | 15 from behind, leaning out | MATCH |
| 30.35-31.49 | Kya hua boss? | 16 she walks in smiling | MATCH (mouth closed: step 2) |
| 32.26-35.28 | Bathroom jaana hai... saath chalo na. | 16 same still | MATCH but dead (issue 14) |
| 35.97-38.94 | Lekin is ghar ke boss toh aap ho na? | 17 she bends, teasing | MATCH (cut 0.26 s before) |
| 41.22-43.58 | Raat mein aap boss ho. | 18 he looks away rubbing his head, she smiles | MATCH (her face cut off: issue 17) |

No cut lands mid-word. Silent stretches: 5.80-11.76 (04, 05, 06, 07: a visual change every 1.1-1.8 s, fine), 38.94-41.22 (designed 2 s pause on 18).

## 4. SFX (measured onsets from `audio/stems/A/sfx.wav`)

| Cue | Measured | Visual event | Offset / verdict |
|---|---|---|---|
| glint | 2.38 | cut to sunglasses at 2.40 | 0.02 s, no glint drawn (minor, 3) |
| chair slide | 8.18 | none: already standing | no cause (major, 4) |
| phone down | 16.93 | phone already down at 16.31 | no event (minor, 9) |
| plate slide | 18.34 | reach, plate still | wrong action (major, 10) |
| cloth: step | 26.02 | foot lifted (still) | step 2 must move the foot here |
| cloth: retreat | 26.79 | same still | step 2 must retreat here |
| cloth: Mummy | 29.84 | she is mid-stride from the 29.69 cut | OK; step 2 walk-in |

Music: Hand Trolley in at 2.38 on the sunglasses cut, hard stop 23.31 on the night hard cut (designed); night has no music; Reunited in 44.0 (0.35 s before the hands), swell 45.0-46.5, fades with the picture to 49.66. Day bed 0-23.3, night bed 23.3-49.7, no digital silence anywhere.

## 5. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264 yuv420p, AAC 48 kHz stereo; video 49.633 s (1489 fr), audio 49.66 s = timing total. Pass |
| blackdetect | only 49.13-49.60 (end of the designed 2.5 s fade). Pass |
| freezedetect n=0.003 d=1.5 | none (every shot pushes). Pass |
| flicker_scan | 0 flash frames / 1489. Pass |
| dropout_scan | 0 suspect frames. Pass |
| ebur128 | -14.2 LUFS, TP -1.7 dBTP, LRA 11.1. Pass |
| silencedetect -45 dB 1 s | none. Pass |
| check_framing.py | not applicable (reads video/compositions HTML; this build is python). Max push in build.py is 1.06 (cap 1.10). Pass |
| safe_zone_sheet | no text in the reel; only issue 17 (Mummy's face at the right edge in 18) |
| QuickTime play-through | single encode (not a join); 1489 frames decode continuously |

## 6. Step 2: where motion must come (and what reads dead even with it)

- Must animate the action the shot exists for: 05 slide off the chair (8.18), 09 phone lowering (16.93), 10 reach that stops, 14 step forward 26.02 and back 26.79, 16 Mummy walking in, 19 the small hand reaching and curling round two fingers (44.4-45.2), then the walk-off.
- Lip sync (on re-aligned words, issue 18): 03, 08, 11 (boy), 16 (both), 17 (Mummy), 18 (boy). 04 needs the brow to rise (it is drawn already raised).
- Dead even with lips and blinks: 16 at 6.0 s (split it, issue 14); 19 if the grip is not animated (it opens already gripped); 18 at 5.2 s needs her smile to grow under his line.

## 7. Good, keep it

- Audio: measured cuts sit cleanly between words; music in on the sunglasses cut and the hard music stop on the night cut work.
- Hard cuts at 02 and 13 are right. Night palette (blue corridor, warm spill) is consistent across 13-19.
- S1-19 hand anatomy is correct (5 + 5, two fingers held, sleeve and bangle right).
- Gold-eye side is right in every shot.
- Loudness and true peak on target; no clicks or dropouts.
