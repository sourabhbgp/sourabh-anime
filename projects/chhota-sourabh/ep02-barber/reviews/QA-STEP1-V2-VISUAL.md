# QA step 1 v2 (visual + technical): `step1/out/step1-v2.mp4`

Independent QA, 2026-11-28, per `QA-STEP1-V2-VIS.md` and the `reel-qa` skill. Step 1 by design has no lip sync and no
in-betweens; not failed for that. Checked: every frame by script (861), 2 fps contact sheets, every cut as a strip
(6 frames before to 12 after), every shot's middle frame at full size with the Instagram UI zones drawn on it, the
dissolve mid-frames on faces at full size, hands and the ending tears at full size, the loop seam, loudness, and every
SFX located in the mix (high band above 6 kHz for the snips, broadband for the rest). Not done: listening by ear (no
playback here), so voices in the room bed, an audible loop and clicks are measured, **not heard**.

## Verdict: FAIL (narrow)

One continuity break and two majors; all small fixes. The v1 picture fails are fixed except the ending's
same-face dissolve. New in v2: the 03r1 counter fix put the brush on a **pale stone** counter, while every wide
shows it on **brown wood** (a regression from the safe-zone edit). The technical side is clean apart from the
loudness, which is below the brief's -16 LUFS by the builder's documented choice.

## 1. The v1 fails, re-checked

| v1 item | Was | v2 | Status |
|---|---|---|---|
| Visual #1 / Cont 03Wr2 | brush jumps inside the two-shot | 03Wr2 is drawn on the 03Wr1 plate: brush centre-front, same chair, same barber; only the head turns up to his face; hard cut 8.0 s, single-frame change, no ghost | FIXED |
| Visual #2 | same-face dissolves at 04Wr1>04Wr2, 06r1>06r2, 08r1>08r2 | 04Wr2 (12.3) and 06r2 (18.5) are now clean hard cuts. 08r1>08r2 (24.1) became a 10-frame dissolve: four eyes and two noses still show for about 6 frames (24.03 to 24.20) | 2 of 3 FIXED; 08r1>08r2 NOT fixed (issue 2) |
| Visual #3 | opening pose dissolves, 08r3>08d | 0.8, 1.6, 2.3, 3.1 and 28.1 are single-frame hard cuts (frame diff 6 to 9 at the cut, 0.9 either side) | FIXED |
| Visual #4 | 04Wr2 smile | mouth flat and sealed, cheeks a little full, eyes wide (full-size crop) | FIXED |
| Visual #5 | brush under the caption | bristles now end about y 1500 (03Wr1/03Wr2/04Wr1 1517, 06r2 1494, 07r1 1367, 04Wr2 1150 to 1400); red handles still 1500 to 1740 | FIXED for the point of the shot (handles under the UI accepted, minor) |
| Visual #6 | 01e eyes to picture-right | both irises in the lower-left corners, toward the brush | FIXED |
| Visual #7 | pickup and set-down late | pickup click lands 12.32 (cut 12.30); set-down knock 19.95 (07r1 dissolve 19.77 to 20.03) | FIXED; but the set-down has a pre-click at 19.51 (issue 6) |
| Visual #8 | bed too loud | bed down 8 dB; snips now +30 to +42 dB over the bed above 6 kHz, broadband +4 to +14 | FIXED |
| Visual #9 | off-screen snip 26.5 | moved to 27.4 (08r3, still no scissors on screen), soft | Same; accepted (off-screen work) |
| Visual #10 | strokes over a still brush | still still | By design: step 2 |
| Visual #11, #12 | pacing | 03r1 1.5, 03Wr1 1.2, 06r1 1.8, 08r1 2.6, 08r2 2.2 | FIXED |
| Visual #13 | 03Wr2 brush cut by the edge | comes free with #1 | FIXED |
| Visual #14 | scissors grip in the button zone | opening focus x 0.47; the grip still touches x 940 at y 860 to 960 | Minor, unchanged |
| Visual #15 | no scissors on the 05r1 counter | not done | Minor, open (issue 9) |
| Visual #16 | soft lines | frames upscaled to 1188 px before framing; lines are crisp at full size | FIXED |
| Cont 06r1/06r2 hand | pale hand | the carrying hand in 06r2 is the barber's tan with the blue check cuff | FIXED |
| Cont 07r1 | brush lands away from its spot | set down directly in front of the boy, right hand round the base, left hand (kada) on the scissors | FIXED |

## 2. Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 28.700 s = `timing.json` total 28.7 (861 frames). Silent copy: video only, 28.7 s. PASS |
| blackdetect (d 0.2, pix 0.10) | none. PASS |
| freezedetect (n 0.003, d 1.5) | none. Every shot drifts (first-to-last frame diff 19 to 41 per shot; 08d 6 over 0.6 s). PASS |
| flicker_scan.py | 861 frames, 0 flash frames. PASS |
| dropout_scan.py | 861 frames, 0 suspect frames. PASS |
| Hard cuts | all 10 hard cuts are single-frame changes, no half frame, no pop of zoom inside a camera group. PASS |
| Push edge | no edge or black strip in any frame (crop clamped inside the image). PASS |
| ebur128 | **-22.8 LUFS integrated** (brief: -16), true peak -1.5 dBTP (PASS), LRA 2.6 LU. **FAIL vs target** (issue 7) |
| silencedetect (-45 dB, 1 s) | no silence; the bed runs under everything (the one 10 ms reading at -66.7 dB is the last AAC packet at 28.70, not a dropout). PASS |
| Loop seam | frame 860 to frame 0 diff 1.12 (frame 0 to 1: 1.10): seamless; bed last 0.2 s -25.7 dB vs first 0.2 s -23.7 (the first snip is at 0.10). PASS |
| Repeating sound | the 18 snips rotate 7 different snip takes (each used 2 or 3 times, never back to back at the same level); the room bed is one unbroken 28.7 s stretch of the recording. No audible loop by measure. PASS (not heard) |
| check_framing.py | not applicable (it reads HyperFrames HTML; this build is Python). Max zoom 1.10. |

## 3. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 3.9 to 6.8 (02, 03r1) against 6.8 on (03Wr1, 03Wr2, 04Wr1, 04Wr2, 07r1, 05r1 foreground) | **critical** (continuity break by the rubric) | set continuity | The brush stands on a **pale stone/cream counter** in 02 and in 03r1 (the strip the v2 edit added at the bottom of 03r1), then on a **brown wood counter** in every wide, 1.5 s later and through the dissolve at 6.8 (both surfaces visible at once). The brush itself also changes shape: a tall waisted handle on a wide foot in 02, a short stubby handle from 03r1 on. Frames: `step1` frame 138 (02), 182 (03r1), 222 (03Wr1). | Recolour the counter strip in S1-03r1 to the brown wood of S1-03Wr1 (colour and grain only, brush untouched). Then either recolour the 02 counter top to the same wood, or accept 02 as the boy's view of the far end of the counter (it also shows the shop front behind the brush, which the wides put at picture-left). The brush shape in 02: match the 03Wr1 brush, or leave it (smaller, it reads as the same red brush at phone size). |
| 2 | 23.93 to 24.23 (08r1 > 08r2, frames 718 to 727) and 26.23 to 26.33 (08r2 > 08r3, frames 787 to 790) | major | transition | Two drawings of the same close face dissolve into each other: four eyes, two noses and the barber's head fading through the boy's hair for 4 to 6 frames each (mid-frames 723 and 789 at full size). The 10-frame dissolve made 24.1 softer, not clean; 26.3 was never changed. | Step 1: hard cut at both (as done for the opening; the head stays in place, so a cut reads as the look changing). Step 2: change inside a blink (lids shut on the last frame of 08r1 and 08r2, open on the next drawing). |
| 3 | 18.5 (06r1 > 06r2) | minor | cut | The new hard cut is a jump cut: the boy's head jumps about 180 px to the right at the same size, and the barber's head slice at the right edge vanishes. Better than the ghost it replaced. | Accept for step 1. In step 2 bridge it: 06r2's head position redrawn on the 06r1 plate (head turns down in place), or 2 to 3 in-betweens of the head turning down. |
| 4 | 6.8, 9.5, 11.1, 19.9, 21.5 | minor | transition | 8-frame dissolves between different set-ups lay one face over another for 3 to 4 frames: the close 03r1 eyes over the wide boy (6.8), the barber's big face over the boy in the wide (11.1, worst), the barber's head through the boy's hair (21.5). Readable as a soft dissolve at phone speed. | 11.1: shorten to 4 frames or hard cut (the barber close to the wide is a reaction cut). The rest: keep (he prefers soft joins). |
| 5 | 13.40 (04Wr2) | minor | SFX cause | A clink inside the room recording (source 705480 at 49.4 s), +17 dB over the bed above 3 kHz, while nothing on screen moves. It may pass as the barber's grip on the brush. | Dip the room bed 12 dB from 13.38 to 13.43 (10 ms fades), or take the room bed from 37.0 s instead of 36.0 so the clink falls elsewhere (re-check the new position). |
| 6 | 19.51 (06r2) | minor | SFX sync | The set-down sample starts with a sharp click (+40 dB over the bed above 6 kHz) 0.4 s before its knock, while the brush is in mid-air in 06r2. Reads as the brush touching something that is not there. | Start the set-down cut at the knock (source 637747 from about 0.47 s instead of 0.095) and place its onset at 19.92, so only the knock plays as 07r1 resolves. |
| 7 | whole reel | minor (documented) | loudness | -22.8 LUFS integrated against the brief's -16. The builder stopped there so the limiter would not flatten the snips; the song goes on top in Edits. On a phone this rough plays about 7 dB quieter than his posted reels. | For review: fine as is if Sourabh watches with the volume up. For the final: set the song level in Edits so the export lands about -14 to -16 LUFS with the foley still 6 dB or more over the song in the gaps; do not gain this stem to -16 alone (it would need about 9 dB of limiting on every snip). |
| 8 | 5.3 to 6.8 (03r1), 6.8 to 12.3 (wides), 18.5 to 19.9 (06r2) | minor | safe zone | The bristles now sit at or just above y 1500; the red handles and bases (y 1500 to 1740) stay under the caption. The point of each shot (a white brush head) is visible. | Accept. A full lift would mean redrawing the wides with a lower counter. |
| 9 | 13.9 to 16.7 (05r1) | minor | prop continuity | 04Wr2 leaves the scissors on the counter, 07r1 finds them there; the counter strip across the bottom of 05r1 is empty. Possibly another stretch of the counter. | Add the scissors lying flat at the right end of the 05r1 counter strip, or leave it (nobody looks down there during the punch). |
| 10 | 0.0 to 3.9 | minor | safe zone | The scissors grip and the fingers still touch the right-side button zone (x 940+, y 860 to 960). Not the point of the shot. | Optional: open focus x 0.45. Must stay equal to the "end" group's focus so 08d still loops onto frame 0. |
| 11 | about y 1820 in 03Wr1, 03Wr2, 04Wr1, 04Wr2, 07r1 | minor | artefact | A faint horizontal smear in the counter grain where `pad_counter` filled the shadows (the builder noted it). Under the caption. | Leave it, or blur the fill band 2 px along x. |
| 12 | 13.9 to 16.7 (05r1) | minor (step 1 by design) | punch | The three strokes play over a still brush. Measured: they land 14.39, 15.19, 15.64 (peaks), clearly over the bed (+14 to +23 dB). The picture is the right one: brush in his RIGHT hand on his LEFT forearm (kada and red thread on that wrist), hairs falling, boy's mouth open toward him. | Step 2's first in-between job: the brush moves along the forearm on each stroke. |

## 4. Hands, sides, props, faces (full size)

- 03Wr1/03Wr2: LEFT hand (kada, picture-right) lifts the lock, RIGHT hand cuts; the barber looks at the hair, never at
  the boy. In 03Wr2 the boy looks up at the barber's face, mouth small and closed, no smile, picture-right eye brown.
  PASS.
- 04Wr2: brush in a full right fist, four fingers and the thumb; kada and thread on the hanging left wrist; scissors
  on the counter. Mouth flat. PASS.
- 05r1: see issue 12. Five fingers on each hand. PASS.
- 06r2: tan hand with the check cuff, thumb over the handle, fingers round it; the boy's head and eyes follow it down,
  face as hairy as before. PASS.
- 07r1: right hand round the brush base on the counter in front of the boy, left hand (kada) on the scissors. PASS.
- 08r1, 08r2, 08r3: a glossy pool on each lower lid, nothing falling, cheeks dry; 08r2's side look is wounded, not
  sassy; the barber bends in and looks only at the hair. PASS.
- The brush never touches the boy; the barber never looks at his face. PASS.
- No text, no private data, no em-dash on screen. PASS.

## 5. Say-see

No dialogue; nothing to sync.

## 6. SFX table (cue, measured, picture)

| Cue | t | Measured | On screen | Verdict |
|---|---|---|---|---|
| snip x4 | 0.10, 0.95, 2.45, 3.35 | on cue (0.10, 0.95, 2.46, 3.36), +40 dB HF | scissors at the forehead | OK |
| blow | 1.72 | 1.78 | 01c puffed cheeks (1.6 to 2.3) | OK |
| snip_soft | 6.30 | 6.30 | 03r1, scissors top right | OK |
| snip x6 | 7.15 to 10.55 | all within 0.01 | 03Wr1/03Wr2 cutting, 03g1 scissors | OK |
| snip_soft | 11.55 | 11.55 | 04Wr1 cutting | OK |
| pickup | 12.27 | 12.32 | cut into 04Wr2, brush in hand | OK |
| (bed clink) | none | 13.40 | 04Wr2, nothing moves | issue 5 |
| stroke x3 | 14.25, 14.95, 15.65 | 14.39, 15.19, 15.64 | brush on his own forearm (still) | right picture, motion in step 2 |
| setdown | 19.515 | click 19.51, knock 19.95 | 06r2 brush mid-air, then 07r1 on the counter | knock OK, click issue 6 |
| snip_soft x2 | 22.10, 23.00 | on cue | 08r1 scissors | OK |
| snip_soft | 24.70 | on cue | 08r2 scissors | OK |
| snip_soft | 27.40 | on cue | 08r3, no scissors (off-screen) | accepted |
| snip_soft | 28.25 | on cue | 08d = 01a, scissors | OK, leads into the loop |

## 7. Holds, as a stranger at phone size

- **Holds:** opening 3.9 s, five poses at 0.7 to 0.8 s: fast and funny. Hope 3.9 to 12.3 (8.4 s, seven shots): quiet,
  no longer drags; the head-up look in 03Wr2 (1.5 s) and the barber close (1.6 s) give it a shape. Punch 05r1 2.8 s,
  stun 06r1 1.8 s: right. Ending close 21.5 to 28.1 (6.6 s on three drawings): long enough for the brimming eyes now;
  re-judge with the song.
- **Hair on his face:** yes, from frame 0; the nose tuft and the blow read in one watch.
- **He wants the brush:** yes: the eyes slide to it (01e now points the right way), the insert, then his stare.
- **The barber cleans his own arm:** readable, but small in the frame and still; it lands as a picture, not a laugh,
  until the strokes move (step 2).
- **Never the face:** clear: carried past him (06r2), back on the counter (07r1), face still hairy.
- **Too long / too short:** nothing too long now. The barber in 05r1 is a quarter of the frame wide; the gag would hit
  harder if the step 2 version pushed in on the arm during the strokes.

## 8. What is good (do not break it)

- The two-shot 03Wr1 > 03Wr2 on one plate: the head-up look at a man who does not look back is the best frame of the
  hope section.
- Every same-plate pose change is now a clean hard cut; the opening has real comic snap.
- The hard cuts 04Wr2 > 05r1 > 06r1: the snap sells the reveal.
- The ending: dry-pooled tears, the wounded side look with the barber's face right beside him, the loop onto 01a at
  the same zoom with the bed crossfaded and a snip leading in.
- Sharper frames (1188 px upscale), one continuous drift per camera set-up, snips exactly on their cues.

## 9. Score: 6.5/10 for "would a stranger stop, laugh and send it"

The story now reads cleanly in one watch and the ending is touching. The laugh still waits on the strokes moving and
the song arriving; the counter jump and the ending ghost are what a sharp viewer would catch.

## Summary

v2 fixes almost every v1 fail: the 03Wr2 plate, hard cuts, the smile, the eyeline, the brush lifted above the caption, the
hand colour, the brush's landing spot, SFX timing and the bed level all check out. It fails narrowly on a counter
that is pale stone in 02/03r1 but wood in every wide, and on the same-face dissolves at 24.1 and 26.3 (four eyes).
Fix those three, trim the set-down's pre-click, and step 1 is ready for Sourabh; loudness is -22.8 LUFS by choice, settle it in Edits.
