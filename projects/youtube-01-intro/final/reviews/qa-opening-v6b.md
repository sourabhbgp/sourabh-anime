# QA: opening-v6b.mp4 (A) and opening-v6b-music.mp4 (B), YouTube intro opening, 16:9

Reviewer: independent QA agent, 2026-10-28. Renders `final/render/opening-v6b.mp4` and `opening-v6b-music.mp4`
(36.167 s, 1085 frames each, identical picture: video md5 4f04e7cd... in both). Timeline
`render/opening-v6b-work/timeline.json`, stems `opening-v6b-work/mix-raw*.wav`, earshot sheets, build code
`tools/build_opening3.py` + `build_opening3_mix.py`, `art/graded3/S1-02n-turn/PLAY.txt`, v4 report.
16:9 YouTube: no Instagram safe zones, no check_framing.
Not judged (director decisions): no lip flap; fluid in-betweens and real walk cycles parked (held key poses + camera);
footsteps mandatory in a steady rhythm wherever he walks; temporary hero voice; S1-03 left hand; the S1-02g eye
reflection; S1-02f/j/jb cut; the 3-key whole-body turn (K1/K2/K3, ChatGPT-drawn); hero size in S1-02i.
Evidence: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/127b58ce-6c3e-45c8-aac8-d1cb531e4cd1/scratchpad/qa6/`
(called `QA6/` below; `QA6/all/fNNNN.jpg` = every frame, frame N is at (N-1)/30 s).

## 1. Verdict

**FAIL** on one continuity break: the frozen old self in S1-03b is a different drawing from the one in S1-02m, n and
S1-03 (hair, face shape), large in frame, one hard cut after S1-03. It is a one-plate repaint. Everything else is close
to passing.

**Watchability: 8/10** (v4: 7.5). The v6 grammar works. Cuts land on motion, the camera speed carries from shot to
shot, steps tick at a steady 0.5 s through every transit shot, and the stops (S1-02l, S1-02g, S1-02m/n) now read as
choices, not stalls. Both face-over-face dissolves are gone (hard cuts). The old self now matches through
i/ib/m/n/S1-03 (chair, headphones, tee, sweatpants, head turned). The turn reads as a body turning, not a head
spinning. What still costs: S1-02c shows two planted feet under two steps; the K2 to K3 swap grows the head about 15
percent; the turn is a 0.2 s snap; and the S1-03b old self.

Tech is clean: no black, frozen, flash or dropout frames; A -14.0 LUFS / -1.4 dBTP, B -14.1 / -1.3.

Counts: 1 critical, 2 major, 8 minor.

### The three questions asked

- **Does he read as moving through the house without stopping at each cut?** Mostly yes. Measured camera motion:
  S1-02c, d and e track right at about 72 px/s, S1-02l eases from that to almost still (a designed stop), S1-02i and ib
  push forward about 5 to 7 percent a second, and m eases into a slow push. No transit shot starts from rest. Two places
  still read as stopping: **S1-02c** (both feet flat on the tile for all 36 frames while two steps sound, #1) and
  **S1-02d** (he walks toward the lens while the camera trucks sideways, so the whole room and he slide left together
  and he never gets closer, #2). e, i and ib read as walking: mid-stride poses, camera moving the way he moves.
- **Does the turn read as a natural person turning?** Yes, as a body turn: from K1 to K2 to K3 the shoulders and collar
  rotate with the head (back, then torso about 45 degrees with the head in profile, then three-quarter front). The
  turn direction is consistent: his right side comes round, and the gold eye is his right eye in K2 and K3
  (picture-left in K3). It is too fast to feel natural for a shy look back, though: K2 is on screen for 5 frames
  (25.067 to 25.233), so back to face takes 0.17 s and reads as two snaps (#4).
- **Any pop on the K2 to K3 swap?** Yes, a size pop (#3). Measured 1:1 on f755 (K2) and f758 (K3): the ear goes from
  about 140 to 160 px tall, and crown to chin from about 740 to 850 px, so the head is 14 to 15 percent bigger. The hair
  also gets taller and spikier on top. The background is stable through the swap: the room and the old self move by only
  a few px between the redrawn ChatGPT panels (`QA6/turn_bg.jpg`), so it does not read as the room jumping.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 10.067 to 11.267 (S1-02c), steps 10.317, 10.817 | major | step on a planted foot (v4 #2, still open) | Both flip-flops are flat on the tile from the first frame to the last (`QA6/c_feet.jpg`). The only motion is the 72 px/s camera truck. Two steps sound with no change in the picture. This is the first shot of the walk, so it is where "he stops" is most likely to be felt. | Keep both steps. Fix the picture: redraw S1-02c as a mid-step (back heel lifted, weight on the front foot) to match the d/e/i grammar, or add one landing drawing (front heel 2 to 3 frames above the tile, then planted) swapped onto 10.317. If no drawing is possible, cut S1-02c to about 0.8 s (24 frames) so the cut into d lands on the 10.817 step instead of a second step under the same still. |
| 2 | 11.267 to 12.567 (S1-02d) | minor (motion read) | camera vs direction of travel | He walks **toward** the lens through the doorway (toes and shorts front to camera, `QA6/d_hero.jpg`), but the camera trucks sideways at 72 px/s with a 1 percent a second zoom. He slides left with the room and never gets bigger, so he reads as a still figure the camera passes. S1-02c (feet toward camera) has the same mismatch, less visible in close-up. | In S1-02d (and c) use a forward push instead of the lateral truck: zoom about WALK_Z (6 percent a second) centred on him, small or zero vx. He grows, so he reads as coming closer. Keep the lateral left-to-right track for S1-02e, where he really walks left to right. Carry the velocity across the cuts as now. |
| 3 | 25.233 (S1-02n, K2 to K3, frame 758) | major | head size pop (v4 #4, partly fixed) | The whole-body turn fixed the "head spinning" read, but K3 is about 14 to 15 percent bigger than K2: ear about 140 to 160 px, crown to chin about 740 to 850 px. K3's hair is also taller and spikier than K2's, and spikier than the neater hair in S1-03 one cut later. On the swap frame the frame difference is 22.8 against a 1.45 baseline (`QA6/k23.jpg`, `QA6/turn_head.jpg`). | Redraw K3 (= S1-02n.png) with K2 as the size and hair reference: the head about 13 percent smaller and the hair mass matching K2 and S1-03, keeping the face, expression and gold eye. Do not scale the face region of the still (that is a part warp). If a redraw is not possible, a K3 drawn a little further from camera (torso lower in frame) hides part of the change. |
| 4 | 25.067 to 25.233 (S1-02n turn) | minor | turn timing | K2 is held 5 frames, so the look back takes 0.17 s. With three keys that reads as two snaps, not a shy turn over the shoulder. | Hold K2 for 8 to 10 frames (0.27 to 0.33 s). Optional: a 2-frame cross only on each swap (too short to ghost a face). Keep K1's hold and K3's long hold as they are. |
| 5 | 32.567 to 36.167 (S1-03b) | **critical** (continuity) | frozen old self is a different drawing | In S1-02m/n and S1-03 the old self has tight, round curls, a round young face, big dark headphones, a grey tee and an open-mouth shout to picture-left. In S1-03b he is in the same chair, headphones and tee, but the hair is longer and looser (waves to the collar), the face is longer and older, and the brow is heavier (`QA6/old3.jpg`: n, S1-03, S1-03b side by side). He is large in the foreground for 3.6 s right after a hard cut, so it reads as another person at the desk. The brief asks for him frozen identical. | Repaint the S1-03b old self from the S1-03 figure as master (S1-03 matches m/n): same curls, face, mouth shape and head angle, scaled to S1-03b's framing. Then rebuild S1-03b-p2/p3/blink from the repainted plate. |
| 6 | 12.567 to 17.067 (S1-02l, S1-02e) | minor | Mummy's hob (v4 #7, still open) | Same steel pot as the hook, but it stands on a narrow single burner beside a flat black strip near the sink. The hook shows a black 4-burner gas hob with grates (`QA6/le.jpg`). The l and e plates were not changed after v4. | Repaint the hob in the l and e plates as the hook's grated 4-burner, with the pot on its front-left burner. |
| 7 | 19.067 to 21.767 and 28.267 to 32.567 vs 10.067 to 17.067 | minor | costume | His shorts have a white side stripe in S1-02i and S1-03 (`QA6/six.jpg`, f600, f900). In S1-02c, d, l and e they are plain black. | Pick one: paint the stripe out of i and S1-03, or add it to c/d/l/e. Plain black is less work (two plates). |
| 8 | 19.8 to 21.3 (A and B) | minor | step level / mastering | In the raw mix all 13 steps peak within 2.5 dB of each other (-2.5 to -5.0 dBFS). After the master the hallway steps (19.817 to 21.317) are 4 to 5 dB hotter than the kitchen ones (-1.5 to -3.0 against -4.1 to -6.8 dBFS peak), while he is walking away from camera. Cause: loudnorm fell back to **dynamic** mode (pass 1: `normalization_type: dynamic`, input TP +4.95 dBTP, input LRA 21.1 above the target 20), so it rides gain over the quiet frozen section. | Do not touch the steps. Master with a static gain: `volume=-2.6dB` (to -14 LUFS) then `alimiter` to -1.5 dBTP (the script's trim loop already does this), and drop loudnorm. Or set LRA above 21.1 and pre-trim the raw mix so linear mode holds. Then check the steps peak within 2 to 3 dB of each other, a little quieter in the hallway than in the kitchen. |
| 9 | 10.3 to 21.3 | minor | step timbre | The steps are synthesized: band noise plus a pitched 160 to 190 Hz sine thump and two slaps. Earshot's CLAP tags every one "wooden block hit", so on a phone they may sound like a woodblock rather than rubber flip-flops on tile. They are audible: 19 to 30 dB above the floor in the 1.5 to 5 kHz band in both A and B. | Keep the rhythm, level and count. Swap the sine thump for a recorded flip-flop or bare-foot slap on tile (Commons or Kenney, CC0/CC BY), or drop the sine and keep the noise slaps. Check that earshot tags them as footsteps. |
| 10 | 21.8 to 28.3 (A only) | minor | sound (v4 #11) | A's look back and turn still sit around -40 LUFS short-term (air floor only after the last step at 21.317). | Pick B. If A ships, add one soft room-tone breath under the turn (24.9 to 25.6). |
| 11 | 25.233 to 28.267 (S1-02n K3) | minor | acting (v4 #12) | A closed smile that rises more on one side, plus a small head tilt. It reads mostly warm and honest, but the uneven smile edges toward a smirk (rule: never cocky). | When K3 is redrawn for #3, ask for a level, even closed smile. |

Not scored (approved): the S1-02g iris rays and the dark spot under Mummy's lash in the reflection; hero size in
S1-02i; S1-03 left hand.

## 3. Say-see table

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.0 to 2.7 | MUMMY: Beta! Aaj kheer banaun ya gajar ka... | Mummy at the stove (approved hook) | MATCH |
| 2.7 to 4.99 | OLDBOY (off): Kya hai yaar Mummy! Subah se dimaag kha rahi ho! | Her hand at the pot, the ladle (approved hook) | MATCH |
| 28.57 to 31.67 | SOURABH: Haan... yeh main hi hoon. | S1-03: on screen, hand in hair, eyes down; blinks at 29.73 and 32.17 | MATCH (no lip flap: decision) |
| 32.87 to 35.27 | SOURABH: Chehra naya hai, banda wahi. | S1-03b: eyes to camera, waving (pose swaps about every 0.25 s from 33.37); right hand, palm out, thumb toward his face, five fingers (`QA6/hands.jpg`) | MATCH |

His first word starts 0.3 s after the hard cut into S1-03, a clean landing. No visual event gap longer than 3.5 s under
speech.

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| Fall air, dead stop | 6.83 to 7.57 | Ladle falls, stops dead, colour drains | on (unchanged) |
| Steps 1 to 2 | 10.317, 10.817 | S1-02c: feet planted, no change | no landing in picture (#1) |
| Steps 3 to 5 | 11.317, 11.817, 12.317 | S1-02d: mid-step pose, camera moving | accepted grammar |
| (none) | 12.567 to 15.567 | S1-02l: he stands and looks at her | stop, silent by design |
| Steps 6 to 8 | 15.817, 16.317, 16.817 | S1-02e: mid-stride past her | accepted grammar |
| Shimmer | about 17.4 to 18.8 | Gold eye close-up | on |
| Steps 9 to 11 | 19.317, 19.817, 20.317 | S1-02i: mid-step, walking away | accepted grammar |
| Steps 12 to 13 | 20.817, 21.317 | S1-02ib: legs out of frame | off-screen steps, allowed |
| (none) | 25.067 to 25.233 | Turn | silent by design (A); music rising (B) |
| Music (B only) | from 19.067, 3 s fade in, rising to the turn, -4 dB dip before his line, ducked under both lines, 2.5 s fade out | | on, designed |

The clock is steady at 0.5 s (120 bpm), pauses on l and g, and carries across every cut.

## 5. Scripted results

- ffprobe (both): H.264 1920x1080, 30 fps, 1085 frames; AAC 48 kHz stereo; 36.167 s = timeline end. A and B pictures
  identical (video md5 equal).
- blackdetect (d 0.2, pix_th 0.10): none. freezedetect (n 0.003, d 1.0): none in either. Every hold keeps a slow camera
  drift.
- flicker_scan: 1085 frames, 0 flash. dropout_scan: 1085 frames, 0 suspects.
- ebur128: A -14.0 LUFS, true peak -1.4 dBFS, LRA 18.1. B -14.1 LUFS, -1.3, LRA 17.2.
- silencedetect (-45 dB, 0.5 s): A 4.99 to 6.90 (inside the hook), 7.61 to 10.32 (the freeze before the first step).
  None after 10.32, never digital zero. B: the same up to 6.9, then none.
- Steps (1.5 to 5 kHz band, step window against the 0.2 s before it): +19 to +30 dB in A, +20 to +29 dB in B. All 13
  are clearly heard, music included.
- Loudnorm pass 1 on mix-raw.wav: `normalization_type: dynamic` (#8).
- Frame-to-frame scan (480x270 luma, every frame): spikes only on the hard cuts (6.833, 11.267, 20.567, 28.267, 32.567),
  inside the short dissolves, and on the two turn swaps 25.067 (25.1) and 25.233 (22.8). Blinks and wave swaps are
  small, local changes (1.5 to 1.6 against 1.36). No part warps: the turn panels differ outside the hero only by a few
  px of redraw (`QA6/tdiff_757.png`).
- Camera (estimated zoom and shift on 10-frame steps): c, d, e +2.4 px a frame lateral; l decays to about 0.4 px a
  frame; i about 1.7 percent zoom per 10 frames, ib about 2.2 percent; m 1.25 percent decaying; n, S1-03, S1-03b about
  0.25 to 0.5 percent.
- Grey world: neutral (|R-B| 0.3 to 1.3 on grey pixels). Median of mid-grey pixels (saturation under 12, luma 50 to
  215) by cut: 01g 138, c 104, d 125, l 119, e 109, i 120, ib 123, m 134, n 132, S1-03 130, S1-03b 131; the means are
  117 to 124 everywhere. A plain mean of all grey pixels reads m/n about 96, but only because his black hair fills
  much of those frames, not because the grade changed. No visible grey step at any cut.
- Eyes: gold on picture-left in K3, S1-03 and S1-03b (his right eye); in K2's profile the visible eye is the same right
  eye. Correct.
- No glow or halo on the hero anywhere; K3 has no rim bloom. No on-screen text, so no em-dash risk.

## 6. Every join

| Join | Kind | Verdict |
|---|---|---|
| hook to S1-01g (6.833) | hard cut | clean |
| S1-01g to S1-02c (10.067) | 6-frame dissolve | clean; the ladle fades as the foot comes in |
| S1-02c to S1-02d (11.267) | hard cut on motion | clean; same direction, close to wide |
| S1-02d to S1-02l (12.567) | 4-frame dissolve | clean (legs over his back, no faces) |
| S1-02l to S1-02e (15.567) | 4-frame dissolve | clean (shorts over shorts) |
| S1-02e to S1-02g (17.067) | 6-frame dissolve | clean (legs into the eye) |
| S1-02g to S1-02i (19.067) | 6-frame dissolve | clean (the eye over a small back view, no face on face) |
| S1-02i to S1-02ib (20.567) | hard cut, same axis | clean: wide to a tight back view (he goes from about a third of the frame height to filling it), reads as a deliberate punch-in, not a jump cut; hands in pockets in both |
| S1-02ib to S1-02m (21.767) | 6-frame dissolve | clean (his back over the back of his head) |
| S1-02m to S1-02n (24.767) | same plate, no cut | invisible; the turn is the only change (#3, #4) |
| S1-02n to S1-03 (28.267) | hard cut | clean (v4 #5 join fixed); room, door and old self agree |
| S1-03 to S1-03b (32.567) | hard cut, punch-in | clean as a cut (v4 #6 fixed); the old self's drawing changes (#5) |

## 7. Compared with v4 (`qa-opening-v4.md`)

| v4 # | Status in v6b |
|---|---|
| 1 ladle length | **Fixed the other way**: S1-01g's ladle was enlarged 1.5x (`SP_SCALE 0.30`) to match d/l/e instead of shrinking d/l/e. The freeze shots now agree with each other. Not re-checked against the hook's in-hand ladle. |
| 2 S1-02c step on a planted foot | **Open** (#1), now two steps. |
| 3 hero too big in S1-02i | Not applicable (director accepted). |
| 4 turn head pop | **Partly fixed**: whole-body turn, no head-on-static-body read, background steady. Size pop K2 to K3 still about 15 percent (#3). |
| 5 old self's chair/headphones/arm, face-over-face join | **Fixed** for S1-03 (chair, headphones, tee, sweatpants, head turn match m/n) and the join (hard cut). **New**: S1-03b's old self is a different drawing (#5). |
| 6 S1-03 to S1-03b face over face | **Fixed** (hard cut). |
| 7 Mummy's hob | **Open** (#6), plates unchanged. |
| 8 raglan stripe in S1-02i/ib | **Fixed**: only a faint lighter edge (sheen) on the shoulder seam is left in i/ib, which reads as light. New, unrelated: the stripe on the shorts (#7). |
| 9 old self's head angle in S1-02i | **Fixed** (head over the shoulder, as in ib/m). |
| 10 possible tear in the reflection | Not applicable (approved reflection). |
| 11 A dead air | Partly: steps fill the walk; the reveal is still near silent in A (#10). B recommended. |
| 12 reveal tilt and half smile | **Open**, minor (#11). |
| 13 S1-02e held mid-stride | Not applicable (v6 grammar). |

## 8. A or B

**B.** The picture is identical. B's score enters at S1-02i under the last steps, without masking them (steps still
+21 to +28 dB in their band), rises into the turn, dips before his line and ducks well under both lines. In A the look
back and the turn sit at about -40 LUFS short-term for 6.5 s. Once #8 is fixed, both versions get the corrected step
levels.

## 9. What is genuinely good (keep it)

- The continuous-movement grammar: cuts on motion, camera velocity carried across every join, 1.2 to 1.5 s transit
  holds, one steady step clock that pauses only on the stops. The kitchen-to-hallway run no longer feels like he stops
  at every cut.
- The mid-step drawings in S1-02d, e and i (heel lifted in i), with the forward push in i and ib.
- The whole-body turn: shoulders and collar turn with the head, the turn direction is consistent, the gold eye lands
  picture-left, and the room and the old self hold steady across the redrawn panels.
- The old self now matches from S1-02i through S1-03.
- Hard cuts in place of the two face-over-face dissolves; the i-to-ib punch-in.
- The grey world, neutral and constant; the hero alone in colour; no glow.
- Loudness on target, all 13 steps clearly heard, the music ducked well in B; the correct wave hand; live blinks.
