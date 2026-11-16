# Scene 2 v9 QA (independent, picture and sound), 2026-11-17

Render `anim/S2/S2-slideshow-v9.mp4` (24 fps) and `-30fps`, audio `audio/S2/S2-FINAL-reprise.wav` (stems
`stems-norain`, `stems-reprise/music2.wav`). Evidence strips are in `anim/S2/work/qa9/`. Frame numbers are 24 fps frames
(1 frame = 42 ms).

**Verdict: FAIL.** There are 0 critical issues and 9 majors (the rule is at most 3). Sourabh is right on both counts:
- **In-betweens.** Four of the five drawn moves have a real defect: a wrong arc, a redrawn face or hair, or uneven
  spacing. Only the second half of the lean is clean.
- **Sound.** Three door and cloth sounds are 8 to 22 frames late. Three others have nothing on screen that causes them.

## Issues, in the order a viewer notices them

| # | Time (frames) | Sev | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| 1 | 4.66 to 5.08 (112 to 122) | major | **The door half opens as a 10-frame cross-dissolve.** For 6 frames a see-through Mother fades in *through* the closed door, and two door leaves show at once (the shut one and the open one). The hinge creak only starts at 5.00 (frame 120), when the dissolve is 80% done, and runs to 5.29. | `qa9/door_half.png` | Replace the dissolve with hard swaps of two drawn leaf in-betweens (made like 13a1 and 13a2, Mother revealed in the gap), on twos, timed to the creak: 11a to 5.00, then in-between 1 at 5.00, in-between 2 at 5.08, 11b from 5.17. This keeps a 0.57 s pause between the latch and the swing. |
| 2 | 24.29 to 24.46 (583 to 587) | major | **Lean, part 1: a pop and a bounce.** l40 is the biggest frame-to-frame change in the whole scene (mean difference 19.8, larger than any cut). In l40 and l50 his head drops forward and down with the face hidden. Then 16b puts it back *up*, about 75 px higher, with his eye showing. Her arm goes round his back in one step, and her face is redrawn in all three drawings. | `qa9/lean_full.png`, `qa9/lean_head2.png`, `qa9/frame-diffs.txt` | Redraw l40 and l50 as true in-betweens toward 16b. His head travels sideways toward her shoulder at 16b's height and never dips below it. Both faces stay locked to 16a (features only). Add a third drawing so her right hand slides from his near shoulder across his back instead of jumping. If this cannot be drawn, fall back to 16a, then l50 alone (2 frames, redrawn), then 16b. |
| 3 | 19.25 to 19.42 (462 to 466) | major | **Hand rise: she touches him, pulls back, then touches again.** r50 (frames 464 and 465) is drawn further along than 14b: her fingertips are already on his shoulder. 14b then lifts the hand up and away to hover for 0.67 s, and at 20.08 it lands again. | `qa9/touch_hand.png` (cells 462, 464, 466) | Drop r50. Run 14a, then r40 for 3 frames (462 to 464), then 14b from 465. Better: draw r70 just *below* 14b's hover point, not touching, and use it on twos in place of r50. |
| 4 | 20.08 to 20.25 (482 to 486) | major | **Hand settle and fingers.** Her hand lands fully on his shoulder on the first in-between, then slides over it through three positions while her forearm swings from steep (482) to nearly flat (486), so the hand skates. His fingers go from clasped (14b) straight to wide-apart open hands (f50, 482) with no unclasping drawing. They then sit in a different place in each drawing: near centre at 482, on his knees at 484, turned at 486. His letting go happens on the same frames as her touch, so it does not read as his reaction to it. | `qa9/touch_hand.png`, `qa9/touch_fing.png` | **Her hand:** p40 and p50 show it coming *down* onto 14c's exact spot, with contact only on 14c, and the arm angle moving step by step from 14b to 14c. **His hands:** add one drawing with the fingers sliding apart and the hands still touching. Start his release 4 frames after her contact: hand 20.00 to 20.17, 14c hand from 20.17, fingers 20.33 to 20.50. Make f83 match 14c's hand placement. |
| 5 | 14.12 to 14.38 (339 to 345) | major | **Door fully open, picture.** Her face is redrawn in each of the four drawings during a still look: the gaze moves down, the brows move, the mouth changes, the face narrows, and the sindoor and bindi shift. Her visible hand stays flat on the jamb, so the door swings by itself. The leaf spacing is 264, 116, 20 and 0 px wide (steps of 148, 96 and 20 px): it starts at full speed from rest, then dies away, on threes. | `qa9/door_full.png`, `qa9/door_face.png`, `qa9/door_r.png` | Build a1 and a2 from 13b's figure, with only the leaf strip taken from each drawing, so there is one face for the whole move. Better still, use 13b's face from the start of shot 4 so the shot never changes face. Ease in with leaf widths of about 264, 230, 150, 60 and 0, on twos, from 14.04. Her right arm is hidden behind the leaf in 13a, so let the push be implied there and put the bangle on it (#8). |
| 6 | 8.52 to 8.90 vs picture 7.62 to 7.88 | major | **His cloth (the turn) is 22 frames late.** In v9 the movement on screen is the head lift at 7.625 to 7.875. The cloth's audible body plays 8.52 to 8.90, over the eye close-up (S2-12), where nothing moves. | `stems-norain/fx.wav` | `foley.py`: place the turn cloth at **7.35** instead of `his_turn - 0.12` = 8.243. The clip's body starts 0.28 s in, so it then lands at 7.63. |
| 7 | 7.62 to 7.88 (183 to 189) | major | **Head lift: the hair boils, and the spacing is wrong.** The centroid moves 4, 5, 21 and 0 px: h17 and h50 barely move, h83 jumps, and 11c does not move at all. Each of the four drawings has new hair clumps and a new crown swirl; the head grows at h50 and shrinks at h83. At 11c the dark hair area drops 33% because the texture changes, not the head. | `qa9/head_crop.png`, `qa9/head_2x.png` | DROP h17 and h50. Either hard-swap 11b to 11c at 7.79 with the cloth sound on that swap (#6), or use one middle drawing on twos with 11c's hair locked (only the head turn changes). It runs into the cut on action 0.4 s later, so one clean step reads better than four boiling ones. |
| 8 | 14.66 (352) | major | **Door bangle with nothing causing it.** It sounds 0.29 s *after* the door has stopped, while her visible hand rests still on the jamb. | `stems-norain/fx.wav` peak 14.664 | Place the CHURI clip at **13.92**, so its body lands at 14.10 on the start of the swing (her hidden right hand pushing behind the leaf in 13a). Otherwise drop it. |
| 9 | 14.52 to 15.06 vs picture 14.12 to 14.38 | major | **Door fully open: the hinge is 10 frames late.** Its audible body starts 14.52, after the door has finished (14.375), and runs on to 15.06 into the cut back to him. Its first 0.2 s is at -62 dB, which is inaudible. | `stems-norain/fx.wav` | `foley.py` hg2: place at **13.87** (the body sits 0.25 s into the clip), so the creak runs 14.12 to about 14.45. Trim the clip to `clip(HINGE, 29.30, 29.70, ..., fo=0.12)` so it ends with the leaf. If #5 re-spaces the swing, keep the creak from the first leaf move to the last. |
| 10 | 17.45 to 18.0 | minor | **Bed creak: the loudest creak (17.57, -33.8 dB) comes 0.7 s into a still frame.** Both of them are motionless in 14a by then. Its tail runs 0.7 s into the cleared silence (17.26 to 19.26). | fx peaks 17.448, 17.568 | Trim the bed clip to `clip(BED, 17.85, 18.45, fo=0.2)` so it ends by about 17.35 and the silence stays clear. The first creak on the soft cut (16.84) is right. |
| 11 | 14.80 to 14.89 | minor | **Her first step in sounds while 13b holds her standing still,** 0.1 s before the cut away starts (14.893). | fx peak 14.888 | Move the first step to 14.95, or start the soft cut at 14.76. |
| 12 | 22.78 | minor | **The swallow lands inside the registered join** (22.795 to 23.045). Nothing on screen swallows, and it falls on the change. | voice onset 22.780 | Move the swallow to 22.45, on the 14c hold. |
| 13 | 24.80 | minor | **The lean cloth peaks at -29.7 dB,** 3 to 6 dB hotter than any other foley, in the most intimate beat. The first, bigger body move (24.29) only gets its quiet start (-44 dB). | fx peaks 24.424, 24.804 | Take the cloth down 3 dB, or place it 0.12 s earlier so the body sits under move 1 and the peak under move 2. |
| 14 | whole scene | minor | Integrated loudness is **-21.6 LUFS**, true peak -1.8 dBTP, LRA 24.8 LU. That is Scene 1's master gain on a quiet scene. | ebur128 | Fine for the scene on its own. The joined master must still reach -14 LUFS with speech within 1 LU across the S1/S2 join. |
| 15 | 30 fps file | minor | Drawings on twos at 24 fps become 2-3-2-3 holds at 30 fps, so the spacing is uneven in the 30 fps copy. | `S2-slideshow-v9-30fps.mp4` | Judge and deliver at 24 fps, or put the in-betweens on exact 30 fps twos. |
| 16 | 10.39, 21.65, 26.68 | minor | His held breath, the S2-15 breath and her breath out play over pictures where no chest or shoulder moves. This is by design: the sound states what the picture only hints at. | voice stem | Keep. Optional: one tiny shoulder rise on her breath, using the plate-pinned method from the sobs. |

## In-between verdicts (Sourabh's note 1)

| Move | Verdict | Why, in one line |
|---|---|---|
| Head lift 11b > h17 > h50 > h83 > 11c | **DROP** (to one clean step) | Four hair redraws in 0.25 s, spacing 4/5/21/0 px: it reads as a flicker and then a pop (#7) |
| Door 13a > a1 > a2 > 13b | **FIX** | Face redrawn every swap, no ease-in, door moves with nothing pushing it (#5). Also replace the shot 2 half-open dissolve (#1) |
| Hand rise 14a > r40 > r50 > 14b | **FIX** (drop r50) | r50 overshoots onto his shoulder, then 14b pulls back (#3) |
| Hand settle and fingers 14b > p40+f50 > p50+f83 > 14c | **FIX** | The hand skates and the forearm swings; the fingers jump from clasped to open; his release is not after her touch (#4) |
| Lean 16a > l40 > l50 > 16b | **FIX** | Biggest pop in the scene; the head dips and then bounces up; the arm jumps round his back (#2) |
| Lean 16b > l50 > l85 > 16c | **KEEP** | Smooth path into her shoulder; the saree drape on l85 differs only a little over 2 frames |
| Sobs (shoulders, 25.0 on) | **KEEP** | Catch 1 snatch frames 603 to 605 against the sound at 602.9 (0 frames off); catch 2 at 624 against 623.3 (+1 frame). No seam seen at 2x |
| Lip flap 5.79 to 7.50 | **KEEP** | Opens on the syllables, the "o" on "so", closed in the pauses; reads at phone size (`qa9/lips.png`) |

## Sync table (Sourabh's note 2)

Picture times come from `timing-shots-v9.json` and the frames. Sound times are measured onsets and peaks in
`stems-norain/fx.wav` and `voice.wav` (4 ms envelope).

| Cue | Sound (onset / body) | Picture event | Offset | Verdict, fix |
|---|---|---|---|---|
| Her steps outside, 4 | 2.404, 2.852, 3.292, 3.72 (tail to about 4.04) | Shot 1, then the shut door in 11a (in from 3.675) | n/a (she is unseen) | OK. They stop about 0.4 s before the latch, as if she has reached the door |
| Latch | 4.432 (frame 106.4) | Door still shut; the dissolve starts 4.66 | 5 frames before the move | OK: the latch comes first |
| Hinge, door half open | Tick 4.53 to 4.65, *silence* 4.7 to 5.0, creak 5.00 to 5.29 | Dissolve 4.66 to 5.08 | Creak **+8 frames** late; runs 5 frames past the stop | FIX #1: picture to 5.00 to 5.29 |
| Her line | 5.63 (breath), words 5.70 to 7.51 | Lip flap 5.79 to 7.50 | 0 to 2 frames | MATCH |
| His cloth, turn | Body 8.52 to 8.90 | Head lift 7.625 to 7.875 | **+22 frames** | FIX #6: place at 7.35 |
| His breath held | 10.39 | Eye close-up, still | n/a | OK by design |
| Door fully open, hinge | Body 14.52 to 15.06 | Swing 14.125 to 14.375 | **+10 frames**, runs 16 frames past the stop | FIX #9: place at 13.87, trim |
| Bangle, door | 14.66 | Hand still on the jamb, door already open | No cause | FIX #8: place at 13.92 |
| Her steps in, 4 | 14.80/14.89, 15.32/15.54, 15.86, 16.36 | Step 1 on 13b standing still; steps 2 to 4 on his face (off screen) | Step 1: 0.1 s before the cut | Minor #11; steps 2 to 4 OK |
| Bed creak and her cloth | 16.84 to 17.10, then 17.45 to 18.0 | 14a fully in 16.867, then still | First creak OK; second has no cause | FIX #10: trim |
| Hand lifts, bangle | 19.296 (frame 463.1) | r40 at frame 462 | +1 frame | MATCH |
| Hand lands, fingers let go | none (by design) | 20.083 to 20.25 | n/a | OK |
| His breath (S2-15) | 21.65 | 14c hold | n/a | OK by design |
| Swallow | 22.78 | Registered join 22.795 | On the join | Minor #12: 22.45 |
| Cloth, lean | 24.35 (-44 dB), body 24.47 to 24.94, peak 24.80 | Moves 24.29 to 24.46 and 24.79 to 24.96 | +1 to 2 frames; peak on move 2 | OK; minor #13 (level) |
| Catch 1 | 25.120 (frame 602.9) | Snatch frames 603 to 605 | 0 frames | MATCH |
| Catch 2 | 25.970 (frame 623.3) | Snatch frames 624 to 625 | +1 frame | MATCH |
| Her breath | 26.675 to 27.38 | Still plate | n/a | OK by design |

## Scripted results

- **Files.** 1080x1920, H.264, AAC 48 kHz stereo.
  - 24 fps file: 738 frames, 30.75 s.
  - 30 fps file: 922 frames, 30.763 s.
  - The audio in both MP4s matches `S2-FINAL-reprise.wav` at 0 samples lag.
- **Picture scans.** blackdetect: none. freezedetect (n=0.003, d=1.0): none. `flicker_scan`: 0 flash frames.
  `dropout_scan`: 0 suspect frames.
- **Loudness.** ebur128: I -21.6 LUFS, LRA 24.8 LU, true peak -1.8 dBFS. silencedetect (-45 dB, 1 s): none.
- **Mono and clicks.**
  - Mono fold-down: -0.37 dB, L/R correlation 0.84. Nothing cancels.
  - Click scan above 6 kHz: no clicks. The regular transients in `music2` (about 0.77 s apart, -58 dB) are the
    track's own note attacks.
  - The hinge creak's ratchet (5.0 to 5.24) is the sound itself, not a click.
- **Joins.**
  - The match cut (frames 0 to 88) is unchanged from v8b, as the builder reports.
  - The registered 14c to 16a join is clean (`qa9/join6.png`): same hands, same hand on his shoulder, heads on the
    same points.
  - The soft cuts are as v8b.
- **Window view.** The outside view through the bars is the same leafy trees and pale sky in shots 2, 6 and 7 and in
  every lean drawing.
- **Not run.** `check_framing.py` and the safe-zone sheet were not run: there is no text or overlay in this scene.
  Playback in QuickTime was not possible from this agent.

## What is good (do not break it)

- The sobs: the catches land on the sound to within 1 frame, the head is pinned, and her face is the plate's pixels.
- The lip flap.
- The second half of the lean (l50 to l85 to 16c).
- The registered 14c to 16a join.
- The match cut.
- The hand-lift bangle (+1 frame).
- The far steps behind the door, and the latch before the swing.
