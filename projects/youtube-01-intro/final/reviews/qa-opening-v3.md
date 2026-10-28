# QA: opening-v3.mp4 (A) and opening-v3-music.mp4 (B), YouTube intro opening, 16:9

Reviewer: independent QA agent, 2026-10-28. Renders `final/render/opening-v3.mp4` and `opening-v3-music.mp4`
(44.067 s each), timeline `render/opening-v3-work/timeline.json`, mix stems `opening-v3-work/mix-raw*.wav`, earshot
sheets read, board `board-opening/cuts.json` + `CHANGES.md` (locked S1-00 to S1-03b), v2 report for the carry-over.
16:9 YouTube: no Instagram safe zones, no check_framing. Temporary hero voice (Chinku) not judged; no lip flap is known.
Evidence frames: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/127b58ce-6c3e-45c8-aac8-d1cb531e4cd1/scratchpad/qa3/`
(called `QA3/` below).

## 1. Verdict

**FAIL.** Four continuity breaks (critical by the rubric): the desk chair is **empty** through the door in S1-02i
and the old self sits in it one cut later; the frozen old self changes pose and chair between S1-02ib, S1-02jb and
S1-03; the frozen ladle hangs at a different height after S1-01g; Mummy's pot is a different pot on a different
burner than in the hook. Plus 4 majors.
The tech is clean: no black, frozen, flash or dropout frames; -14.3 / -14.4 LUFS; -1.4 / -1.3 dBTP.

**Watchability: 7/10** (v2: 6.5). Clear progress: the frozen world is one neutral light grey, the old self's tee
is one tone in every shot, the hero is in colour in every shot, the talking shots now live (blink, head scratch
poses, a real small wave), the reveal plate has a light hallway behind it and a slow pull back, and the frozen
ladle is now one object (long ladle, hole in the handle, frozen drops) in every cut. It loses points on two walk
shots that glide in one pose while footsteps play, the empty chair, the face-over-face dissolve into the wide, and
the gold eye's sunburst.

Counts: 4 critical (all continuity, all fixable by repainting one plate each), 4 major, 8 minor.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 6.83 to 25.27 (S1-01g vs S1-02d, S1-02l, S1-02e) | **critical** (continuity) | ladle height | Same ladle now (hole in handle, same tilt, drops), but S1-01g freezes the bowl just above the mat edge, about 6 to 8 in off the tiles (her foot for scale). In S1-02d, S1-02l and S1-02e the bowl hangs at about 1 to 1.5 ft, beside her shin. Brief: about 2 ft. The drop column also changes (6 drops to the floor in S1-01g, 3 small drops at the bowl later). Frames `QA3/full/f9.8.png` vs `f13.0.png`, `f15.5.png`. | Freeze S1-01g earlier on the fall path (bowl at about knee height, upper third of frame, so the mat edge and her foot are well below it) and keep the drop column; then match S1-02d/l/e to that height and the same 5 to 6 drops. One height everywhere. |
| 2 | 14.07 to 25.27 (S1-02l, S1-02e, S1-02g) vs hook | **critical** (continuity) | Mummy's pot | Hook: a tall steel stock pot with side handles on the black 4-burner hob. S1-02l and S1-02e: a shallow pan on a **single small burner beside the sink**, and the 4-burner hob on the left is empty. The S1-02g reflection shows a third pot (deep saucepan on a stand). Her open hand now matches across l, e and the reflection (v2 #4b fixed). | Repaint the l/e plate: the hook's tall pot on the left hob, her open hand above it (move her or the hob, one fix). Repaint the reflection pot to the same tall pot. |
| 3 | 17.07 to 19.77 (S1-02e) | major | everything moves / footstep cause | The legs hold **one stride pose** for the whole shot (24 samples identical, `QA3/legs_e.png`); the camera pan carries him. The footstep at 17.667 plays with his **feet off screen** (frame cut at the shins). Build comment says "one step on the visible front foot", but no foot is visible. v2 #6 still open. | Two stride poses swapped on the step (as S1-02c's landing pose is planned), or drop the 17.667 step and let the room carry it. If kept, reframe so one foot lands on screen. |
| 4 | 25.27 to 27.67 (S1-02i) | **critical** (continuity) | who is where | Through the bedroom door the desk, lit monitor and office chair are **empty** (`QA3/door_i.png`, frame 26.5). Next cut S1-02ib shows the old self frozen in that chair with headphones. Same break as v2 #2, moved one shot earlier (ib is now fixed). | Paint the frozen old self (back, curly hair, headphones, grey tee, striped track pants) into the chair through the door, matching S1-02ib, or reframe so the gap shows the shelf only. |
| 5 | 25.27 to 27.67 (S1-02i) | major | footsteps / everything moves | **Regression vs v2:** the hallway walk holds one pose (left heel up, sole to camera) the whole shot (`QA3/li_all.png`, 26.0 to 27.35), while three steps play (25.717, 26.517, 27.317). The first step also lands inside the 18-frame luma wipe. | Restore the alternating stride poses swapped on each step (v2 had them). Move the first step after the wipe ends (25.87) or drop it. |
| 5b | 27.67 to 44.07 (S1-02ib, S1-02jb, S1-03, S1-03b) | **critical** (continuity) | frozen old self's pose | Time is frozen, but he changes pose: in S1-02ib (seen from the hallway) his head faces the monitor, back of head to us, hands on the keyboard, mesh chair with armrests. In S1-02jb and S1-03b his head is turned over his shoulder, mouth open shouting, one arm laid along the desk, black high-back chair. In S1-03 head turned and shouting but both hands on the keyboard, legs in striped track pants, mesh chair with wheels. Side by side: `QA3/oldself.png` (28.8, 35.0, 38.0, 42.0). | Lock one frozen pose (the jb shout, head turned, as the reveal's gag) and one chair (jb's black high back). Repaint the small ib figure to that pose (head turned, face partly seen in profile from the door) and S1-03's figure and chair to match. |
| 6 | 23.27 to 25.27 (S1-02g) | major (hero rule) | no glow | The gold iris still has yellow radial rays on its left side and a large soft white bloom at the top (`QA3/g_iris.png`). Rule: no glow or halo on the hero; one glint only. Reflection itself is right: grey, sad, no tears, hand over the pot. | Keep the gold ring and one small specular glint; remove the rays and the bloom. Optional: a dark pupil hint under the reflection so it reads as an eye, not a picture in a ring. |
| 7 | 33.67 to 34.2 (S1-02j to S1-02jb) | major | cut join | The reveal is a tight face with a slow pull back (about 15 percent over 3.4 s, measured between pupils), then a 16-frame dissolve to the wide. In the middle of the dissolve his big face sits on top of the old self's shouting face (double exposure, `QA3/jjb_ghost.png`, 33.9). v2 #8: background and grey level fixed, the face-over-face dissolve is not. | Make the pull back one continuous move ending on the jb framing (start tight inside a high-res jb plate), no dissolve. If a dissolve must stay: 6 frames, timed when his face in j has moved off the old self's face area, or a short luma wipe from the left. |
| 8 | 10.07 to 10.53 (S1-02c) | minor | SFX on picture | The 10.367 step plays while the foot is already planted from frame one, inside the dissolve. v2 #11 open. Sole is now foot-shaped (fixed). | Open on the foot 2 to 3 frames above the tile after the dissolve and land it on the step, or move the step after the dissolve. |
| 9 | 19.77 to 23.27 (S1-02f) | minor | pasted edge | The hero's soft navy shoulder has a hard edge with a light grey jagged fringe and a smeared stroke where it meets Mummy's shoulder (`QA3/f_edge.png`, x 520 to 760, y 740 to 900 of the frame). Hair, ear and collar are now in colour (v2 #5 fixed). | Clean the matte on the shoulder edge (feather 2 to 3 px into the blur), paint out the smear. |
| 10 | 27.5 to 36.5 (A only) | minor | sound | In A, after the last hallway step there are 9 s of near silence (bed about -55 dBFS raw, under -45 dB everywhere) across S1-02ib, the reveal and the wide. On phones this is dead air at the most important picture. | Pick B, or in A lift the frozen air bed 6 to 8 dB for that stretch. |
| 11 | 29.67 to 33.67 (S1-02j) | minor | hair breeze | The hair frames (10 fps) move the bangs over the gold eye and the brow line by small varying amounts frame to frame (`QA3/hair_top.png`); at 1:1 this reads as a light boil rather than one direction of breeze. Background is stable (difference map shows only zoom edges). | Check at speed; if it boils, keep the ear-side strands moving and hold the bangs over the eye still, or ease the hair frames with one fixed direction (hair-wind skill). |
| 12 | 29.67 to 33.67 (S1-02j) | minor | acting | Head tilt, eyes sliding sideways, half smile: still leans a little smug for "strong, honest, never cocky". | Level the head a few degrees and soften the mouth corner. |
| 13 | 36.17 to 40.47 (S1-03) | minor (board) | staging | He scratches with his **left** hand (picture-right), right hand in the pocket; board says right hand. He waves with the right hand in S1-03b. v2 #10 open. | Mirror the arms in S1-03, or accept and update the board (Sourabh's call). |
| 14 | 33.67 to 40.47 (jb to S1-03) | minor | continuity (place) | He is in the doorway in S1-02jb and in the middle of the room on the rug in S1-03, joined by a dissolve, with no step. | Accept as a time cut, or show one step in. |
| 15 | 36.5 to 43.0 | minor (known) | lip flap | Mouth closed under both lines. | Add with the final voice. |

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.0 to 2.7 | MUMMY: Beta! Aaj kheer banaun ya gajar ka... | Mummy small at the stove, wide (approved hook) | MATCH |
| 2.7 to 4.99 | OLDBOY (off): Kya hai yaar Mummy! Subah se dimaag kha rahi ho! | Her hand at the pot, the ladle (approved hook) | MATCH |
| 36.5 to 39.5 | SOURABH: Haan... yeh main hi hoon. | S1-03, he is on screen, hand in hair, eyes down, blink | MATCH (no lip flap, #15) |
| 40.6 to 43.0 | SOURABH: Chehra naya hai, banda wahi. | S1-03b, eyes to camera, small wave (2 to 3 poses) | MATCH |

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Fall whoosh | 6.8 to 7.57 | Ladle drops into the floor shot | on |
| Dead stop | 7.567 | Ladle stops by itself, colour drains | 0 frames, no tap, no word |
| Footstep | 10.367 | Foot already planted, inside dissolve | no landing (#8) |
| Footstep | 17.667 | Feet off screen, one pose | no cause (#3) |
| Shimmer | about 23.3 to 24.6 | Gold eye | on |
| Footsteps x3 | 25.717, 26.517, 27.317 | One pose, legs never swap; first inside the wipe | no visible step (#5) |
| Music (B only) | from about 29.6 | Face reveal | on, designed |

## 5. Scripted results

- ffprobe (both): H.264 1920x1080, 30 fps, 1322 frames; AAC 48 kHz stereo; 44.067 s = timeline sum.
- blackdetect (d 0.2, pix_th 0.10): none. freezedetect (n 0.003, d 1.0): none (both).
- flicker_scan: 1322 frames, 0 flash. dropout_scan: 1322 frames, 0 suspects.
- ebur128: A -14.3 LUFS, -1.4 dBTP, LRA 17.5 LU. B -14.4 LUFS, -1.3 dBTP, LRA 18.5 LU.
- silencedetect (-45 dB, 0.5 s), A: 4.99 to 6.89 (inside the approved hook), then 7.57 to 23.65 broken only by the
  steps, 27.5 to 36.5 (#10). Not digital zero: the frozen bed sits at about -58 dBFS RMS (v2 #15 fixed). B: the same
  up to 29.5, then music.
- Music stem (B minus A, from the raw mixes): 0 until 29.5, rises to about -25 dBFS RMS in the pull back and wide
  (31 to 35.5), ducks to about -40 to -54 under both lines (voice -9 to -15), returns to about -36 in the 40.0 gap,
  ends about -52 at 43.5. Ducking works; voice stays 25 dB or more over the music.
- Frozen-world grey: every sampled grey pixel R=G=B within 2 (neutral). Mean frame luma (YAVG) per frozen cut:
  S1-01g 114, S1-02d 112, S1-02l 103, S1-02e 108, S1-02f 97, S1-02i 112, S1-02ib 101, S1-02j 105, S1-02jb 114,
  S1-03 111, S1-03b 106. Spread 97 to 114: constant level holds; S1-02j no longer dark (v2 measured 80 on a wall).
- Old self's tee: ib 83, jb 86, S1-03 89, S1-03b 78. One tone (v2 #3 fixed).
- Cuts: one hard cut (hook to S1-01g, part 1's own); every frozen cut a 14 to 18-frame dissolve, luma wipe into
  S1-02i. No cut pops; consecutive-frame difference flat through pose swaps (no hard pose pops in S1-03/03b).
- Eyes: gold picture-left, brown picture-right in S1-02j, S1-02jb (1:1 crop), S1-03b. Correct.
- Outfit: navy tee with mustard cuffs and crew collar, black shorts, white-soled flip-flops with navy straps in
  S1-02c, d, l, e, i (sole tread seen from behind), jb, S1-03. Consistent.
- Hands: S1-03b wave right hand, palm out, thumb toward his face, five digits. S1-03 hand in hair and hand in pocket
  read correctly. Mummy's open hand in S1-02l/e: five digits. No tears on Mummy (S1-02f, S1-02g). No on-screen text,
  so no em-dash risk.

## 6. Compared with v2 (`qa-opening-v2.md`)

| v2 # | Status in v3 |
|---|---|
| 1 spoon a different object | Fixed object (same ladle, hole, tilt, drops). Height still differs (#1). |
| 2 empty chair in S1-02ib | Fixed in ib; the same empty chair now shows in S1-02i (#4). |
| 3 old self's tee tone | Fixed. |
| 4 pot off the burner; reflection hand | Hand fixed; pot now on a burner but a different pot in a different place (#2). |
| 5 grey hero in S1-02f | Fixed (colour); small matte edge left (#9). |
| 6 S1-02e one pose | Open (#3). |
| 7 S1-02ib steps with feet off screen | Fixed (no steps). |
| 8 reveal move and grey level | Grey and background fixed, pull back added; face-over-face dissolve open (#7). |
| 9 talking shots stand still | Fixed (blink, head scratch poses, wave). |
| 10 left-hand scratch vs board | Open (#13). |
| 11 S1-02c step on a planted foot | Open (#8); sole fixed. |
| 12 gold-eye sunburst | Open (#6). |
| 14 smug reveal | Open (#12). |
| 15 digital silence after the freeze | Fixed (air bed). |
| 16 bed is a 40 to 70 Hz tone, inaudible on phones | Changed, not fixed: the frozen bed is now an air bed at about -58 dBFS RMS, inaudible on phones and quiet on headphones; the sheet shows almost nothing above 100 Hz from 7.6 to 23 s besides steps. Fine for the "only footsteps" design, but it is what makes A dead in #10. |
| 17 S1-03b new plate | Accepted (reads fine). |
| new | S1-02i walk lost its strides (#5); A's 9 s dead air (#10); hair boil check (#11). |

## 7. A or B

**B.** In A the reveal, the pull back and the wide (27.5 to 36.5) play in near silence, the weakest place for it.
B keeps the frozen walk to footsteps only, enters on the reveal and stays out of the way under both lines. One note:
the music peaks at about -25 dBFS RMS in the 31 to 35 s gap, which is louder than "very low"; take it down 3 to 4 dB
there so the frozen world still feels frozen. Credit for the description is in `final/MUSIC.md`.

## 8. What is genuinely good (keep it)

- The hook into the floor shot and the self-freeze: whoosh dead, the colour drains. Still the best beat.
- One neutral light grey world, the hero alone in colour, in every frozen cut.
- The ladle is finally one object with the frozen drops.
- Mummy's face in S1-02f: deep sadness in brows and mouth, no tears; the reflection repeats it in grey.
- The reveal plate with a light hallway behind it and the slow pull back; correct eye colours.
- S1-02ib with the old self small in the chair through the door: the bridge to the wide works.
- S1-03 and S1-03b now live: blink, the shy hand in hair, a real small wave with a correct hand.
- Loudness, peaks, smooth ducking in B.
