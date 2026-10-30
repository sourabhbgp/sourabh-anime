# QA: hook-test-v11.7.mp4 (independent, 2026-10-29)

Reviewer did not build this. Checked against `hook-test/v11/NOTES.md` (v11.7), `hook-test/SOUND-v11.md`,
`cues_v117.py`, `render_v117.py`, the earshot sheet `out/hook-test-v11.7-earshot.png`, and the fixes asked in
`reviews/qa-hook-test-v11.6.md`. Evidence: all 615 frames extracted, per-frame luma and diff of every frame, full-size
frames 100, 108, 116, 120, 150, 154, 158, 200, 260, 275, 290, 294 to 302, 324, 370, 381, 396, 432, 470, 501, 545, 561,
610; 3x crops of the shadows, the gap hair and the eye; 50 ms band envelopes (full, 250 Hz to 8 kHz, 1 to 4 kHz,
4.5 to 10 kHz) from 5.6 to 15.0 s. Scratch: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/v117/`
(frames `full/n*.png`, crops `full/cc.png` shadows, `full/ez.png` eye, `full/hz2.png` hair, `wake.png`).

## 1. Verdict: PASS (technically), 3 majors to fix before Sourabh sees it

0 critical, 3 major, 6 minor. No MISMATCH, no continuity break that a viewer can see. As a viewer: **yes, it is
scary.** The eye flash at 9.8 is the real jolt (a small pale half face in the slit, gone in the dark, back on the
second pulse, gone), and the dead stop of the steps at the door plus the 0.45 s of quiet before the bell work. What
does not read on a phone: the first two or three footsteps, and the hair at the gap.

## 2. Issues

| # | time | sev | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 5.9 to 7.0 (steps 1 to 3) | major | sound (beat does not read on a phone) | The steps are mostly sub-bass. Step 2 (6.45): full band -28 dBFS but phone band (250 Hz to 8 kHz) -50, only +4 dB over the rain/room floor (-54); in 1 to 4 kHz steps 1 to 3 sit +0 to +4 dB over the floor (5.9: -59.3 vs -60; 6.45: -57.7 vs -58; 7.0: -54.9 vs -59). SOUND-v11's own gate is 6 dB in 1 to 4 kHz. On a phone speaker the walk starts at step 4 (7.55, +9) and builds 8.1 (+11), 8.6 (+15). Earshot tags 7.6 as "drum hit": the low thump dominates. The rising walk is the beat Sourabh asked for and only half of it is audible. | Highpass every step at about 120 Hz and lift each step's 1.5 to 4 kHz by 6 to 8 dB (or swap the first three for brighter `alt_slap_*` takes lowpassed for distance); target steps 1 to 3 at +6, +8, +10 dB over the floor in 1 to 4 kHz, keeping the 3 dB-per-step rise. Lower the rain 2 to 3 dB under the steps if needed. Re-check on a phone. |
| 2 | 3.60 to 4.05, 5.00 to 5.45 (flashes 1, 2); `full/cc.png` | major | composite (light source contradicts the shadow) | Fix 1 of v11.6 is done (shadow luma 45 to 49 in the flash, never under the unlit room). But the physics still breaks two ways: (a) the gap stays BLACK during both flashes (luma about 5 in the slit while the wall is 45 to 65) though the floor wedge says strong light is coming through it; (b) both shadows land on the wall beside the door, in the same plane as the doorway, which light through that gap cannot reach. At phone size a casual viewer reads "ghost shadow on the wall" and is scared, but this is exactly the "physically cast in the light wedge" rule. | Cheapest: during each flash lift the slit's interior (hallway) to about 60 to 90 luma with a dark vertical sliver of her in it, so the source of the wedge is seen; keep the floor wedge. Proper (needs art, Sourabh's call): her long shadow on the FLOOR wedge stretching toward camera and up onto the bed side or the left side wall, not on the door's own wall. |
| 3 | 9.80 to 9.97 (frames 294, 295, 298, 299); `full/ez.png`, `full/n294.png` | major | composite (eye reads pasted and glowing) | Scale and placement are right: head about 1/8 of the door (157 px of 1256), eye about 0.77 up the door, invisible in the dark before, between and after the pulses. But the face is the brightest thing in frame: median luma 211, p99 253, against the lit wall at 70 and door leaf 37. A face standing in a dark hallway glows three times brighter than the room the lightning hits: it looks like a lit cut-out. It also shows half a face with the grinning teeth, more than "her milky eye". | Grade EG1's region to the room: skin about 70 to 90 luma, the milky eye white alone up to about 150 to 170 so only the eye pops; darken toward the bottom so the mouth and teeth fall into shadow (or crop the visible face to brow, eye and cheek); a 1 to 2 px soft falloff into the slit's black. |
| 4 | 9.07 to 12.7 (hair at the gap); `full/hz2.png` | minor | beat does not read; placement | The hair is now graded as asked (fix 2 done) but at phone size it is invisible: only seen with +contrast at 3x. It also hangs at y 1130 to 1350 out (below the handle, knee height) while her eye appears 3/4 up the door, and EG1's gap region wipes it on the eye frames. | Either drop the hair beat (the clink carries it) or lift it to about +18 over the gap black and place it at or just below her head height (y about 520 to 800 out), so hair and eye line up. |
| 5 | 10.8 to 12.7 (dream ring) | minor | sound (muffle barely there on a phone) | The dream ring is muffled only above 4.5 kHz (about -41 vs -36 after the cut). In 1 to 4 kHz, where a phone speaker lives, it is identical before and after the cut (-11). The "muffled to clear on the cut" change will hardly be heard on a phone. | Lowpass the dream rings at about 2 to 2.5 kHz with some room, and drop them 3 dB, so the 12.7 cut opens 1 to 4 kHz by about 6 dB. Keep the J-cut timing; it is right. |
| 6 | 2.25 to 3.45 (curtain) | minor | light | Dissolves are smooth now (fix 3 done, no single-frame jump). Frame mean still rises 4.8 luma at the gust peak (26.7 to 31.5), asked was at most 2; the curtain glows cyan brighter than the moonlit floor. | Grade the curtain states down about 20%. |
| 7 | 1.40 | minor | motion | D0 to D1 still a one-frame pop under the creak (carried from v11.6 #7). | Optional 3-frame dissolve. |
| 8 | 12.7 to 13.6 (YA, YB, YC) | minor | face composites | Unchanged from v11.6 #5 (four head poses in about a second, YC eyes rolled half up). No seams. | As v11.6 #5 when art is redrawn. |
| 9 | whole night | minor | gate | `check_framing.py` reports "all camera scales <= 1.1" but the night path goes to 1.26 (x1.15 punch-in = 1.45 at 12.7). The picture at 1.45 is acceptable (no visible softness at phone size, `full/n370.png`) but the gate is not reading this render's camera. | Point the gate at `render_v117.py` KEYS or note the exception. |

No issues: frame 0 carries the preview (D0); no black or frozen frames; flicker_scan 0; dropout suspects 108 to 111,
150 to 153, 294 to 295 are the designed flash strobes; the after-flash dip now eases over 3 frames (fix 4 done:
25.6, 23.3, 21.1); the ringing phone has its own faint call screen and a soft off at 14.55 to 14.6 (fix 5 done);
recents read Mummy 8:04 AM, Nani 3:12 AM, status 8:05, red Nani row; Latin only, no em-dash, no private data; ends on
his frown (18.7 to 20.5); the PV hand is a left hand POV with thumb on the right edge, 4 fingers, consistent with Y4
holding the phone in his left (picture-right) hand.

## 3. Picture and sound events (no dialogue)

| time | sound | on screen | verdict |
|---|---|---|---|
| 1.40 | creak | D1 ajar (frame 42) | MATCH |
| 2.2 to 3.4 | the gust | curtain dissolves, camera pans to it | MATCH |
| 3.60 | thunder 1 | flash 1 + SHD1 (frame 108) | MATCH (0 frames) |
| 5.00 | thunder 2, roll gone by 5.75 (phone band -55) | flash 2 + SHD2 (frame 150) | MATCH |
| 5.90, 6.45, 7.00, 7.55, 8.10, 8.60 | steps alone, phone band -48.6, -50.3, -44.2, -38.0, -36.4, -27.4 over a -54 to -57 floor; nothing else (no thunder, no music, no light) | door, camera creeping to the gap | MATCH; steps 1 to 3 too weak on a phone (#1) |
| 8.60 to 9.05 | dead stop, room tone -63 phone band | hold | MATCH |
| 9.07 | bangle clink (+11 dB over floor, phone band) | gap, hair hint (invisible, #4) | OK |
| 9.80, 9.93 | soft roll, lowpassed (phone band -35) | eye flash, 2 pulses, face on 4 frames | MATCH |
| 10.30 to 10.75 | quiet, -63.5 phone band (0.45 s) | dark gap, slow push | MATCH |
| 10.80 | bell bursts in (-58 to -15 in one 50 ms window) | punch-in + jolt (frame 324) | MATCH (0 frames) |
| 11.4, 12.6 | rings 2, 3 (muffled only above 4.5 kHz, #5) | dark door, slow push | MATCH |
| 12.70 | ring 3 runs across the cut, high band +9 dB on the cut | YA asleep, phone lit | MATCH |
| 13.0 to 14.2 | buzz + ring 4, buzz | YB, YC, Y1 wake | MATCH |
| 14.40 to 14.55 | ring 5 cut mid-burst | fingers reach the phone (frame 432), screen off 14.55 to 14.6 | MATCH (1 to 2 frames) |
| 14.6 on | morning bed about -30, cooker | Y2 to Y4, PV 16.7, push onto Nani 17.4 to 18.2, frown 18.7 to 20.5 | OK |

## 4. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 20.500 s (NOTES: 20.5).
- blackdetect (0.2 s, pix_th 0.10): none. freezedetect (0.003, 1.5 s): none.
- flicker_scan: 0 flash frames. dropout_scan: 10 suspects (108 to 111, 150 to 153, 294, 295), all designed flashes.
- ebur128: -14.1 LUFS, true peak -1.5 dBFS, LRA 19.6.
- silencedetect (-45 dB, 1 s): none (the quiet stretches are 0.45 s and room tone stays under them).
- check_framing.py: ok (see #9).
- Luma: night 21 to 31 (flashes 45.6 and 45.8, eye flash 53.9), morning 103 to 109, PV push down to 80.

## 5. What is good (do not break)

- The night is one drawing with one continuous camera path; no part-warps (diffs over grain only at the creak, the
  curtain, the flashes, the eye and the punch-in).
- Steps truly alone: thunder 2's roll is gone 0.15 s before step 1; no light or music over the walk; the walk stops
  dead on the loudest step at the door.
- The eye: right scale and height, two pulses, gone in the dark. Only its brightness is wrong.
- Shadow density (fix 1) and the shadow outlines: soft, hair-strand edges, the arm in flash 2, never below the room.
- The 0.45 s quiet into the bell, the bell on the punch-in frame, the ring carried across the cut, the stop as the
  fingers land and the screen fades.
- PV recents screen: clean, readable, correct times.
