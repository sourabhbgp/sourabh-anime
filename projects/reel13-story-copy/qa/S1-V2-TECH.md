# Reel 13 Scene 1, step 2 v2: technical QA (Reviewer T)

Render: `s1anim/out/s1-step2-v2.mp4`. Checked 2026-12-02 against the `reel-qa` checklist, every frame dumped (840).
Frame numbers count from 0 at 30 fps (frame 500 = 16.67 s).

**Verdict: FAIL.** 2 continuity breaks (critical), 7 majors, 10 minors. Nothing is blank, frozen or flashing, and
the sound is clean. The fails are in the picture: props and costume change between shots, the son's lip flap can't be
seen on a phone, and the bully's laugh and turn pop and shimmer.

## Issues (by time)

| # | Time or shot | Severity | Problem | Where in frame | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.18 and 0.54 (shot 01) | major | Two clip-flick sounds play, but the hands never touch the side clips. Both hands sit on the lid's top corners from 0.0 to 1.0 s. The drawings change on frames 5 and 16, but no unclip can be seen. | Side clips at about x 40 and x 1040, y 1000 to 1100; hands at the top corners | Draw 2 to 3 drawings per clip: a thumb moves down onto the clip and flicks it at 0.18 (left) and 0.54 (right), then goes back to the lid. Or cut both clip sounds and let the lid lift alone. |
| 2 | 0.53 to 1.00 (shot 01) | minor | The roti and aloo texture "boils" on every new drawing (patch difference about 10 to 15 on drawing frames vs about 5 from the push alone). Each in-between redraws the whole plate. | Food in the box, y 950 to 1150 | Paste only the hands and lid region of each in-between onto the one locked plate, so outside the moving region the pixels match exactly. |
| 3 | 1.04 vs 1.13 (shot 01) | minor | The lid-lift transient (1.04) comes 3 frames before the lid visibly leaves the box (1.13). | Lid edge | Slide the lid_lift cue +0.08 s, or start the lift drawing at frame 31. |
| 4 | 1.47 to 1.53, frames 44 to 46 (shot 01) | major | The lid floats with no hands: the right hand leaves at 1.40, then the lid rises off the top edge alone in 4 frames. Frame 44 also has a hard straight horizontal seam under the lid, where dark table meets the cloth fringe (a paste box edge). Frame: `scratchpad/t/s01c.png`, 3rd panel. | Top third, y 0 to 300 | Keep both hands on the lid until it is out of frame (the fingertips are the last thing to leave). Redraw frame 44's under-lid strip from the 01b plate so the paste edge is gone. Slow the exit to 6 to 8 frames. |
| 5 | 1.72 (dissolve 01 to 02) | minor | A metal clink (fx peak -10 dB) plays when nothing is touching steel: the lid left frame at 1.53. | Sound only | Trim the lid_lift cue to end before 1.6, or fade its tail. |
| 6 | Shots 02, 03, 04, 05, 06 | **critical** (continuity) | The tiffin lid changes state between shots. Shot 01: lifted off. Shot 02 wide: no lid anywhere on the desk. Shot 03: a separate flat lid lies on the desk to the left of the box. Shot 05 wide: no lid. Shot 06 insert: the lid stands up, hinged, behind the box. | Frames 100, 260, 500, 650 (`scratchpad/t/shots.png`) | Pick one state and use it in every shot. Recommended: lid off and flat on the desk to the box's left (as in 03), added to the wides 02 and 05 (small, left of the tiffin on the checked cloth). Redraw the 06 insert with the lid lying flat at the top-left edge instead of upright. |
| 7 | Shot 03 vs 02, 04, 05 | **critical** (continuity) | Backpack straps (navy, over both shoulders) are on the boy only in shot 03. In 02, 04 (his shoulders are in the foreground) and 05 his shirt has no straps. | Shoulders, frame 260 vs 100 / 400 / 500 | Remove the straps from the 03 plate (shirt only, matching the 02 plate), or add them to every shot. Removing is one plate edit. |
| 8 | 7.79 to 11.79 (shot 03) | major | The son's lip flap is too small to see at phone size. Every mouth shape (a short line, a tiny dark dot, a small oval) is about 10 to 25 px wide on a 1080 frame, about 4 pt on a phone. A quarter-size frame diff finds no mouth change at all. The timing is right (opens at 8.03, 8.73, 8.93, 9.13; 10.43, 10.93, 11.03), but nobody will see it. He also stays closed under loud "Mummy" (8.23 to 8.53) and "hai" (11.33 to 11.53). Strip: `scratchpad/t/m03.png`. | Mouth at about x 500 to 600, y 900 to 980 | Make a bigger mouth set for this face: open shapes at least 35 to 45 px wide, with a dark inside and a visible lower lip, still small and sad (no teeth). Open on each vowel: "Mum-my ne ba-na-ya hai", "Sach mein ach-chha hai". Check the strip at phone scale (0.36x). |
| 9 | 15.47 to 15.60 (dissolve 04 to 05) | minor | A 4-frame dissolve shows the bully's big close-up face ghosted over the wide for 0.13 s. That is too short to read as a soft transition, so it reads as a glitch. | Whole frame | Make it a hard cut, or a dissolve of 8 frames or more. |
| 10 | 15.63 and 17.00 to 17.33 (shot 05) | minor | The laugh mouth opens 5 frames before the laugh sound (15.80). It stays wide open for 10 frames after the laugh ends (17.00). | Bully mouth, x 770 to 890, y 760 to 850 | Shift the laugh drawings +0.17 s, and close to the grin at 17.03. |
| 11 | 16.67 to 17.30, frames 500, 503, 508, 511, 516, 519 (shot 05) | major (part-warp) | Behind the laughing bully, the classroom jumps between two versions on each laugh drawing: the two seated kids, the wall and the blackboard edge shift down and back. The dropout scan flagged 500 to 502 and 508 to 510. Strip: `scratchpad/t/bg05.png`. | Background between the two boys, x 400 to 880, y 640 to 870 | Each laugh in-between must carry the plate's own background. Re-composite the bully's head-back drawings over the locked 05a plate with a tight mask (head and shoulders only). |
| 12 | 17.53 to 18.20 (shot 05 turn) | major | The turn pops. From 17.53 to 17.60 he goes from facing camera, both arms on the desk, to a narrow profile in one frame: both arms vanish and the body shrinks about 25%. Then the shirt flickers between colours: blue-grey at 17.60 to 17.77, white at 17.80 to 17.93, blue-grey at 18.00 to 18.13, white from 18.20. Strip: `scratchpad/t/s05t.png`. | Bully, x 380 to 1080, y 560 to 1240 | Add 3 to 4 in-betweens across 17.53 to 17.70: the shoulders rotate and the arms slide off the desk. Colour-match every turn drawing's shirt to the 05a/05b white, matching the grade to the plate, before compositing. |
| 13 | 16.55 to 20.10 | major | The "class joins the laugh" sound (class_laugh cue) plays, but no kid on screen laughs. The background kids in 05 sit still with their backs to camera. | Background kids | Either turn 2 or 3 background kids' heads and shake their shoulders on the laugh (2 drawings each), or drop the cue to a far, barely heard titter at least 18 dB under the bully. |
| 14 | 20.13 to 22.13 (shot 06) | major | (a) Push 1's scrape sound peaks at 20.50 to 20.63 and runs to 20.80, but the fingers stop at 20.47: a 0.33 s tail over a still hand. (b) A third push at 21.03 to 21.43 has no sound. (c) The "scraped" pale patch on the roti grows and shrinks between drawings (big at 20.53, small at 20.80, big at 21.33, small at 21.60). A scrape can only grow. Strip: `scratchpad/t/h06.png`. | Fingers and roti, x 0 to 600, y 400 to 1200 | Keep only two pushes, matching the plan and the sound: move the 21.03 drawings to 21.78. Hold each push drawing until its sound ends (20.80, 22.28). Make the pale patch only grow: each drawing keeps the previous drawing's patch and adds to it. |
| 15 | Shot 07 vs 02 to 05 | minor | The tube light is warm yellow in 02, 04 and 05 and cold white in 07. The same room has a different light. | Ceiling light, y about 300 | Grade the 07 tube warm, or note the change as an intended mood shift. |
| 16 | 11.77 to 15.47 (shot 04) | minor (safe zone) | The boy's hand and his tiffin (the counter-beat in this shot) sit under the caption zone (y > 1500). | Bottom 420 px | Lift the framing about 120 px (focus y 0.35 to 0.40), or accept it, since the bully's face is the point of the shot. |
| 17 | 22.83 to 28.0 (shot 07) | minor (safe zone) | The right-edge laughing kids and the bully's tricolour tiffin (about x 976, y 1032) sit under the right action-button column. | x > 940, y 900 to 1500 | Shift focus x from 0.40 to 0.45, so the group comes in about 50 px. |
| 18 | Whole scene | minor | Loudness is -15.0 LUFS integrated (target about -14), true peak -1.7 dBTP (pass). | Mix | +0.8 dB master gain at the final reel mix (the limiter has room). |
| 19 | Whole scene | minor | The music is still the placeholder ("At Rest", Kevin MacLeod, CC BY 4.0). | Music stem | Choose the final score before sign-off. If this track stays, put its credit on the caption's last line. |

## Top fixes in order

1. **Lid continuity (#6):** one lid state in every shot (flat on the desk left of the box). Add it to 02 and 05, and redraw it lying flat in 06.
2. **Backpack straps (#7):** remove them from the 03 plate.
3. **Shot 05 laugh and turn (#11, #12):** composite the laugh drawings over the locked plate (no background jump). Add 3 to 4 turn in-betweens, and colour-match the shirt.
4. **Son's lip flap (#8):** a larger mouth set that reads at phone size, opening on every vowel of both lines.
5. **Shot 06 pushes (#14):** two pushes only, timed to the two scrape sounds, and a scraped patch that only grows.
6. **Shot 01 lid exit and clips (#4, #1):** keep the hands on the lid until it leaves frame, fix the frame 44 seam, and draw thumbs flicking the clips (or cut the clip sounds).
7. **Class laugh (#13):** show a few kids reacting, or drop it to a faint far titter.
8. Then the minors: the dissolve length (#9), laugh timing (#10), food boil (#2), light grade (#15), safe-zone nudges (#16, #17), and +0.8 dB loudness.

## Say-see table

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 3.18 to 6.16 | Abey... tera khaana jala hua kyun hai? | 02 wide. The bully's mouth opens at 3.30, closes for the "..." pause (3.97 to 4.37, voice -45 dB), and opens again at 4.43. The tail (5.53 to 6.16) plays over 03, where his head is in the foreground and his mouth can't be seen. | MATCH (mouth small in the wide but clearly drawn) |
| 8.07 to 9.37 | Mummy ne banaya hai. | 03. The son's mouth timing fits. | MATCH on timing; FAIL on phone-size visibility (#8) |
| 10.37 to 11.72 | Sach mein achha hai. | 03. Opens at 10.43, 10.93 and 11.03; closed under "hai" (11.33 to 11.53). | MATCH on timing; FAIL on visibility and the closed "hai" (#8) |
| 12.30 to 15.65 | Toh teri mummy ka khaana... bahut bekaar hoga. | 04. Opens at 12.37. Changes every 0.1 to 0.3 s; closes in the gap at 14.03 to 14.10. The foreground boy's mouth stays still. | MATCH |
| 15.80 to 17.00 | (laugh) | 05. The laugh mouth opens at 15.63 and stays open until 17.33. | EARLY 0.17 s, plus a 0.33 s overhang (#10) |

Events: a visual change every 2 to 3.5 s holds throughout. Shot 03 7.57 to 9.60 is the longest stretch with only a
tiny mouth moving (2 s), and it passes only if fix #8 lands.

## SFX table

| Cue | Sound peak | Visual event | Offset |
|---|---|---|---|
| clip_left | 0.18 | Drawing changes on frame 5 (0.17); no hand at the clip | 0 frames, but no visible cause (#1) |
| clip_right | 0.54 | Drawing changes on frame 16 (0.53); no hand at the clip | 0 frames, no visible cause (#1) |
| lid_lift | 1.04 | Lid visibly leaves the box at 1.13 | Sound 3 frames early (#3) |
| (lid tail) | 1.72 | Nothing: lid already out of frame | No cause (#5) |
| class_laugh | 16.55 to 20.10 | No kid reacts | No cause (#13) |
| push_burnt_1 | 20.13 onset, 20.50 to 20.63 peak, end 20.80 | Fingers move 20.07 to 20.47 | Onset OK, tail 10 frames over a still hand (#14) |
| (none) | none | Fingers push 21.03 to 21.43 | Silent move (#14) |
| push_burnt_2 | 21.80 onset, 21.85 peak | Fingers move 21.77 to 22.03 | MATCH |
| far_group_laugh_burst | 25.23 | Group heads change at 25.13 | Picture 3 frames early, OK |

## Scripted results

- ffprobe: 1080x1920, 30 fps, H.264 High yuv420p, AAC LC 48 kHz stereo, 28.000 s, 840 frames, both streams start at
  0.000. Matches `timing-s1.json` (28.0).
- blackdetect (d=0.2, pix_th=0.10): none. freezedetect (n=0.003, d=1.5): none.
- flicker_scan: 840 frames, 0 flash frames.
- dropout_scan: 6 suspects (500 to 502, 508 to 510). All real: the background jump behind the laugh (#11).
- ebur128: -15.0 LUFS integrated, LRA 10.3 LU, true peak -1.7 dBTP. Mix wav alone: -14.9 LUFS.
- silencedetect (-45 dB, 1 s): none. The rain and room bed stay under every pause, with no digital silence.
- Full decode (`ffmpeg -v error`): no errors.
- check_framing.py: "ok (all camera scales <= 1.1)". It only reads camera scales; build.py's MOVE table tops out at
  1.06, which agrees. The safe-zone sheet (`safe_zone_sheet.sh`) is clean except #16 and #17. There is no text or
  overlay in the scene.
- Cuts: the hard cuts at 5.53 (frame 166), 11.80 (354) and 19.93 (598) are single-frame and clean, with no leftover
  strip. The dissolves are at 1.67 to 1.77 (01 to 02), 15.47 to 15.53 (04 to 05, too short: #9) and 22.80 to 22.87
  (06 to 07). The end fade runs from 27.6.
- Background stability, per-shot patch diffs: 02, 03, 04 and 07 are stable. 05 jumps 6 times (#11).
- QuickTime end-to-end playback: not done, because this was a headless review. The full decode and the 840-frame dump
  show no frozen picture.

## What is good (keep it)

- The boy's RIGHT eye is gold on picture-LEFT in every shot (02, 03, 04, 05, 07 checked).
- The bully's lip sync in 02 and 04 is well timed, closes in the pauses, and uses one mouth set per shot. Only the
  speaker's mouth moves.
- The rain overlay is masked: no streaks cross the boys' hair (02, 03 and 05 checked at full size).
- The sound is clean: no clicks, dropouts or cut words, the bed is continuous, and the music sits about 20 dB under
  the voices. There is no music in the hook (it enters on the cut to the wide).
- The hard cuts are clean, there are no black or flash frames, and the camera pushes are smooth and gentle (max 1.06).
- The far group's laugh burst lands on its picture (25.13 vs 25.23).

## Score: 4/10 (technical)

Nothing is broken at file level, but the two continuity breaks, the shot 05 shimmer and pop, and the invisible son
lip flap are all things a viewer would notice on a phone.
