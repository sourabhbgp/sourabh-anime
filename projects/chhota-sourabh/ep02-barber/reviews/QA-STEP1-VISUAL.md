# QA step 1 (visual + technical): `step1/out/step1-v1.mp4`

Independent QA, 2026-11-28, per `QA-STEP1-VISUAL.md` and the `reel-qa` skill. Step 1 by design has no lip sync and no
in-betweens; not failed for that. Checked: every frame by script, contact sheets at 2 fps, every shot's middle frame
at full size with the Instagram UI zones drawn on it, the 50 % frame of every transition, face crops at the risky
dissolves, hands at full size (04Wr2, 05r1, 07r1, 08r1, 08r2, 03Wr2), the loop seam, loudness and each SFX against
the room bed. Not done: listening by ear (no playback here), so clicks, voices in the room bed and an audible loop are
**not verified by ear**; the numbers below are clean.

## Verdict: FAIL

One continuity break (the brush jumps inside the "same picture" wide, 8.8 s) and 5 majors. The technical side is
clean (no black, frozen or flash frames, no dropouts, loudness on target, the loop is seamless). The fails are all
about pictures: face-over-face ghosts at the dissolves, one smile, and the brush sitting under Instagram's caption.

## Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 28.300 s = `timing.json` total 28.3 s (849 frames). Silent copy: video only, 28.3 s. PASS |
| blackdetect (d 0.2, pix 0.10) | none. PASS |
| freezedetect (n 0.003, d 1.5) | none: every shot drifts (zoom 1.00 to 1.04-1.10). PASS |
| flicker_scan.py | 849 frames, 0 flash frames. PASS |
| dropout_scan.py | 849 frames, 0 suspect frames. PASS |
| ebur128 | -16.2 LUFS integrated (target -16), true peak -1.2 dBTP (below -1), LRA 1.4 LU. PASS |
| silencedetect (-45 dB, 1 s) | no silence anywhere; the bed runs under everything. PASS |
| Loop seam | frame 848 vs frame 0: mean diff 1.9 (frame 0 vs 1: 1.5), so 08d lands on 01a at the same zoom. PASS |
| Push edge | `view()` clamps the crop inside the image; no edge shows in any frame looked at. PASS |
| check_framing.py | not applicable (it reads `video/compositions/*.html`; this build is Python). Max zoom 1.10 (opening), within the cap. |

## Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 7.3 to 10.3 (03Wr1 to 03Wr2, joined by a 6-frame dissolve at 8.8) | **critical** | continuity | STORY beat 9 says "in the same picture he lifts his head". It is two set-ups: in 03Wr1 the brush stands centre-front with the boy centred; in 03Wr2 the brush is at the left edge, the boy is left of centre, the chair and the counter are reframed. The brush jumps across the frame mid-shot, and the dissolve shows two boys' heads (frame 264). | Best: redraw 03Wr2 on the 03Wr1 plate (same camera, brush, barber); only the head and eyes turn up to the barber (the board's "head locked, features only" method). Without a redraw: hard cut 03Wr1 to 03Wr2 (no dissolve) and give 03Wr2 its own camera group so it reads as a new angle. |
| 2 | 13.1 (04Wr1 to 04Wr2), 18.9 (06r1 to 06r2), 24.1 (08r1 to 08r2) | major | transition | The 4 to 6 frame dissolves join two **different** set-ups of the same face: two heads and four eyes for 0.13 to 0.2 s (frames 393, 567, 723). At 13.1 the barber's moustache also ghosts over the boy's face; at 18.9 the boy jumps from left of centre to centre; at 24.1 the barber's head fades in over the hair. | 13.1: hard cut (the camera turns to the barber; a cut is the honest join) or a 10-frame dissolve under a fast push. 18.9: hard cut on the brush entering, or redraw 06r2 on the 06r1 plate. 24.1: in step 2, change inside a blink (lids shut on 08r1, open on 08r2); for a v2 of step 1, a 10-frame dissolve is softer than the current 4. |
| 3 | 0.8, 1.6, 2.3, 3.1 (opening poses) and 27.7 (08r3 to 08d) | major | transition | Same-plate pose changes dissolve over 4 frames, so the eyes double (four irises) at each change; at 27.7 the down-looking wet eyes cross the up-looking 01a eyes. Small at phone speed, but it is the "two drawings of one face" fault. | Opening (fast comedy): hard cuts on these four (the head is locked, only features change, so a cut is clean). 27.7: cut inside a blink in step 2; for now a hard cut at 27.7. |
| 4 | 13.1 to 14.7 (04Wr2) | major | expression | The boy has a small closed-mouth smile, corners up (full-size crop). FEELING: "No smile on the boy from the brush to the last frame"; H5 is "eyes wide and bright, lips sealed, no smile". | Repaint the mouth only on 04Wr2 (flat, sealed, cheeks a little full); keep the wide eyes. |
| 5 | 18.9 to 20.3 (06r2); also 5.3 to 7.3 (03r1), 7.3 to 8.8 and 11.9 to 13.1 (03Wr1 and 04Wr1), 20.3 to 21.9 (07r1) | major | safe zone | The brush is the point of these shots and sits in the bottom 420 px (Instagram's caption and username). 06r2: the brush and the hand carrying it are at y 1570 to 1920, all under the UI. 03r1 and 03Wr1/04Wr1: bristles at about y 1430 to 1600, handle below. 07r1: brush and hand at y 1430 to 1740. | 06r2: redraw or reframe so the brush passes at y 1150 to 1450 (it can pass lower across the cape, not at the very bottom). Others: raise the camera focus (fy 0.62 to 0.68 with end zoom 1.08) to lift the brush about 150 px, or move the brush up on the board frame. |
| 6 | 3.1 to 3.9 (01e) into 3.9 (02) | major | eyeline | In 01e both irises slide down to **picture-right**; the brush, the shop front and the street are at **picture-left** (02, 03Wr2, the FEELING rule "head left and down = the cure"). A stranger sees him look right, then a brush that is on his left. 01e is part of the approved opening, so this is his call. | Mirror the irises in 01e to the lower-left corners (features-only edit). Or keep 01e and accept. |
| 7 | 13.4, 20.62 | minor | SFX sync | The picture already shows the event before the sound: in 04Wr2 the brush is in his hand from 13.1 (pickup at 13.4); in 07r1 the brush is already on the counter from 20.3, and the set-down's peak measures at 21.0 (0.7 s late). | Pickup cue 13.05; set-down cue about 20.0 so its knock peaks at 20.3 to 20.35. |
| 8 | whole reel | minor | mix | The room bed carries the loudness (median -19.7 dBFS RMS per 20 ms); SFX sit only 2 to 9 dB over it. The snips at 9.2 (+3.5 dB), 10.7 (+3.7) and 12.35 (+2.3) will vanish on a phone speaker. The fan is the loudest thing in the reel. | Bed down 8 dB, snips and strokes up 3 dB, then re-gain. If that leaves the integrated near -20 LUFS, accept it: the song goes on top in Edits, and a loud fan bed under a song will muddy it. |
| 9 | 26.5 | minor | SFX cause | A snip in 08r3 where no scissors or hands are on screen (the barber is only a strip of shirt at the edge). | Fine as off-screen work if it stays this soft; or move it to 27.0 so it leads into the visible scissors of 08d. |
| 10 | 14.7 to 17.5 (05r1) | minor (step 1 by design) | punch | The three stroke sounds play over a still brush. The arm, the bristles on it and the falling hairs make the gag readable, but the punch is "he holds a brush to his arm" until the brush moves. | Step 2's first in-between job: the 3 strokes along the forearm, synced to 15.05, 15.75, 16.45. |
| 11 | 5.3 to 8.8 | minor | pacing | 03r1 (2.0 s) and 03Wr1 (1.5 s) both say "he looks down at the brush": 3.5 s of one idea, then 04Wr1 repeats it. The hope section is 7.8 s of five looking shots, which is where a stranger may swipe. | 03r1 to 1.5 s, 03Wr1 to 1.2 s. |
| 12 | 17.5 to 18.9 (06r1) and 21.9 to 27.7 (ending) | minor | pacing | The stunned face right after the punch is the laugh beat and gets only 1.4 s. The ending is 5.8 s over three drawings; FEELING planned 7.4 s and asked for a long hold. | 06r1 1.8 s. 08r1 2.6 s, 08r2 2.2 s (pay for it with #11's 0.8 s). Re-judge once the song is in. |
| 13 | 8.8 to 10.3 (03Wr2) | minor | framing | The brush is cut by the left edge and half inside the 60 px side margin. | Comes free with #1's redraw on the 03Wr1 plate. |
| 14 | 0.0 to 3.9 | minor | safe zone | The scissors' grip and the barber's fingers touch the right-side button zone (x over 940, y 860 to 960). Not the point of the shot. | Optional: focus x 0.47 in the "open" group. |
| 15 | 14.7 to 17.5 (05r1) | minor | continuity (check) | 04Wr2 laid the scissors on the counter; the counter strip at the bottom of 05r1 is empty. It may be another stretch of the counter. In 07r1 they are back beside the brush. | Leave it to the continuity QA; if it is the same stretch, add the scissors to 05r1. |
| 16 | all | minor | sharpness | The 941x1672 board frames are upscaled to 1080x1920 and zoomed up to 1.10 (about 1.26x total), so the lines are soft at full size. | Final frames at 1188x2112 or larger (or upscale them before the build). |

## Hands, sides, props (full size)

- 05r1: the brush is in his RIGHT hand; the dusted forearm is his LEFT, with the kada and red thread on that wrist. The
  bristles touch the arm, the cut hairs fall to the floor and five fingers show on each hand. PASS.
- 04Wr2: the brush handle is held in a full fist with the thumb over it; the kada is on the other hand. PASS (except #4's smile).
- 07r1: the right hand is round the brush's base, the left hand (kada) is on the scissors, and the counter contact is clean. PASS.
- 08r1, 08r2: the scissors hand and the lock-pinching hand (kada) are both right, the brimming tears sit on the lower lids
  and no tear falls. PASS.
- 03Wr1/03Wr2: the LEFT hand (kada) lifts the lock and the RIGHT hand cuts, as FEELING asks. PASS.
- The barber never looks at the boy's face in any frame, and the brush never touches the boy. PASS.

## Say-see

No dialogue in this reel; nothing to sync.

## SFX table (cue, measured peak, picture)

| Cue | t | Peak | On screen | Verdict |
|---|---|---|---|---|
| snip x4 | 0.10, 0.95, 2.45, 3.35 | +4.9 to +7.4 dB over bed | scissors at the forehead (opening) | OK |
| blow | 1.72 | 1.78, +8.7 dB | 01c puffed cheeks (from 1.6) | OK |
| snip_soft | 6.30 | +4.5 | 03r1 scissors top right | OK |
| snip x6 | 7.65 to 11.35 | +3.5 to +7.0 | 03Wr1/Wr2 cutting, 03g1 scissors | OK, but 9.2 and 10.7 are too quiet (#8) |
| snip_soft | 12.35 | +2.3 | 04Wr1 cutting | inaudible on a phone (#8) |
| pickup | 13.40 | 13.40, +7.0 | brush already in hand from 13.1 | 0.3 s late (#7) |
| stroke x3 | 15.05, 15.75, 16.45 | +12.3, +6.9, +8.6 | brush on his own forearm (still) | the right picture; the motion comes in step 2 (#10) |
| setdown | 20.62 | 21.00, +6.0 | brush on the counter from 20.3 | 0.7 s late (#7) |
| snip_soft x3 | 22.5, 23.4, 24.7 | +4.8 to +8.9 | 08r1/08r2 scissors in frame | OK |
| snip_soft | 26.5 | +6.0 | 08r3, no scissors on screen | off-screen (#9) |
| snip_soft | 27.85 | +6.3 | 08d = 01a, scissors at the forehead | OK, leads into the loop |

## As a stranger at phone size

- **Hair on his face:** yes. Stubble-like cut hair all over him from frame 0, the tuft on the nose in 01b and the puffed
  blow in 01c read in one watch. The tuft landing on his upper lip (01d) is too small to read; the sealed mouth still
  sells "don't open it".
- **He wants the brush:** yes. 02's insert plus three shots of him staring at it make it clear; it is over-explained
  (#11).
- **The barber cleans his own arm:** readable: the barber is whole, upright at the counter, with bristles on his
  forearm and hair falling, and the boy's open mouth turned to it. Without the strokes moving it lands as a picture,
  not a gag (#10).
- **Never the face:** clear. 06r2 shows the brush carried past him, 07r1 shows it back on the counter, and the face is
  as hairy as before.
- **Too long:** the hope stretch 5.3 to 13.1. **Too short:** the stunned beat 06r1, and the ending close for a "long
  hold" reel.

## What is good (do not break it)

- The hard cuts 04Wr2 to 05r1 and 05r1 to 06r1: the snap is right for the reveal.
- The opening pace (0.7 to 0.8 s per pose) is fast and funny, and frame 0 is a strong first picture.
- The 08r1 brimming eyes and the 08r2 hurt side look at the barber bent in beside him: cute and hurt, not pitiable.
- The loop: 08d = 01a at the same zoom, the bed is crossfaded over its head, and the 27.85 snip leads into 0.10. It is
  seamless.
- One continuous zoom per camera group, so pose changes never jump in scale.
- The barber reads stern and absorbed in every wide and never looks at the boy.

## Score: 6/10 for "would a stranger stop, laugh and send it"

The story reads in one watch and the ending is touching. But the laugh needs the strokes to move and the stunned
beat to breathe, and the ghosted dissolves and the brush under the caption make the rough look unfinished.

## Summary

Technically clean: specs, black/freeze/flash, dropouts, -16.2 LUFS / -1.2 dBTP and the seamless loop all pass.
It FAILS on pictures: the 03Wr1 to 03Wr2 brush jump, face-over-face ghosts at 8 dissolves, the 04Wr2 smile, the
brush under Instagram's caption in 06r2 (and 4 more shots), and the 01e eyeline pointing away from the brush.
Fix order: redraw 03Wr2 on the 03Wr1 plate, hard cuts on the same-face changes, the 04Wr2 mouth, lift the brush,
then lower the fan bed and retime the pickup and set-down.
