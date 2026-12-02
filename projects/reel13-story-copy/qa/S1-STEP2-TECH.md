# S1 step 2 render, technical QA (Reviewer T, 2026-12-02)

Render: `s1anim/out/s1-step2-v1.mp4`. Method: the `reel-qa` checklist, every frame for scans, full-size crops of every
drawing change, every cut 6 frames before to 12 after, mouth state per frame against the voice stem envelope.

## Verdict: FAIL

The build itself is technically clean: no black, frozen, flashing or dropped frames, clean cuts, lip sync on the voice
within a frame, SFX on their pictures. It fails on **two continuity breaks that are in the plate content**: the boy's
lunch in shot 07, and the roti and lid state in shot 06. Both plates were approved, so whether to fix them is
Sourabh's call. Under the rule (any continuity break blocks the scene) the scene does not pass as it stands.
Counts: 2 critical (continuity), 2 major, 13 minor.

## Issues

| # | Time / shot | Sev | Problem | Where in frame | Exact fix |
|---|---|---|---|---|---|
| 1 | 22.83-28.0 / 07 | CRITICAL (continuity) | The boy's lunch changes. In shots 01 to 06 it is a rectangular steel box of black burnt rotis on a red checked cloth. In shot 07 it is a round, shallow steel dish of light food with no cloth. At this size his picture-left eye also reads grey-green, not gold. | Boy's desk, picture left, about x 90-330, y 1000-1150 (frame 23.45) | Edit plate S1-07a in place, boy and desk region only. Put in the rectangular box with dark burnt rotis and the red checked cloth at this scale, and make his picture-left iris gold. Then re-run 07's drawings d02 to d07 (their hand patches sit on this region). Alternative: Sourabh accepts it as approved. |
| 2 | 19.93-22.83 / 06 | CRITICAL (continuity) | (a) The insert shows two whole half-moon rotis, but he has already torn and eaten pieces. The 02 wide (frame 3.0) shows the rotis broken into pieces, and in 03 and 05 he eats a bitten piece. (b) The lid: in 01 it is lifted off. In the 02 and 05 wides there is no lid anywhere on his desk. In 03 the lid lies flat beside the box, front left. In 06 it lies flat right behind the box. | 06: the rotis, centre; the lid, top half. 03: lid at bottom left. | (a) Edit 06a in place: the top roti torn, with a missing piece and a ragged edge, matching 02's broken state. (b) Choose one place for the lid. The cheapest fix is to add it, flat, on the desk in the 02 and 05 wides at the side 03 shows, and keep 06 consistent with that side. Plates are approved, so this is Sourabh's call. |
| 3 | whole / audio | MAJOR | Integrated loudness is **-17.1 LUFS** against a target of -14. True peak is -1.9 dBTP (OK) and short-term max is -13.7 (OK). | n/a | At the reel master (or now), raise the master gain about 3 dB into the same limiter (cues `master_gain_db` 5.95 to about 8.9). Measure the final MP4 after AAC: -14 +/- 0.5, TP at most -1.5. |
| 4 | 20.07-20.75, 21.78-22.28 / 06 | MAJOR | The insert exists for the scrape, but the scrape sounds are buried. The mix reads -27 to -30 dB RMS during scrape 1 and -28 to -31 between scrapes, so the scrape adds almost nothing over rain, room and the class-laugh tail (which runs to 20.75 into the insert). On a phone the fingers move in silence. | n/a | Raise push_burnt_1 and push_burnt_2 by about 6 dB with a short high-mid lift (2 to 5 kHz) for the steel scrape. Duck rain and room by about 4 dB under them. End class_laugh at the 19.93 cut, or fade it out by 20.1. The audio was approved, so show him the change. |
| 5 | 16.55-19.93 / 05 | minor | The class laugh plays, but no classmate in 05 reacts: the background kids are drawn still, backs to camera. This is a sound with no visible cause. | Background kids, centre, y 500-700 | Two drawings for 2 or 3 background kids: shoulders shake or heads turn a little, on 16.6 to 18.0. Alternatively keep the laugh clearly off-screen (about 3 dB lower). |
| 6 | 1.233-1.300 / 01 | minor | The lid exit pops. At 1.233 the lid is at the top edge with both hands. At 1.300 lid and hands are gone. That last step is about twice the travel of the earlier lift steps. | Top 600 px | Add one drawing at 1.267 with the lid half out of frame and only fingertips visible, so the exit eases. |
| 7 | 8.63-9.17, 10.43-10.57, 10.93-11.43 / 03 | minor | The boy's "aa" mouth is a big dark opening with tongue, about 3x the plate's small mouth, with a heavier outline than his other mouths. On this quiet hurt boy it reads as a shout or yawn. | Boy's mouth, about x 430-480, y 830-880 | Redraw "aa" about 40% smaller, no tongue, the same line weight as the plate mouth. It must still differ visibly from "ee" and "o" at phone size. |
| 8 | 4.73-5.53 / 02 | minor | The bully holds the big "aa" for 19 of these 24 frames, broken only by 2-frame "slight" flicks. On a smirk it reads as laughing, not asking "jala hua kyun", and the flicks flicker. | Bully's mouth | Re-chart the line: "aa" only on the a-vowel peaks (khaa, ja, la), "ee"/"slight" on te-ra and kh, and hold each shape at least 3 frames. |
| 9 | 15.47-15.70 / 05 | minor | The tail of "...hoga" (voice -12 to -26 dB) plays over the closed toothy grin (d01). The mouth is still under speech for 0.23 s. | Bully's mouth | Open 05 on d02 (half) until 15.63, then d01 for the breath before the laugh. |
| 10 | 17.13-17.43 / 05 | minor | In the t2 profile the mouth stays wide open after the laugh audio has ended (voice below -45 dB from 17.13). | Bully's head | Start t2 at about 17.0, or give t2 a closing grin. |
| 11 | 17.47-19.93 / 05 | minor | In the t4 back view the far eyebrow is drawn as a separate black stroke floating off the head over the chalkboard, and the teeth poke out past the cheek line. At 2x it reads as a stray mark. | About x 820-880, y 640-700 (frame 18.0) | Remove the floating stroke, close the cheek outline, keep at most a tiny cheek bulge. |
| 12 | 16.93-19.93 / 05 | minor | The bully's watch disappears from t1 on (the agent noted it). At t4 his right-edge forearm shows no watch. He wears it in 02, 04 and 07. | Right edge, y 900-1000 | Paint the watch on the visible wrist in t4, or crop the wrist out. |
| 13 | 22.83-28.0 / 07 | minor | The tube light is cool blue-white in 07 but warm yellow in 02, 04 and 05 (same room, same time). | Ceiling tube | Warm the tube and its glow in 07a, if the plate is edited for #1 anyway. |
| 14 | 21.30 / 06 | minor | s2 to s3: the hand jumps back to the right in one swap, with no lift. | Hand, picture left | One in-between at 21.20 with the fingertips lifted off the roti. |
| 15 | 22.83-26.7 / 07 | minor | The group drawings are whole-group redraws, so faces change shape between g-bob, g-laugh and g-after. They are small and pass at phone size, but at 2x the faces shift. | Group, picture right | Acceptable. If 07 is re-edited, lock the faces that do not laugh. |
| 16 | 11.77-15.47 / 04; 02, 05 | minor | Safe zone: the boy's hand and tiffin in 04 sit in the bottom caption band (y over 1500), and the bully's stacked tiffin sits in the right button band (x over 940, y 900-1500) in 02, 04 and 05. Neither is the point of the shot. | Bottom left / right edge | Accept. If anything, nudge 04's framing focus up 3%. |
| 17 | n/a | minor (tooling) | `check_framing.py` reports "ok", but it only scans `video/compositions/*.html`, and this project has none. The pass is vacuous. A manual check of `s1anim/build.py` MOVE gives a max zoom of 1.06, which is OK. | n/a | Extend the script to read `s1anim/build.py` MOVE, or note it in the skill. |

## Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 28.000 s (= `timing-s1.json` total). 840 frames. |
| blackdetect d=0.2 pix_th=0.10 | none (the 0.5 s end fade is designed and stays above threshold) |
| freezedetect n=0.003 d=1.5 | none |
| flicker_scan.py | 840 frames, 0 flash frames |
| dropout_scan.py | 840 frames, 0 suspect frames |
| ebur128 | I -17.1 LUFS (FAIL vs -14), LRA 10.7 LU, TP -1.9 dBTP, short-term max -13.7 |
| silencedetect -45 dB 1 s | none; the bed runs under every pause |
| check_framing.py | "ok", vacuous (see #17); manual: zooms 1.00-1.06 |
| safe_zone_sheet.sh | no text; see #16 |
| Cuts (every frame, 6 before to 12 after) | 1.70 dissolve 6 f, 5.53 hard, 11.77 hard, 15.47 dissolve 4 f, 19.93 hard, 22.83 dissolve 6 f: all clean, no uncovered strip, no pop. The dissolves overlap different shots, not one face over another. |

## Say-see (mouth state per frame vs the voice stem envelope)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 3.18-6.16 | Abey... tera khaana jala hua kyun hai? (BULLY) | 02: bully lip sync, first open at 3.27 on the first loud frame (3.30), closed in the "..." dip 4.27-4.40. The last 0.6 s plays over 03, with his head soft in the foreground and mouth unseen. | MATCH (style note #8) |
| 7.79-9.41 | Mummy ne banaya hai. (SON) | 03: closed on the soft "m" 7.79-8.00, "o" at 8.03 on the loud onset 8.07, closed on m/b, closed at 9.37 | MATCH |
| 10.29-11.79 | Sach mein achha hai. (SON) | 03: opens 10.37 (voice loud 10.40), closed on "m" 10.70, closed at 11.63 as the tail fades (-34 dB) | MATCH (style note #7) |
| 12.22-15.70 | Toh teri mummy ka khaana... bahut bekaar hoga. (BULLY) | 04: "o" at 12.27 on onset 12.30, closed in the pause 14.07-14.13, ends at the cut 15.47. The tail plays over 05's closed grin. | MATCH (tail #9) |
| 15.70-17.37 | (laugh, BULLY) | 05: half/wide/closed alternate on the laugh peaks 16.00, 16.23, 16.47, 16.73. t1 and t2 laugh through the turn. | MATCH (t2 tail #10) |

The only speaker's mouth moves; listeners' mouths stay still on others' lines (the boy's open mouth at 5.53-6.10 is the
waiting bite, not talk). A visual event comes every 2 s or less in every shot. No panel carries more than about 3.5 s of lines.

## SFX vs picture

| Cue | Sound onset / peak | Picture event | Offset |
|---|---|---|---|
| clip_left | 0.17 | c1 left latch pops, 0.167 | 0 f |
| clip_right | 0.54 | c2 both sides popped, 0.533 | 0 f |
| lid_lift | 0.98, 1.04 | l0 0.933, l1 1.033 | +1 f |
| push_burnt_1 | 20.07-20.75 | s1 fingertips press 20.067, s2 20.40 | 0 f (but buried, #4) |
| push_burnt_2 | 21.78-22.28 | s4 second scrape 21.767 | 0 f (buried, #4) |
| class_laugh | 16.55-20.75 | none: the class is drawn still | no visible cause (#5) |
| far_group_laugh_burst | rises 25.19, peak 25.23 | g-laugh 25.133 | picture leads 2 f, OK |

## Hands, eyes, bodies (full-size crops of every drawing change)

- 01: both hands are the boy's from across the desk: right hand on picture left, thumbs on the lid top, fingers under
  the rims, five digits, no fused fingers. The sleeves are continuous.
- 02, 05, 07 boy: right hand to mouth, piece held between thumb and fingers, a bite gap appears after the bite. The left
  hand rests at the box. OK.
- 03: piece grip OK in plate, b1, b2 and chew. The forearm is redrawn in b1/b2 but has no seam. Gold eye on picture left in every
  drawing, including the blink set.
- 06: index and middle fingertips on the roti, others curled, thumb hidden, back of hand to camera. OK (jump #14).
- Bully: arms and watch OK in 02 and 04. In 05, watch lost (#12), stray brow stroke (#11).
- Gold eye on picture left: OK in 02, 03, 04 and 05. Not readable in 07 (#1).

## Top fixes in order

1. Shot 07 plate: the boy's lunch becomes the same rectangular box of burnt rotis on the red checked cloth, and his
   picture-left eye is gold (#1). Sourabh's call, since the plate is approved.
2. Shot 06 and the wides: torn roti state in 06, and one consistent place for the lid across 02, 03, 05 and 06 (#2). Sourabh's call.
3. Bring the scrape sounds up and clear the bed under them; end the class laugh at the 06 cut (#4).
4. Loudness: +3 dB into the limiter, so the final MP4 is -14 LUFS (#3).
5. Small mouth fixes: a smaller "aa" for the boy (#7), a re-charted bully line 1 without the laugh read (#8), and the 05
   opening tail (#9).

## What is good (do not break it)

- Every drawing is pasted in place. Rooms never shimmer, and there are no part-warps in any shot.
- Lip sync lands within a frame of the voice on every line, with mouths closed in every silence.
- The SFX in shot 01 and the 06 scrapes are frame-exact on their drawings.
- Cuts and dissolves are clean. Camera pushes are gentle (max 1.06). The rain is masked to the glass only.

## Score: 6.5 / 10

Technically near-clean (8.5 for the build alone). It loses points for the two plate continuity breaks and the buried
scrape and loudness on the audio side.
