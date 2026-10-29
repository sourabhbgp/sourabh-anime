# QA: out/full-v4-less.mp4, range A (0 to 52 s, frames 0 to 1560), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. I pulled all 1561 frames at full size. Every frame was compared with
full-v3d (8x8-block max difference at 544x960). Outside the two new transitions (1162-1228, 1317-1389) the picture is
v3d to the grain: the largest block difference is 1.8 at 1232, which is encode noise. The hook, S2, S3, S4 and S5's
start are the same frames as v3d, and I re-checked them anyway against the owner's list. Frame numbers are 0-based at
30 fps (time = frame / 30). The s2 mouths logs use the render clock (+26 vs reel frames). Every lip check below was
made on the reel frames.
Evidence: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaA/`
(`t1.jpg` S3 push + dissolve, `t5.jpg` dissolve at 1213/1216/1220 full size, `t2.jpg`/`t3.jpg`/`t4.jpg` S4 push +
fade, `m1x2.jpg` `m2x2.jpg` "Nani ka number... teen baje?" mouth every frame at 2x, `m3x2.jpg` "Aa raha hoon!" every frame at 2x,
`m4.jpg` Y6/Y7 mouth under Mummy's off-screen line, `pd.jpg` patch difference images, `wake.jpg`, `cuts.jpg`,
`hands.jpg`, `s5eyes.jpg`, `raw1559.jpg` (3x) + `x1_1559.jpg` (1x) + `d1559.png` S5 mouth patch, `sz.jpg` + `szsheet.png` safe zones,
`cs0-2.jpg` contact sheets every 15 frames; `f/NNNN.jpg` = frame NNNN).

## 1. Verdict: PASS by the reel-qa rubric (0 critical, 1 major, 3 minor, 4 nitpick; no MISMATCH, no continuity break). FAIL by the owner's transition criterion ("no double exposure that shows two faces") unless his approval of the preview covered frames 1213-1220 as they are (issue 1).

The two new transitions do what they should: no drift, nothing uncovered, no jump. Two things still need work. The
S3 to S4 dissolve lays Nani's portrait face over Beta's head and the bedroom poster for about 0.4 s. Both pushes also
stop dead at full speed. Lip flap in S2 is clean on every frame.

## 2. Issues (by time)

| # | Frames (time) | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 1209-1224 (40.30-40.80), worst 1213-1220 | **major** | dissolve (double exposure, face over face) | The S4 portrait fades in exactly where Beta stands. Nani's face sits over S3's wall poster, so the poster's rectangle shows as a box across her cheek and eye (1213, 1216). Beta's head and ear sit right beside her face, and from 1216 to 1220 they are inside her frame. The marigold garland runs down through his body, and S3's plant shows green on her saree (1220-1223). It reads as two faces on top of each other for about 0.4 s (`t5.jpg`, `t1.jpg`). Sourabh approved the preview, so this is his call, but it is the "face-over-face dissolve" he complained about on reel six. | Pick one. (a) End the S3 push on the bright window glass (anchor about 0.93/0.33, z 1.18 -> 1.45) so Beta has left frame before the dissolve. (b) Dissolve through the light: S3 lifts to a warm near-white over its last 8 frames, then S4 comes out of that white, so no frame holds both images at more than about 25% each. (c) Start S4's tilt 250-300 px lower so the portrait enters over the window and not over Beta. Check 1210-1222 frame by frame after. |
| 2 | 1160-1205 and 1316-1355 (38.67-40.17, 43.87-45.17) | minor | camera move | Both pushes use ease-in only (u squared). They speed up all the way to the cut, then the outgoing frame is frozen under the dissolve or fade. The outgoing layer's per-frame motion goes 3.5 -> 0 at 1204/1205 and 6.6 -> 0 at 1354/1355 (the blended frame reads 1.6 and 3.1 because S4 or black is mixed in): the outgoing layer stops in one frame, right as the transition starts. Under a 0.8 s dissolve this reads as a small stutter. | Use an ease-in-out (3u^2 - 2u^3) so the push reaches zero speed on its last frame. Better: keep pushing the held layer through the dissolve and fade (do not freeze `held1`/`held2`; continue z, e.g. 1.18 -> 1.24 over the dissolve) so the camera is still moving as the new image arrives. |
| 3 | 1559-1560 (51.97-52.00), continues past 52 s (range B) | minor | composite (mouth patch tint) | The held-breath mouth (state from 1559) carries a lighter oval of skin around the lips: R/G/B 80.5/76.2/71.6 -> 91.9/82.6/77.3. The cheek 80 px away stays 71/59/52 on both frames. The difference image shows a soft ellipse around the new lips (`d1559.png`). At 3x on the dark graded face it shows as a pale smudge around the mouth (`raw1559.jpg`, top right). At 1x it is faint but readable as a slightly lighter lower face (`x1_1559.jpg`). That is why it is minor and not major, and it is borderline under the owner's "patch colour shows" rule. Same in v3d. | Grade the patch to the face before pasting: match its mean in a ring 6-20 px outside the lip lines to the base frame. Or mask it to the lip lines only (multiply the dark strokes in, as the S6 `_FM` mask does). Check that the mouth-surround mean stays within 2 levels of 1558. |
| 4 | 598-1252 (19.93-41.73) | minor | mix (music level) | M1 ("Nu Flute") is ducked by about 9 dB almost the whole time, not only under speech. The ducker keys on the full mix's peak envelope (`edb`). That envelope sits above -18 through all of S2, because of the ring, cooker, bed and room sound, so the "rise in gaps" never happens. Only 23.5, 28.5 and 36.0-39.5 partly rise. Measured music (v4 minus v3d, aligned): about -37 to -40 dBFS RMS under the lines (speech -13 to -17, so about 22 dB under). In S3, where nobody speaks (36.2-40.2), it is about -36 to -39, below the room bed (-29 to -34). On a phone it will barely register, which works against note 2 ("hardly any music"). The subtraction floor is about -45 dBFS, so these figures are good to about 3 dB. Sourabh auditioned M1 with this same ducker, so this is a design question, not a regression. | Key the duck on the S2 voice clips only (B1, B1B, OP, MU, B2 at their known times, 80 ms attack, 400 ms release). Leave S3 unducked so the flute reaches its planned -27 LUFS there and in S2's pauses (23.3-24.9, 27.8-29.3). Then A/B against the current mix. |
| 5 | 1316-1354 (43.87-45.13) | nitpick | framing (diya push) | The flame does not drift: its centroid x stays 818-846 and y 1048-1148, with the flame flicker in it. But it ends at about 76% of the width, right of centre, beside the charpai leg (`t4.jpg` right, `sz.jpg` right). It is clear of Instagram's button column (bowl x about 665-877). Sourabh's note, "keep the diya centred in the last push", can mean "no drift" (done) or "in the centre of frame" (not done). | Ask him which he meant. If centred: move the anchor from 0.793 to about 0.5 during the push (an eased pan + push) so the flame lands near x 560 on 1354. |
| 6 | 699-718 (23.30-23.93) | nitpick | text duration | The Recents insert comes back for 0.67 s (under the 1.2 s text rule) before the Calling screen. It repeats the screen held for 2 s at 484-543, so it reads. | Optional: hold it 6 frames longer or cut straight to Calling. |
| 7 | 1447 (48.23) | nitpick (carried, qa-full-v3b #1) | expression | Wide-eyes swap: pupils still point picture-right, away from the door at upper left. The skin lift around the eyes that v3b reported now measures at most +1/+2/+3 levels on the upper cheek just outside the eye (64/54/46 -> 65/56/50), which is not visible, so that half of #1 looks fixed. | Optional: pupils up-left toward the door. |
| 8 | 597/598 (19.93) | nitpick (approved, unchanged) | cut | Hook to S2 is a straight cut-in on the same drawing and angle at about 1.3x (a mild jump cut). It works because the ring carries over. | None needed. |

## 3. The two new transitions, frame by frame

- **S3 push 1160-1204:** a smooth eased zoom 1.00 -> 1.18 with no steps (per-frame motion rises 0.7 -> 3.5). Beta
  stays fully in frame (head y about 290, hands y about 340, below the 230 top bar), and nothing is uncovered at the
  edges. The lit phone on the bed goes dark at 1161, as in v3d.
- **Dissolve 1205-1228:** linear, 24 frames, from a frozen 1204 to S4's opening tilt (which eases in from its own
  frame 7). At 1229 S4 is clean, with no step (residual 4% at 1228). Ghosting is issue 1.
- **S4 push 1316-1354:** a smooth zoom 1.00 -> 1.22 anchored on the flame. No drift (above), and no seam from the
  1307 band swap (diya lit and bag gone on one frame, as approved in v3b). Nothing uncovered.
- **Fade through black 1355-1390:** the S4 hold goes to black by 1372, black 1372-1376 (blackdetect 45.67-46.03 s,
  designed), then graded S5 rises to full by 1390. No pop when S5 arrives (motion 0.3-0.7). S5's first 0.6 s sit
  under black; the shot is a slow static open, so nothing is lost.
- **Sound across them:** the flute fades out under S4 by 41.73. The S4 crickets run 1.2 s under the black. S5's room
  comes in at 45.17 as a J-cut, +10 dB over the fading S4 tail, under a black picture, so it reads as a new place.
  No click.

## 4. Say-see (all lines in range)

| Frames (time) | Words | On screen | Verdict |
|---|---|---|---|
| 0-597 | (hook, no words: door, curtain, flashes, eye, bell) | dream room, then the morning wake | MATCH (unchanged, approved hook) |
| 623-660 (20.77-22.0) | BETA: [gulps] Nani ka number... | Y8 + mouth patch; opens 624 on the onset (623); closed 642-643 on the m/b dip of "number" (641-642); closed 661 | MATCH |
| 661-672 | (pause) | mouth closed all 12 frames | MATCH |
| 673-691 (22.43-23.03) | BETA: teen baje? | opens 673 on the onset (672); closed 685-686 on the b of "baje" (envelope dip 684: 1 frame late, within tolerance); small open 690-691 on the tail; closed 692 | MATCH |
| 719-764 (24.0-25.5) | (ringback tone) | "Calling... Nani" insert, his hand | MATCH |
| 758-830 (25.3-27.7) | OPERATOR (phone): The number you are calling is switched off. | Y5, phone at his ear, mouth closed | MATCH (voice-over on the phone) |
| 849 | (he lowers the phone) | Y5 -> Y6 hard pose swap, phone now on his chest | designed swap, OK |
| 880-1005 (29.33-33.5) | MUMMY (off, kitchen): Sourabh, utho! Kab se phone kar rahi hoon. Jhalar lagani hai! | Y6, then Y7 at 883 (he turns his head toward the call); mouth closed on every frame (per-frame 20x20-block diff of the face box over 868-1025: only the 883 pose swap, every other frame at most 3.6, which is grain; `m4.jpg`) | MATCH (off screen) |
| 1025-1062 (34.17-35.4) | BETA: Aa raha hoon! | Y7 + mouth; opens 1026 (onset 1025), 4 shapes, closed 1064 as the voice ends (1062-1063) | MATCH |
| 1085-1204 | (no words: earbud music, colony) | S3 balcony lights | MATCH |
| 1355-1560 | (no words: room, Mummy's steps starting) | S5 bed, the strip of light under the door appears with feet shadows from about 1470 | MATCH |

Mouth patches: the difference images (`pd.jpg`) between the open and closed states of Y8 and Y7 change only the lip
area. No box, seam, colour edge, misalignment or double mouth. Patches track the camera drift. Every frame of both lines was
viewed at 2x (`m1x2.jpg`, `m2x2.jpg`, `m3x2.jpg`).

## 5. Scripted results

- ffprobe: h264 1080x1920 30 fps, AAC 48 kHz stereo, 153.067 s (4592 frames). OK.
- blackdetect (0-52 s): only 45.67-46.03 (the designed fade through black). freezedetect n=0.003 d=1.5: none.
- flicker_scan: 0 flash frames (whole reel). dropout_scan: 15 suspects; in range only 108-111, the hook's designed
  lightning flash (unchanged since v11.9).
- ebur128 (whole reel): I -14.9 LUFS, true peak -1.4 dBFS. silencedetect -45 dB/1 s in range: only 8.52-10.18, the
  hook's designed near-silence before the eye. No digital zero over 50 ms in 0-53 s.
- Audio vs v3d: identical (within ±0.1 dB per 0.5 s) for 0-22.5 s and 40-45 s. It changes only where the M1 music is
  added (23-40 s) and at the 45.17 bridge. The hard transient at 7.441 s builds over 8 ms: a sound onset in the
  approved hook, not a click.
- check_framing.py: "framing gate: ok (all camera scales <= 1.1)". Safe-zone sheet 0-52 s (`szsheet.png`): no text,
  face or key action in red. The Recents and Calling text sits at x <= 840, y 600-900; S5's face at about x 600,
  y 1140.

## 6. Hands, continuity, framing (checked clean)

- Hands at full size (`hands.jpg`): the Recents and Calling inserts show his right hand from his side, four fingers
  around the left edge, wrist bottom right, as in v3d. Y8: right hand, four fingers on the phone back, screen toward
  him. Y5: right hand at his right ear (picture-left). Y6/Y7: right hand flat on the phone on his chest, fingers
  clean. S3: both hands up at the window. No extra or missing fingers.
- Continuity: the phone goes bed (hook end) -> his hand (Y8) -> ear (Y5) -> chest (Y6/Y7) -> on the bed in S3
  (afternoon, lights once, he does not see it). Morning light S2, afternoon S3, dusk S4, night S5: right order.
  Same grey tee throughout.
- Background stability: no part-warps. Face swaps are whole-drawing swaps (wake: 378/387/395/411; Y6 -> Y7 at 883),
  and the rooms stay put.
- Wake-up sequence (364-447): eyes squeeze, half open, open, reach, all clean drawings (`wake.jpg`).

## 7. Good, keep it

- The S2 lip flap: true closed state, closures on number/baje, closed through Mummy's off-screen line, 4 shapes on
  "Aa raha hoon".
- The flame-anchored push: no drift, and the wick swap at 1307 still lands on one clean frame.
- The fade through black with the cricket tail under it: a clean, quiet way out of the village.
- The hook is untouched (frame-identical to v3d).
