# S1 step 2 v3: technical QA (Reviewer T, 2026-12-02)

Render: `s1anim/out/s1-step2-v3.mp4`. Checklist: `reel-qa` skill, run in full. Frame numbers are 0-based at 30 fps
(frame n = n/30 s). Evidence crops are in the scratchpad (temporary):
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel13/fa3d0fe8-5ee3-4722-b616-dd3d2360b9c5/scratchpad/qaT/`
(`lip02c.jpg`, `lip02d.jpg`, `lip03.jpg`, `lip04face.jpg`, `s05bully.jpg`, `s01d.jpg`, `cut*.jpg`); every finding
can be rebuilt from the frame numbers below.

**Verdict: FAIL** (0 critical, 5 major, 9 minor; no MISMATCH, no confirmed continuity break). It fails on the
"more than 3 majors" rule. All five majors are drawn-motion problems (pops and lip flap); the file, sound and timing
are clean.

## Issues

| # | Time (frames) | Sev | Category | Problem | Where in frame | Exact fix |
|---|---|---|---|---|---|---|
| 1 | 4.77 to 5.03 (143>144, 146>147, 150>151) | major | pop | The bully's "jala" head tilt in shot 02 is three hard jumps with no in-betweens. The first jump moves the whole head about 50 px (at 1080) down-left in one frame. On a phone it reads as the head twitching. | Bully's head, centre-right | Ease the tilt over 8 to 10 frames: 2 in-betweens per step (or one smooth eased transform of the head layer from 4.75 to 5.05). Keep the mouth set on the moved head. |
| 2 | 17.27 > 17.33 (518>520), then 524, 528, 530 | major | pop | The bully's turn away in shot 05 jumps from facing front (eyes shut smile) to a 3/4 back pose in one frame: torso, arm, legs and head all change at once. The next steps hold 2 to 4 frames each. The plan asked for 4 to 6 in-betweens from 15.7 to 18.0. | Bully, centre-right, whole body | Draw 3 to 4 in-betweens between drawings 518 and 520 (head turning first, then the shoulders, then the legs swinging) and spread them from 17.1 to 17.9 on 2s. |
| 3 | 7.79 to 9.41 and 10.29 to 11.79 (frames 234 to 354) | major | lip sync (phone size) | The timing is right but the boy's mouth set is tiny: a closed line, a small dot and a small oval, about 15 to 20 px wide at 1080. At phone size his mouth hardly changes while he says "Mummy ne banaya hai" and "Sach mein achha hai". This is the ep 01 failure the skill names. | Boy's mouth, upper centre | Use a bigger mouth set from the same sheet: at least 3 shapes (closed, half, open), the open one about twice the current height, opening on each vowel (Mum-, ba-, -ya, Sach, ach-, hai). Keep the line closed in the 9.47 to 10.27 silence (it is already correct there). |
| 4 | 12.33 to 12.47 (370 to 374) | major | mouth style | On "Toh", the bully's mouth turns into a round "O" with pink shaded lips, from a different drawing style from the flat line-art smirk mouths before and after it. On a phone the face visibly swaps for a moment. | Bully's mouth, centre | Swap in an "O" drawn in the same line-art style as the shot's other mouths (dark interior, no lip colour), the same width as the smirk. |
| 5 | 5.03 to 5.53 (151 to 165) | major | lip sync | On "...hua kyun hai" the bully holds one open toothy grin for 15 frames while the voice runs on. A mouth that stays still under speech fails. | Bully's mouth, centre-right | Alternate 2 or 3 shapes from shot 02's set on the syllables (hu-, -a, kyun, hai); close it on the hard stop at 6.1 (which falls in shot 03, where his mouth is not seen). |
| 6 | 1.17 > 1.20 (35>36) | minor | pop | When the lid separates, the tiffin box underneath is redrawn: its rim appears and its top edge shifts about 10 px in one frame. | Tiffin box under the lid, centre | Keep the box pixel-identical from 01a and only move the lid layer (or add one in-between drawing at frame 36). |
| 7 | 0.00 to 1.17 | minor | logic | The "closed" tiffin already shows the burnt roti and aloo: the lid plate covers only the top 60% of the box. The lift reads as a slide back, not as opening. | Lower half of the tiffin | Redraw 01a with the lid covering the whole box (food hidden), so the reveal happens on the lift at 1.2 s. |
| 8 | 0.10 (frames 3 to 4) vs SFX 0.18 | minor | SFX sync | The left clip's transient (0.18) lands about 2.4 frames after the left fingers move (0.10). | Picture-left hand | Move clip_left 0.08 s earlier, or hold the finger drawing 2 frames longer. |
| 9 | 1.67 to 1.73, 15.40 to 15.53, 22.80 to 22.87 | minor | transition | The dissolves are 3, 5 and 3 frames long. The plan asks for 6, 4 and 6. At 3 frames they read as a double-exposure blink, not a soft dissolve. | Whole frame | Render the 01>02 and 06>07 dissolves at the planned 6 frames. |
| 10 | 15.37 to 15.70 (461 to 471) | minor | say-see | The bully's mouth closes at 15.37, but the tail of "...hoga" runs to 15.70, through the dissolve into shot 05 (where he is already grinning). | Bully, centre | Hold an open mouth from shot 04's set to frame 463, or start the dissolve at 15.55. |
| 11 | 16.55 to 20.10 | minor | SFX cause | The class laugh has no visible laughers: the background kids in shot 05 are frozen backs of heads. | Back rows, centre | Give 2 or 3 back-row kids a 2-drawing shoulder shake (16.6 to 18.0), or lower class_laugh 4 dB. |
| 12 | 18.50 to 19.93 | minor | dead hold | A 1.43 s hold in shot 05 with only the 1.00 to 1.03 push: nobody moves. It is just under the 1.5 s limit. | Whole frame | Add one blink for the boy (about 19.0) or a small settle of the turned bully. |
| 13 | 7.00 (208>210); 23.80 (715>720) | minor | pop | In shot 03 the boy's hand drops from his mouth to the box in one frame. In shot 07 his hand rises to his mouth in one step. | Boy's right hand | One in-between each (the shot 07 one is tiny at phone size, so fix it last). |
| 14 | 11.77 to 15.47; 22.83 to 28.0 | minor | safe zone | In shot 04, the boy's pinching hand and tiffin sit in the caption zone (y > 1500) and the bully's tiffin stack sits under the right rail. In shot 07, the right side of the group is under the right rail. None of these is the point of its shot. | Bottom and right edge | Nothing needed now. If shot 04 is re-cropped, lift it about 80 px. |
| 15 | whole | minor | loudness | Integrated -15.0 LUFS against the target of about -14. | Audio | Raise the master by +1 dB. The true peak of -1.7 dBTP leaves room; re-check that it stays at or below -1.0. |

No critical issues. I found no confirmed continuity break. The bully's pose changes across 02, 04 and 05 (leaning on
his arms, then sitting back, then upright), but the reference does the same; I noted it and did not fail it. The
action jump at the 02>03 cut (the boy's hand goes from the box to his mouth) also matches the reference.

## Say-see sync

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 3.18 to 6.16 | BULLY: Abey... tera khaana jala hua kyun hai? | Shot 02 wide. The mouth opens on "Abey" (3.27) and closes in the pause (3.87 to 4.43), which is right. The head tilt on "jala" pops (#1) and the grin is held on "kyun hai" (#5). The last 0.6 s plays over shot 03, where his face is not seen. | MATCH (timing); lip flap fails #1 and #5 |
| 7.79 to 9.41 | SON: Mummy ne banaya hai. | Shot 03, the boy's face. The mouth opens at 8.07 with the voice, chewing stops before the line, the mouth is closed in the gap, and the blink at 9.67 to 9.87 is right. | MATCH (timing); too small at phone size (#3) |
| 10.29 to 11.79 | SON: Sach mein achha hai. | Shot 03, the same. | MATCH (timing); #3 |
| 12.22 to 15.70 | BULLY: Toh teri mummy ka khaana... bahut bekaar hoga. | Shot 04. The mouth changes on the syllables and closes in the dips (12.53, 14.07, 15.00), which is good. The "O" changes style (#4) and the tail falls on the dissolve (#10). | MATCH; #4 |
| 15.70 to 17.37 | BULLY: (laugh) | Shot 05. The laugh mouth opens and closes from 16.00 to 17.03, and the closed smile from 17.13 is in the quiet. | MATCH |

The listener never makes the gesture of their own coming line. Visual events come every 2 to 3.5 s throughout.

## SFX on picture

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| clip_left | 0.18 (transient) | Left fingers shift at 0.10 | +2.4 frames (#8) |
| clip_right | 0.55 | Right hand drops to the clip, 0.47 to 0.53 | +1 frame, OK |
| lid_lift | 1.13 | The lid separates from the box at 1.17 to 1.27 | OK |
| class_laugh | 16.55 to 20.10 | No visible laughers (#11) | n/a |
| push_burnt_1 | 20.11 | The finger starts pushing at 20.10; the scraped patch shows from 20.43 | OK |
| push_burnt_2 | 21.78 | Second push: the patch grows 21.63 to 21.90 | OK |
| far_group (talk, tiffins) | 22.40 pre-lap | Group on screen from 22.83 (a J-cut, which works) | OK |
| far_group_laugh_burst | 25.15 | The group drawing changes at 25.13 | OK |

## Scripted results

- ffprobe: 1080x1920, H.264, 30 fps, 840 frames, AAC 48 kHz stereo, 28.000 s (timing-s1.json total 28.0). PASS.
- blackdetect (d=0.2, pix_th 0.10): none. freezedetect (n=0.003, d=1.5, and a stricter n=0.001, d=0.5): none. PASS.
- flicker_scan: 0 flash frames. PASS.
- dropout_scan: 4 suspects (frames 3, 4, 14, 15). All four are the designed clip-hand drawing changes in shot 01, not
  dropouts. PASS.
- ebur128: integrated -15.0 LUFS, LRA 10.4 LU, true peak -1.7 dBTP. Peak in spec; loudness 1 LU low (#15).
- silencedetect (-45 dB, 1 s): no silence. The room bed stays under every pause. PASS.
- Audio vs the mix: the render's audio is sample-aligned to `media/s1/S1-mix.wav` (0-sample offset). PASS.
- Music placeholder in the 300 Hz to 4 kHz band: -29.1 LUFS against the voice at -13.7 (about 15 dB under, as
  briefed). There is no music in the hook (it enters at 1.7). PASS.
- check_framing: "ok (all camera scales <= 1.1)". This reel's scenes are python-built, so the script may not read
  them. I checked framing by eye: the characters stay under about half the frame in the wides. The 03 and 04
  over-shoulder singles are closer, as in the reference.
- safe_zone_sheet: no text or overlays in the scene. Placement issues listed in #14.
- Hands (each distinct drawing at full size: frames 0, 16, 36, 40, 46, 170, 195, 215, 400, 600, 620, 655): five
  digits or plausibly hidden thumbs, no fused or extra fingers, no ghost limbs. Every held object (lid, roti piece)
  has fingers around it. The lid's left hand stays on the lid and leaves the frame edge with it (frames 30 to 46). PASS.
- Eyes: the boy's right eye is gold on the picture left in shot 03 (frames 170, 195, 260) and in shot 04's soft
  foreground (frame 400). PASS.
- Background stability: no part warps. The shot 06 scraped patch is a designed reveal of lighter roti, not a smear.
- The end fade to black lands at 27.93.

## What is genuinely good (keep it)

- The file is clean: no black, frozen, flash or dropout frames, the audio is exactly in sync, and there is no
  silence hole.
- The line timing copies the reference well. Mouths are closed in every pause, and shot 04's syllable flap is the
  best in the scene.
- The SFX land on their pictures (clip right, lid, both pushes, the group laugh burst).
- Hands are correct at full size in every shot, and the gold eye is right.
- Music sits about 15 dB under the voices, with none in the hook.

## Top fixes in order

1. Shot 03: a bigger mouth set for the boy so his lines read at phone size (#3).
2. Shot 05: in-betweens for the bully's turn away, 17.1 to 17.9 (#2).
3. Shot 02: ease the head tilt at 4.77 to 5.03 and flap the mouth on "kyun hai" (#1, #5).
4. Shot 04: redraw the "O" mouth in the shot's own style (#4).
5. Shot 01: a full-cover closed lid and a pixel-locked box under the lift (#7, #6), then the dissolve lengths (#9)
   and +1 dB on the master (#15).

**Score: 6/10** technically. It is clean and well timed, but four motion pops and lip-flap faults would show on a
phone.
