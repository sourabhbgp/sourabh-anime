# QA: out/s10-v1.mp4 (whole story, hook to S10, no CTA), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. First full joined review. Scope: every scripted check over all 4081 frames;
the parts never QA'd before at full depth (S9, S10, the joins into and out of them) frame by frame; the s8-v6 changes
that had no QA of their own (hook v12bc eye pulse, the time-passing beat N5p, S6 open on N5p, B8b); continuity across the
whole reel; a pacing note per scene for the 2:00 trim.
Proof: frames 0 to 3405 are the s8-v6 picture unchanged (PSNR inf at 5, 40, 70, 95 and 110 s), so S2 to S8 sync, lip
flap and SFX carry over from qa-s8-v5 (S2 to S5 at the same times; everything from the beat on 3.5 s later).
Evidence: `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa10/`
(`sheet01-16.jpg` 2 fps contact sheets; `fd.txt` per-frame mean and frame difference; `s9strip.jpg`; `f/*.png` full
frames; `costume.jpg` M9a / R8v3 / P8b / bag-ref art side by side; `zip1.jpg`; `headlift.jpg`; `beat.jpg`;
`mouthY1.jpg`; `eyedip.jpg`; `s3s10.jpg`; `a.wav` + `env.py` audio envelopes).

## 1. Verdict: FAIL (1 critical, 6 major, 8 minor; no MISMATCH line)

The new ending works as a structure: black after the hit, him pressed to the door, lightning cuts to her on his bed with
the bag, "Nani...?", the head lift with the laugh, the faint, black, then the bright ordinary morning and the bag under
the bed. It fails on one continuity break (her saree, hair and the bag turn green in S9) and five majors, four of them
in S9's motion: the zip, the head lift and the faint are one-frame swaps, and the faint's thud lands 0.47 s after the
picture.

## 2. Issues (by time)

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 65.6 to 66.6 | major | transition, faces | The time-passing dissolve (S5's last state to N5p, bed region) shows **two heads at once** for about 1 s: his upright relieved face fading over the new sleeping head on the right (`beat.jpg`, row 2). This is the face-over-face dissolve Sourabh caught on reel six. | Hard cut to N5p (or dip through 4 to 6 frames of near-black, his face gone before the new head appears). Or drop the beat (see pacing). |
| 2 | 66.7 to 69.4 | minor | everything moves | After the dissolve N5p is near-still for 2.6 s (frame diff 0.45, grain level; 1.8 over the whole hold). Dark and quiet, so it reads as a hold, not a freeze. | Shorten to about 1 s, or a visible slow push. |
| 3 | 95.3 to 97.7, 123.2 to 123.8 | minor | sound | Digital zero (-180 dB) for 2.4 s and 0.6 s. Both are designed silences (Sourabh's after the diya; the black after the faint), but true zero can read as a dropout on some phones. | Keep the design; put room tone at about -70 dBFS under them. |
| 4 | 113.53 to 114.24 | minor | sound | S9 opens on F9 (him at the door) under -75 to -85 dB for 0.7 s; the rain only rises from 114.0. With the black before it, 1.2 s reads as dead air on picture. | Start the rain (or his fast breathing) at S9's first frame, low. |
| 5 | **114.24 to 121.17** | **critical** | **continuity (costume, prop)** | In S9 her saree reads **sage green**, her hair pale green-grey and the bag **teal-green** (rendered RGB: saree about 21/50/44, bag about 22/57/57; `f/t114.6.png`, `f/t120.47.png`). One cut earlier (R8v3, 112.6) the same saree is off-white with a dark maroon border and the hair dark grey (`f/t112.6.png`); the peeks show it pale grey; S4 and S10 show the bag dusty **blue**. The art itself is right (M9a: off-white saree, blue bag, `costume.jpg`): the S9 comp (per-channel gain to B8b's teal + the lift inside her box) plus grade_night turns them green. A viewer sees a different saree and maybe a different bag, which hurts the S10 payoff ("that bag"). | In render_s910, lift her box in luminance only (no chroma gain), or desaturate her box about 60 to 70% before grade_night, so the saree matches R8v3/P8b (near-neutral grey-white) and the bag keeps a cool blue against the teal room. Check side by side with 112.6 and 134.5. |
| 6 | 115.00 / 115.47 | major | motion, SFX sync | Zip pull 1: the sound starts at 115.00 (0.9 s long); the picture swaps M9's hands/zip region to M9a in **one frame** at 115.47 (f3464, `zip1.jpg`): the zip jumps closed to half open, both hands jump. 0.47 s late and a pop. | Start the swap at 115.00 and cross-dissolve the hands/zip region over the pull (about 0.6 s, eased), so the slider travels with the sound. |
| 7 | 116.29 | minor | SFX | Zip pull 2 is heard over his face (F9), she is off screen. Designed and readable (the first pull taught the sound). | None. |
| 8 | about 118.97 | major | motion | The head lift is a one-frame swap: bowed head to lifted head with the eye between two frames (`headlift.jpg`, 3rd frame). SCENES: "she slowly lifts her head". | Dissolve M9a's head to M9b's over 0.5 to 0.8 s with a small eased upward shift (the head region only, as built), ending as the laugh starts (119.09). Or move the swap onto flash 2's strike frame (118.17) so the light hides it. |
| 9 | 122.10 / 122.58 | major | motion, SFX sync | The faint: F9 wide (standing) cuts to F9b (lying on the floor) in the **same framing**: he teleports. The 2-frame jolt is at 122.10, but the body's impact in the sound peaks at **122.58** (clip +0.5): the floor hit lands 0.47 s after he is already down, under nothing. | Move the F9b cut and its jolt to 122.57 (the impact). Make the cut a real cut: a tighter or lower framing for F9b, or 0.3 s of camera drop/tilt with motion blur from 122.1 into the hit. |
| 10 | 113.53 to 123.9 | minor (taste) | continuity of staging | R8v3 left her right in front of his face; after black she sits on the bed across the room. Designed ("from black") and it reads as a scene change, fine. Noted only because the green costume (#5) makes it read as another woman. | Fix #5; nothing else. |
| 11 | 127.07 | minor | lip flap | Under Mummy's line Y1 shows its own drawn ajar mouth (teeth, lip); 0.2 s before his line it pops to the transplanted closed line (`mouthY1.jpg`, frames 1 to 3): a visible style change in the mouth. | Known stand-in (mouths-Y1 set coming). Until then start the transplant on Y1's first frame (125.17) with its own ajar state, or switch on a blink. |
| 12 | 128.50 to 129.23 | major | lip flap | "...hoon Mummy" is spoken 128.50 to 129.23; the mouth is held fully open (state 2) the whole 0.73 s, with no closure on either m of "Mummy". The plan's closed frames (128.46 to 128.49) fall in the gap between "aata" and "hoon", not on the m. Only 3 states used (0/1/2), not 4. | Known stand-in. With the real mouths-Y1: closed on m (about 128.83 to 128.90, the dip in the envelope) and at 129.23; 4 states; strip-check. |
| 13 | 129.73 to 133.07 | minor (taste) | say-see | S10b cuts to the empty room on his first step: steps and the door are heard but nobody is seen (door leaf cropped out). Can read as someone else walking. If that ambiguity is wanted, keep it. | If not wanted: let his heel or shoulder leave frame left on step 1 (one frame of him), then the empty room. |
| 14 | 133.07 to 136.06 | major (known) | continuity (prop) | S10c's bag is zipped shut with the handles laid neat, the same state as S4's bag. In S9 she was unpacking it (zip half open, mouth dark). The viewer last saw it open. | Known: needs the S10c drawing with the zip open (mouth sagging, one item edge showing). Until then it still reads "the bag is here", which carries the ending. |
| 15 | 36.17 vs 129.73 | minor | continuity (prop) | The jhalar he hangs at his window in S3 (thin green string, 36.2 to 40.2) is not on that window in S10b's Diwali morning (`s3s10.jpg`), nor in M9 at night. Thin, so few will notice. | Paint a short string of small bulbs along S10b's window frame (and dim ones in M9), or accept. |

Fine, checked: F9 hands (5 fingers each, palms flat on the door, thumbs on the body side, `f/hands.png`); M9a/M9b
hands at full size (5 fingers, bangles on the right wrist); the room geography (F9 faces the door with the bed lower
right; the reverse angle M9 has the bed left, desk and window right; S10b is the same room); his clothes (dark tee and
pants at night, the grey tee in the morning, as in the hook); the phone (on the bed when he sits up in S8, on the pillow
in S10); the threshold diya (set in S5, dies in S7, never shown after: correct); morning light in S10 matches the hook's
morning.

## 3. Say-see (one row per spoken line)

S2 to S8 times as in qa-s8-v5 (S2 to S5 unchanged; S6 to S8 now +3.5 s for the beat); picture identical, so verdicts
carry over.

| Time | Words | On screen | Verdict |
|---|---|---|---|
| about 21 to 23 | BETA: Nani ka number... teen baje? | him in bed reading the phone | MATCH (carried) |
| about 25.5 to 28 | OPERATOR: The number you are calling is switched off. | phone at his ear | MATCH (carried) |
| about 30.5 to 33.5 | MUMMY (off): Sourabh, utho! ... Jhalar lagani hai! | him, phone on chest | MATCH, off screen (carried) |
| about 34 | BETA: Aa raha hoon! | him (Y7) | MATCH (carried) |
| about 56.7 to 59.5 | MUMMY: Phone rakho, so jao. Kal Diwali hai. | her in the door gap, mouths-N5j | MATCH (carried) |
| about 60.4 | BETA: Haan Mummy. | his relief face | MATCH (carried) |
| S6 (+3.5) | BETA: Hello...? Kaun? / Hello...? | N6b at his ear | MATCH (carried) |
| S8 (+3.5) | BETA: Mummy...? ...Mummy... | B8b at the door | MATCH (carried) |
| 117.43 to 117.93 | BETA: Nani...? (whisper) | F9 push on his face; mouth open 117.46 to 117.96, closed after | MATCH (+1 frame). Ear check: the build notes say Whisper hears "naadi" in the mix. |
| 119.09 to about 123.2 | NANI: laugh x3, fading | M9b, head lifted, the eye (mouth under hair) | MATCH (head lift 0.1 s before: good), but see #8 |
| 125.44 to 126.87 | MUMMY (off): Beta, idhar aana! | Y1, eyes open, confused | MATCH, off screen |
| 127.30 to 129.23 | BETA: Haan, aata hoon Mummy. | Y1, transplanted mouths | MATCH in timing (open 127.33, closed 129.29); lip shapes fail (#12) |

## 4. SFX on picture (S9, S10; earlier cues carried from qa-s8-v5)

| Cue | Audio | Visual event | Offset |
|---|---|---|---|
| thunder roll 1 + flash | 114.24 | strike f3428 (114.267), cut to M9 | +1 frame |
| zip pull 1 | 115.00 | hands/zip swap f3464 (115.47) | **+14 frames, one-frame pop** (#6) |
| zip pull 2 | 116.29 | off screen (his face) | designed |
| thunder 2 + flash | 118.14 | strike f3545 (118.167), cut to M9a | +1 frame |
| laugh | 119.09 | head lifted about 118.98 | -3 frames, fine |
| thunder 3 + flash | 120.44 | strike f3614 (120.467) | +1 frame |
| body fall (impact) | 122.58 | F9b + jolt f3663 (122.10) | **picture 14 frames early** (#9) |
| black, digital silence | 123.17 | black f3695 | 0 |
| morning bed | 123.89 | YA f3717 (123.90) | 0 |
| waking breath | 124.44 | YC f3735 (124.50) | +2 frames, fine |
| his steps | 129.73, 130.23, 130.73 | S10b cut f3892 (129.73) on step 1 | 0; steps off screen (#13) |
| door open / close | about 131.3 / 132.3 | off screen left | designed |
| drone swell, hard cut | 133.06 to 136.06 | S10c f3992 (133.07), slow push to the end | 0 |

Lightning is only with its thunder (rule kept); thunder rolls are low (-40 peak), never loud.

## 5. Joins

- **S8 to S9 (112.97 to 113.53 black):** same night grade (S8 peeks mean 8 to 10, F9 7.8), same teal; same Beta look
  and clothes. The only break is her costume colour (#5). Sound: the hit decays, black, then 1.2 s of near-zero (#4).
- **S9 to S10 (123.17 black, 123.90 day):** a clean hard black into the bright morning; S10's bed is the hook's morning
  bed (colony, birds), so it plays as "the same morning again", which is the point. YA/YC/Y1 are the hook's own wake
  drawings: an echo of the opening, intended; if Sourabh finds it a repeat, a different first frame (Y1 already awake)
  would fix it.
- **Beat into S6 (69.47):** the phone glow on the pillow lands on the buzz; the PVn insert reads "3:12 AM", the same
  time as the morning's missed call: a good echo.
- Loudness is even across all joins (integrated -14.8 LUFS, no jump at any join).

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 136.06 s, 4081 frames (notes say 4082; the last frame is
  136.000 s; no gap).
- ebur128: **-14.8 LUFS** integrated, true peak **-1.3 dBTP**, LRA 19.0. Pass.
- blackdetect (d 0.2, pix 0.10): 56.73 to 60.20 (dark S5, known), 101.27 to 101.50 (crack opening), 108.37 to 109.83
  and 110.67 to 111.93 (empty peek 3, known), 112.97 to 113.53 and 123.17 to 123.90 (designed black). All explained.
- freezedetect (n 0.003, d 1.5): none.
- silencedetect (-45 dB, 1 s): 8.52 to 10.18 (hook zoom, room tone), 95.28 to 97.70 (designed, digital zero, #3),
  113.02 to 114.24 (#4).
- flicker_scan: 2 flash frames, 114.267 and 120.467 = lightning strikes (strike, dip, flicker; designed).
- dropout_scan: 16 suspects: 108 to 111 (hook flash 1), 2450 to 2452 (S7 blink), 2739, 2759, 2768, 2769 (slam
  shakes), 3304 to 3306 (peek 3 drift), 3430 and 3547 (S9 lightning dips). All are qa-s8-v5's set moved by the beat's
  105 frames, plus the S9 flashes. None is a missing panel.
- check_framing: ok (all camera scales at most 1.1). Safe-zone sheet: no text anywhere; faces, her eye, the bag and the
  phone screens all inside the UI bands (S10c bag at about y 900 to 1250, x 0 to 800; his face in S10 about x 330 to
  700, y 780 to 1120).
- Not done here: playing the file end to end in QuickTime (the builder must, per the skill; frame checks cannot see a
  stream-copy freeze, though freezedetect is clean).

## 7. Pacing for the 2:00 cut (Sourabh: cut about 15 to 25 s, early preferred)

Scene lengths now: hook 0 to 19.9 (19.9 s), S2 19.9 to 36.2 (16.2), S3 36.2 to 40.2 (4.0), S4 40.2 to 45.5 (5.3),
S5 45.5 to 65.5 (20.0), beat 65.5 to 69.5 (4.0), S6 69.5 to about 80 (10.5), S7 about 80 to 97.4 (17.4), S8 97.4 to
113.5 (16.1), S9 113.5 to 123.9 (10.4), S10 123.9 to 136.1 (12.2). Every cut below means re-cutting the approved
audio (his approval again).

Least loss first:

| Rank | Where | Cut | Saves | Why it costs little |
|---|---|---|---|---|
| 1 | Beat, 65.5 to 69.5 | drop it; hard cut from S5's door close to the phone glowing on the pillow | 3 to 4 s | The PVn "3:12 AM" already says hours have passed; also removes issue #1. |
| 2 | S5 approach, 45.5 to 56.7 | 11 s of steps, glow under the door, handle, creak and gap before Mummy speaks: keep 3 steps (not 6), a shorter creep | 3.5 to 4.5 s | The false scare needs the steps and the creak, not their full length; the viewer is already scared after the hook. |
| 3 | S2 calling insert, 23.3 to 25.5 | cut the "Calling... Nani" screen; go from the tap straight to the phone at his ear | 2.0 s | The operator line says who he called and that it failed. |
| 4 | Hook end into S2, about 17.1 to 21 | the frown hold plus the same reading drawing running into S2 (about 6 s on one pose before his line) | 1.5 to 2 s | Same pose, no new information. |
| 5 | S2 tail, 28.3 to 31 and 34.6 to 36.2 | the 1.0 s hold with the phone on his chest; the hold after "Aa raha hoon!" | 1.5 s | Holds only. |
| 6 | S3, 36.2 to 40.2 | drop the whole scene | 4.0 s | Costs the "normal day" breather and the unseen phone buzz (never paid off later). Only if 1 to 5 are not enough. |
| 7 | S6 PVn and the breathing, about 70.6 to 80 | PVn insert 2.4 s to 1.5 s; one fewer breathing/clink beat | 1.5 to 2 s | The insert reads in 1.2 s. |
| 8 | S7 knock build, about 80 to 89 | tighten the early slow knocks before the slams | 1.5 s | Keep the slams and Sourabh's silence untouched. |
| 9 | S10b, 129.7 to 133.1 | 3.3 s of empty room to about 2 s (door sound earlier) | 1.3 s | The bag reveal is the payoff; get there sooner. |

Ranks 1 to 5 together: about 12 to 14 s, all before 70 s. Add 6 (S3) or 7 to 9 to reach 15 to 20 s. Do not trim:
the hook's dream (approved, its silence is the scare), S8's three peeks (the pattern needs all three), S9 (already
tight; the laugh is its peak), S4 (it shows the bag that S10 pays off).

## 8. Genuinely good (keep)

- The S9 lightning: strike, dip, flicker, decay, each with its own low roll, picture 1 frame after the sound every
  time; only the window light changes; the room never wobbles.
- The reverse-angle geography is right: F9 and M9 are the same room from opposite ends, and S10b is the same room in
  daylight.
- "Nani...?" is a real whisper, lip flap clean (opens on the word, closed after), on his face at the push's end.
- The morning after the black is the hook's morning: the sound bed and the bed drawings rhyme with the opening, so
  the "was it a dream" question lands without a word.
- S10c: a low, warm floor shot, the bag fully in frame and centred, the drone rising and the hard cut to silence: a
  strong last image. The bag matches S4's (shape, frayed handles, the pale patch at right).
- Loudness and true peak pass for the whole reel; every join holds level.
