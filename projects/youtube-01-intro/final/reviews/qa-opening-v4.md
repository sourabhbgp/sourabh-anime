# QA: opening-v4.mp4 (A) and opening-v4-music.mp4 (B), YouTube intro opening, 16:9

Reviewer: independent QA agent, 2026-10-28. Renders `final/render/opening-v4.mp4` and `opening-v4-music.mp4`
(40.600 s each, identical picture: video md5 equal), timeline `render/opening-v4-work/timeline.json`, mix stems
`opening-v4-work/mix-raw*.wav`, earshot sheets, board `board-opening/cuts.json` + `CHANGES.md` (update after v3:
walk parked, S1-02f/j/jb cut, look back S1-02m + S1-02n), `S1-02n-turn/PLAY.txt`, v3 report.
16:9 YouTube: no Instagram safe zones, no check_framing.
Not judged (director decisions): no lip flap, walk parked, fluid in-betweens parked, temporary hero voice, A without
music and footsteps only on visible steps, left hand in hair in S1-03, the approved S1-02g eye reflection.
Evidence frames: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/127b58ce-6c3e-45c8-aac8-d1cb531e4cd1/scratchpad/qa4/`
(called `QA4/` below; `QA4/all/fNNNN.jpg` = every frame, frame N is at (N-1)/30 s).

## 1. Verdict

**FAIL.** One continuity break (critical by the rubric): the frozen old self has a different chair, different
headphones and a different arm between the look back (S1-02m, S1-02n) and the talking shots (S1-03, S1-03b), and the
n-to-03 dissolve puts both chairs on screen at once. Plus 5 majors: two face-over-face dissolves, a head-size pop in
the look back, the hero drawn too big for his floor position in S1-02i, and the ladle twice as long in the walk-past
shots as in the freeze shot. The S1-02c footstep still plays on a planted foot.

Tech is clean: no black, frozen, flash or dropout frames; -14.1 LUFS both; -1.5 / -1.4 dBTP.

**Watchability: 7.5/10** (v3: 7). Real progress. The ladle now hangs at about one foot everywhere, the chair through
the door is filled, the old self is one pose from S1-02i to S1-02n, the walk shots no longer glide on footsteps, and
the look back is the strongest beat so far: same camera, no cut, a clean turn direction, and the face lands with the
gold eye on picture-left. It loses points at the two dissolves after the turn (faces over faces) and on the old self
changing chairs.

Counts: 1 critical, 5 major, 7 minor.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 6.83 to 19.77 (S1-01g vs S1-02d, S1-02l, S1-02e) | major | prop scale | Height is fixed (bowl about 1 ft above the floor in all four, measured from her foot and the hero's foot at each depth). The **length** is not: in S1-01g the ladle is about one foot-length of hers (~25 to 30 cm, which matches the hook close-up). In S1-02d it is about 2.4 of her foot-lengths (`QA4/all/f0391.jpg`), in S1-02l and S1-02e about 40 to 50 cm against her hand and body (`f0466`, `f0556`). It grows 1.5 to 2x after the freeze. | Shrink the ladle in the S1-02d, S1-02l and S1-02e plates to about 60 percent of its length, keeping the bowl where it hangs now (pivot on the bowl). That matches the hook and S1-01g. Do not enlarge S1-01g: that one is right. |
| 2 | 10.667 (S1-02c) | major | SFX with no cause | The single footstep lands 0.6 s into the shot. The foot is planted from the first frame and nothing changes at the step (frame difference flat 10.53 to 11.83; `QA4/step.png`). The code lists a landing pose for S1-02c (`STEP_POSE_STEPS`) but no pose swap happens in the render. v3 #8 still open. | Add the landing drawing: heel 2 to 3 frames above the tile, then the planted plate on 10.667. If there is no landing drawing, drop the step and let the freeze stay silent. |
| 3 | 21.77 to 24.17 (S1-02i) | major | perspective / scale | The hero is drawn too big for where his feet are. His feet are at y 960, level with the near left door (bottom y 930, top out of frame, so it is at least 930 px tall). The hero is 940 px tall, so he is about as tall as a 2.1 m door next to him. The end door, 60 px higher on the floor, is 690 px. A 1.75 m person at his floor position should be about 750 to 780 px tall. This is the "far person bigger than near" kind of error, here with a door. (`QA4/all/f0700.jpg`) | Scale the hero to about 80 percent with his feet anchored at y 960. Or keep his size and bring him closer: feet at y 1060 or lower, cropped at the shins. |
| 4 | 29.47 to 29.70 (S1-02n turn) | major | head turn pop | It reads as a turn: direction is consistent (back, then profile right, then three-quarter), there is no double face (hard swaps) and the background is unchanged (outside the head the frames are identical). But on the swap from the profile to the three-quarter view (frame 891, 29.667: head-region difference 29 against a 2.5 baseline) **the head gets about 15 percent bigger and the hair changes shape**. The back and profile drawings have neat, compact hair; the S1-02n hair is taller and spikier with extra volume on top. At 1:1 the head jumps in size (`QA4/turn.png`). | Redraw 03-n's head about 13 to 15 percent smaller (match the skull width of 01-m and 02-f1), or redraw 01-m and 02-f1 with S1-02n's hair silhouette. One hair mass across all three drawings. If the director allows one more key: a three-quarter-back drawing between f1 and n hides the size change. |
| 5 | 32.70 to 33.17 (S1-02n to S1-03) | **critical** (continuity) + major (join) | old self's chair, headphones and arm; face over face | **Continuity:** in S1-02i, ib, m and n the old self sits in a low black mesh task chair, wears slim dark headphones and has his right hand curled on the keyboard. In S1-03 he is in a tall high-back padded chair, wears big light-grey cup headphones, and his arm lies flat along the desk with an open hand. S1-03b matches S1-03, not S1-02n. Side by side: `QA4/oldself.png` (S1-02i, ib, m, S1-03, S1-03b). **Join:** mid-dissolve (`QA4/all/f0989.jpg`, 32.93) the big S1-02n face sits over S1-03's standing hero (his eyes over the small figure's chest and face), and two chairs and two old selves show at the desk. | Lock the S1-02m/n old self (mesh chair, dark headphones, hand on keyboard) and repaint him into S1-03 and S1-03b: the m plate is the master. For the join: a straight cut from S1-02n to S1-03 (the hold already gives the beat), or a 6-frame dissolve. A 14-frame cross between two different-sized faces always ghosts. |
| 6 | 37.00 to 37.47 (S1-03 to S1-03b) | major | face over face | Mid-dissolve (`QA4/all/f1118.jpg`, 37.23) the S1-03b face (eyes up, gold eye) sits almost exactly on the S1-03 face (eyes down), slightly offset: two sets of eyes on one head. The old self is doubled too, small and big. This is the face-over-face dissolve Sourabh caught on reel six. | Hard cut (same room, closer framing, he looks up on the cut: a classic punch-in). If a soft join must stay: 4 to 6 frames, or a short push in on S1-03 that ends at the S1-03b framing before the swap. |
| 7 | 14.07 to 19.77 (S1-02l, S1-02e), 19.77 (S1-02g) | minor | Mummy's pot / hob | Partly fixed: the pot is now the same kind as in the hook (steel stock pot with two side handles) and about the right size against her hand. The hob is still wrong: in the hook it is a black 4-burner gas hob with grates. In S1-02l and S1-02e it is a narrow single burner beside a flat black strip next to the sink. In the S1-02g reflection the pot stands on a light block. No kheer or frozen steam shows (`QA4/pot.png`). | Repaint the hob in the l/e plate as the hook's grated 4-burner, the pot on its front-left burner. Optional: a frozen wisp of steam over the pot (it was steaming in the hook). |
| 8 | 21.77 to 26.17 (S1-02i, ib) | minor | hero outfit detail | In S1-02i and S1-02ib the tee has a light-blue raglan stripe over the shoulders. S1-02l, m, n, S1-03 and S1-03b have none. The hair is messier and spikier in S1-02i than in S1-02m. | Paint the shoulder stripe out in S1-02i and S1-02ib. |
| 9 | 21.77 to 26.17 (S1-02i to S1-02ib) | minor | old self's head angle | Through the door in S1-02i he faces the camera almost head-on. In S1-02ib, one cut later from nearly the same spot, his head is turned back over his shoulder (three-quarter). He is small in frame, so it is barely visible. | Match the S1-02i figure to ib/m (head over the shoulder, three-quarter). |
| 10 | 19.77 to 21.77 (S1-02g) | minor | possible tear | In the reflection, a small dark drop shape sits just under Mummy's lower lash (`QA4/mumeye.png`). At full size it could read as a tear (rule: no tears, sadness in the face only). The reflection itself is approved, so this is only a check. | If it reads as a tear to the director, paint the drop out (one spot fix). Otherwise leave it. |
| 11 | 24.2 to 33.0 (A only) | minor | sound | A's air bed is now lifted about 6 dB from 24.2 to his first word (v3 #10 change). It is still about 9 s of near silence (-49 dBFS raw) across the room shot, the look back and the hold, on the reveal. Designed, but thin on phones. | Pick B. If A ships, add one soft room-tone breath under the turn (29.4 to 30.5). |
| 12 | 29.67 to 32.70 (S1-02n) | minor | acting | Head tilted, closed half smile, eyes to camera. Much closer to "shy, honest" than v3's reveal, but the tilt plus half smile can still read a little sly. | Level the head 3 to 5 degrees; keep the smile. |
| 13 | 17.07 to 19.77 (S1-02e) | minor (noted, director's walk decision) | everything moves | A single mid-stride plate under a 30 px/s pan, no footsteps. With the walk parked it now reads as frozen like the world, which is acceptable. It is the one shot where the hero is held mid-motion. | Accept, or use a standing plate as in S1-02i. |

Not scored (director-approved): the S1-02g iris still has short yellow rays on its left rim and a white highlight at
the top. If "no glow" is applied strictly, keep the gold ring and one glint and drop the rays.

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.0 to 2.7 | MUMMY: Beta! Aaj kheer banaun ya gajar ka... | Mummy small at the stove, wide (approved hook) | MATCH |
| 2.7 to 4.99 | OLDBOY (off): Kya hai yaar Mummy! Subah se dimaag kha rahi ho! | Her hand at the pot, the ladle (approved hook) | MATCH |
| 33.0 to 36.15 | SOURABH: Haan... yeh main hi hoon. | S1-03: on screen, hand in hair, eyes down, blinks at 34.17 and 36.6 | MATCH (no lip flap: decision) |
| 37.3 to 39.7 | SOURABH: Chehra naya hai, banda wahi. | S1-03b: eyes to camera, wave (2 poses swapped at 37.8, 38.07, 38.8, 39.07, 39.8), blink 40.27 | MATCH |

His first word starts 0.3 s into S1-03, inside the end of the 14-frame dissolve (32.70 to 33.17). Fine, but with fix #5
(a cut) the line lands cleanly on the new shot.

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Fall air | 6.83 to 7.57 | Ladle enters and falls into the floor shot | on |
| Dead stop | 7.567 | Ladle stops in the air, colour drains (fully grey by 8.6 s) | 0 frames |
| Footstep | 10.667 | Foot already planted, no landing | no cause (#2) |
| Shimmer | 20.12 to about 21.5 | Gold eye close-up | on |
| (none) | 29.47 to 29.67 | Head turn | silent by design (frozen world) |
| Music (B only) | from 26.17, 3 s fade in | Room shot, look back | on, designed |

## 5. Scripted results

- ffprobe (both): H.264 1920x1080, 30 fps, 1218 frames; AAC 48 kHz stereo; 40.600 s = timeline end. A and B
  pictures identical.
- blackdetect (d 0.2, pix_th 0.10): none. freezedetect (n 0.003, d 1.0): none, both. The S1-02n hold keeps a slow
  camera drift.
- flicker_scan: 1218 frames, 0 flash (A and B). dropout_scan: 1218 frames, 0 suspects.
- ebur128: A -14.1 LUFS, peak -1.5 dBFS, LRA 17.3 LU. B -14.1 LUFS, -1.4 dBFS, LRA 22.1 LU.
- silencedetect (-45 dB, 0.5 s), A: 4.99 to 6.89 (inside the approved hook), 7.57 to 10.67, 10.94 to 20.16,
  21.38 to 24.56 (freeze, broken by the step and the shimmer), 36.15 to 37.40 (gap between the half-lines),
  39.70 to the end. Never digital zero (air bed). B: the same up to 24.9, then music.
- Music level in B (raw stems, 1 s windows): about -34 dBFS at 27, -30 at 28 (loudest, on the look back), -31 to -33
  at 29 to 30, -38 to -41 at 31 to 32 (the 4 dB dip), -36 to -45 under his words with the voice at -12 to -14, ends
  about -52. Ducking works; the voice stays 22 dB or more above the music.
- Frame-to-frame scan of every frame from 6.8 s: one spike only, frame 891 (29.667, the n-drawing swap, #4). Blinks
  and wave swaps are region-limited (8 to 17 blocks of 48x40 px). No part-warps: the S1-02n turn drawings are
  pixel-identical outside the head, and the room never moves except with the camera.
- Frozen grey: grey pixels neutral (mean |R-B| 0.4 to 1.3 after the drain). Grey-pixel luma by cut: S1-01g 113,
  S1-02c 112, d 112, l 109, e 109, i 113, ib 105, m 113, n 112, S1-03 112, S1-03b 109. Constant (105 to 113).
  S1-02g is mostly skin (hero in colour) and is not comparable.
- Colour drain in S1-01g: warm until 7.6 s, half at 8.0, fully neutral by 8.6 s.
- Eyes: S1-02n, S1-03 (eyes down, muted gold) and S1-03b all have the gold eye on picture-left and brown on
  picture-right, checked at 1:1 crop (`QA4/eye03.png`). Correct.
- Hands: S1-03b wave is the right hand, palm out, thumb toward his face (picture-right), five digits, in both
  poses (`QA4/hands.png`). S1-03 hand in hair and hand in pocket read correctly. Mummy's open hand has five digits in
  l, e and the reflection.
- No glow or halo on the hero in any shot (no rim bloom). No on-screen text, so no em-dash risk.

## 6. Every join

| Join | Kind | Verdict |
|---|---|---|
| hook to S1-01g (6.83) | hard cut (part 1's) | clean |
| S1-01g to S1-02c (10.07) | 14-frame dissolve | clean; ladle and drops fade off before the step |
| S1-02c to S1-02d (11.87) | dissolve | clean |
| S1-02d to S1-02l (14.07) | dissolve | clean |
| S1-02l to S1-02e (17.07) | dissolve | clean (shorts over shorts, no faces) |
| S1-02e to S1-02g (19.77) | 16-frame dissolve | clean (legs into the eye, no face over face) |
| S1-02g to S1-02i (21.77) | 18-frame luma wipe | clean |
| S1-02i to S1-02ib (24.17) | dissolve | clean |
| S1-02ib to S1-02m (26.17) | 16-frame dissolve | acceptable: the old self's big head ghosts over the hero's back for a few frames, no face on face |
| S1-02m to S1-02n (29.17) | same camera, no cut | clean, invisible |
| S1-02n to S1-03 (32.70) | 14-frame dissolve | **fail**: face over figure, two chairs (#5) |
| S1-03 to S1-03b (37.00) | 14-frame dissolve | **fail**: two sets of eyes on one head (#6) |

## 7. Compared with v3 (`qa-opening-v3.md`)

| v3 # | Status in v4 |
|---|---|
| 1 ladle height | **Fixed**: about 1 ft above the floor in S1-01g, d, l and e (measured at each depth). New: the length differs (#1). |
| 2 Mummy's pot | Partly fixed: same kind of pot, right size. Hob still wrong (#7, now minor). |
| 3 S1-02e one pose, step with feet off screen | Step removed (fixed). Held stride accepted under the walk decision (#13). |
| 4 empty chair through the door in S1-02i | **Fixed**: old self is in the chair. |
| 5 S1-02i walk lost its strides | No longer applies (standing beat, no steps). |
| 5b frozen old self's pose | Fixed from S1-02i to S1-02n (one chair, headphones, shouting head turn). **Still open** for S1-03 and S1-03b (#5). |
| 6 gold-eye sunburst | Director-approved version; not scored. |
| 7 face-over-face dissolve j to jb | No longer applies (shots cut). The same fault now appears at n to S1-03 and S1-03 to S1-03b (#5, #6). |
| 8 S1-02c step on a planted foot | **Still open** (#2). |
| 9 S1-02f matte edge | No longer applies (S1-02f cut). |
| 10 A dead air | Partly: bed lifted 6 dB; still about 9 s near silence (#11). |
| 11 hair boil in S1-02j | No longer applies. |
| 12 smug reveal | Mostly fixed: S1-02n is softer; small tilt note (#12). |
| 13 left-hand scratch | Accepted by the director. |
| 14 doorway to the middle of the room | Now S1-02n (left foreground by the bed) to S1-03 (centre of the rug): an accepted time cut. |
| 15 lip flap | Director decision. |

## 8. A or B

**B.** A's look back, the most important picture in the opening, plays in near silence. B enters on the room shot,
peaks softly on the turn (about -30 dBFS raw) and ducks well under both lines. Keep B's levels as they are.

## 9. What is genuinely good (keep it)

- The look back as one continuous camera (m into n with no cut seen). The turn reads in the right direction, the
  room is rock steady, and the face lands on the gold eye. It is the best reveal so far; fix the head size only.
- The ladle hangs at one height across all four freeze shots, with the same object, tilt and drops.
- One neutral grey world at a constant level, the hero alone in colour; the colour drain on the freeze.
- The old self through the door in S1-02i and S1-02ib: the bridge into the room works.
- Clean dissolves through the kitchen (no faces crossing), the luma wipe out of the eye, and the e-to-g join from
  legs into the eye.
- Correct wave hand, live blinks, loudness and peaks on target, smooth ducking in B.
