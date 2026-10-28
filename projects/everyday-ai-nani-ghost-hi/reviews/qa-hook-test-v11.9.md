# QA: hook-test-v11.9.mp4 (independent, 2026-10-29)

Reviewer did not build this. Checked against `hook-test/v11/NOTES.md` (v11.8, v11.9), `hook-test/SOUND-v11.md`,
`cues_v119.json`, `render_v119.py` (KEYS), `mix_v119.py` (ring section), the earshot sheet
`out/hook-test-v11.9-earshot.png` and every fix asked in `reviews/qa-hook-test-v11.7.md`. The shadow physics are
accepted by Sourabh and not reviewed. Evidence: all 624 frames extracted; per-frame luma and frame difference of every
frame; full-size frames 109, 155, 281, 302, 303, 381, wake 435 to 451; 2x to 4x crops of the lit gap, the eye on every
2nd frame 288 to 322, the hair; 50 ms band envelopes (phone 250 Hz to 8 kHz, 1 to 4 kHz, above 4.5 kHz) 5.4 to 15.2 s
and band levels per ring (300 to 900 Hz, 1 to 2 kHz, 2.5 to 4 kHz). Scratch:
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/v119/`
(`contact.png`, `sheet1.png` flashes/hair/eye, `zoom1.png`, `zoom2.png` eye and gap at 4x, `eyestrip.png`, `wake.png`,
`env.txt`).

## 1. Verdict: PASS. Lockable.

0 critical, 0 major, 5 minor. No MISMATCH, no continuity break. Every v11.7 major landed (steps, lit gap, eye grade);
v11.8's longer eye is in. The one v11.7 minor that did not really land is the dream-ring muffle (#1 below): the cut
still works, but rings 1 and 2 are not audibly muffled on a phone. Not a lock blocker.

## 2. v11.7 fixes and v11.8 change: did they land

| v11.7 # | asked | measured in v11.9 | landed |
|---|---|---|---|
| 1 major, steps on a phone | steps 1 to 3 at +6/+8/+10 dB over the floor in 1 to 4 kHz, rising | 1 to 4 kHz (50 ms) over the -64.5 floor: +8.3, +12.4, +13.0, +13.2, +16.3, +21; phone band peaks -43.6, -35.8, -34.5, -30.1, -26.3, -26.3 over a -57.5 floor (+14 to +31). Rain and bed out under the walk; earshot shows six clean broadband streaks 5.9 to 8.6 | YES |
| 2 major, lit gap in the flashes | slit lit so the wedge has a source | slit median 189 (wall 45 to 47) on frames 109 to 110, 113 to 116, 151 to 152, 155 to 158; follows the pulse (19 between pulses) and the decay (170, 120, 79, 51, 31); black before and after | YES (see #2 minor) |
| 3 major, eye grade, no teeth | skin at room level, only the milky eye bright, mouth in shadow | at 4x (frame 303): skin and hair about the lit wall's level, the eye white the one bright point (p99 243 to 255 only in the eye), mouth darkened to a grey smear, no teeth read | YES |
| 4 minor, hair at the gap | +18 over the black, at head height | strands faintly visible at normal level in the slit from about 9.07 (frame 281, 381), below and continuous with where the face appears; reads as long hair hanging | YES (faint, as intended) |
| 5 minor, dream ring muffled then clear | cut opens 1 to 4 kHz about 6 dB | true only against ring 3's first 0.1 s (1 to 2 kHz -26.8 -> -17.7, 2.5 to 4 kHz -32.9 -> -23.8); rings 1 and 2 are NOT muffled (see #1) | PARTLY |
| 6 minor, curtain | mean rise at most 2 | rise 2.7 (26.9 to 29.6) | mostly |
| v11.8 | eye about 0.7 s, only in lightning | eye present on frames 295 to 298 and 301 to 315 (19 frames, 9.83 to 10.50, about 0.63 s lit plus the decay); on every eye frame the wall is lit (median 42 to 81); before (285 to 294), between (299, 300) and after (316 on) the slit is black (max 20 to 37) | YES |

## 3. Issues

| # | time | sev | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 11.1 to 12.3 (dream rings 1, 2) | minor | sound | Rings 1 and 2 have the clear ring's colour on a phone. Band levels, dream ring 1 / ring 2 / clear ring after the cut: 1 to 2 kHz -17.3 / -19.9 / -17.7; 2.5 to 4 kHz -24.2 / -26.8 / -23.8 (tilt 6.9 vs 6.1 dB: the same); above 4.5 kHz -27 / -29 / -24 to -26. Only 300 to 900 Hz is 4 dB fuller in the dream (the room). Cause: in `mix_v119.py` the 4th-order 2.3 kHz low-pass is followed by matching the dream to the dry ring in the phone band on burst 1, and the WE500 strike is added after the filter; the net result is a ring that is as bright as the morning one. The +9 dB on the cut is measured against ring 3's onset only. The cut still reads (ring 3 opens), so this is polish. | If wanted: match ring 1 by loudness in 250 Hz to 1.5 kHz only (not the phone band), or drop the dream 3 to 4 dB in 2 to 5 kHz after the match with a shelf; check rings 1 and 2 at least 6 dB under the clear ring in 2.5 to 4 kHz. Keep the strike. |
| 2 | 3.63 to 3.97, 5.03 to 5.33 (lit gap); `zoom2.png` | minor | composite | The lit slit is a flat grey-white card (median 189, no gradient) and D1's own drawn marks show through it: a dark bracket at the top (about x 470 to 520, y 400 to 440 out) and a small dark tick mid-height (about y 900). Visible at 2x; at phone size the top bracket reads as a speck. | Paint the two marks out of the fill and give it a soft vertical falloff (brighter mid-height, dimmer at top and floor), about 150 to 200. |
| 3 | 13.0 | minor | gate | `check_framing.py` still prints "all camera scales <= 1.1"; the night camera reaches 1.52 x 1.15 = 1.75 at 13.0 (`render_v119.py` KEYS). At 1.75 the dark door is soft but acceptable at phone size (frame 381). | Point the gate at this render's KEYS or record the exception in NOTES. |
| 4 | 1.40 | minor | motion | D0 to D1 one-frame change under the creak (diff 3.5), carried from v11.6/7. | Optional 3-frame dissolve. |
| 5 | 13.0 to 14.1 (YA, YB, YC) | minor | face composites | Carried from v11.6 #5: four head poses in about a second; no seams. | When art is redrawn. |

## 4. Rules check

- No words: no voice anywhere; earshot's "VOICE breath" tags at 9.8 and 17.0 are the soft roll and room/cooker, not
  a voice (no formants in the spectrogram). PASS.
- One drawing for the night with camera moves: D0 to 1.4 then D1 only; the camera never stops (frame differences over
  30 frames 6 to 13 in the walk); changes only at the curtain, flashes, eye flash, bell punch-in. PASS.
- Nani only as the eye glimpse: in the gap only on lit frames; nothing of her in the dark except the faint hair. PASS.
- Morning: YA 13.0 (asleep, phone lit with our own call screen), YB 13.5, YC 13.8 (jolt), Y1 14.07, Y2 14.6. PASS.
- Ring continues until his fingers reach the phone: ring 5 burst 14.70 to 14.85, stops at 14.87 with the screen fading
  off (frames 446 to 449). Y2 at 14.6 is drawn with the fingers already on the phone, so the ring runs 0.25 s under the
  touch and dies as the screen goes dark: reads as his touch silencing it. OK.
- Recents: Mummy 8:04 AM, Nani 3:12 AM (red row), status 8:05; Latin only; no em-dash; no private data. PASS.
- Ends on his frown, Y4 19.0 to 20.8. PASS.

## 5. Picture and sound events

| time | sound | on screen | verdict |
|---|---|---|---|
| 1.40 | creak | D1 ajar | MATCH |
| 2.2 to 3.4 | gust | curtain dissolves, pan | MATCH |
| 3.60 | thunder 1 | flash 1, lit gap, SHD1 (frame 108) | MATCH |
| 5.00 | thunder 2, roll out by 5.55 | flash 2, lit gap, SHD2 (frame 150) | MATCH |
| 5.90, 6.45, 7.00, 7.55, 8.10, 8.60 | six steps alone, rising | door, creep to the gap | MATCH, audible on a phone |
| 8.80 to 9.05 | dead stop, room tone (phone -62) | push in | MATCH |
| 9.07 | bangle clink | gap, faint hair | MATCH |
| 9.80 to 10.55 | soft roll (phone -35) | eye flash, two pulses, eye 9.83 to 10.50 | MATCH |
| 10.60 to 11.05 | quiet (phone -62, 0.45 s) | dark gap, push | MATCH |
| 11.10 | bell bursts in (-62 to -14 phone band in one 50 ms window) | punch-in and jolt (frame 333) | MATCH (0 frames) |
| 11.7, 12.9 | rings 2, 3 (dream) | dark door | MATCH (muffle weak, #1) |
| 13.00 | ring 3 opens on the cut | YA, phone lit | MATCH |
| 13.3 to 14.85 | buzz, rings 4, 5 | YB, YC, Y1, Y2 | MATCH |
| 14.87 | ring stops dead | fingers on phone, screen off | MATCH |
| 15.3 on | morning bed, cooker | Y3, PV 17.0, push onto Nani 17.6 to 18.5, Y4 frown | OK |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 20.800 s (cues end 20.8).
- blackdetect (0.2 s, 0.10): none. freezedetect (0.003, 1.5 s): none. silencedetect (-45 dB, 1 s): none.
- flicker_scan: 624 frames, 0 flash frames. dropout_scan: 10 suspects (108 to 111, 150 to 153, 298, 299), all the
  designed flash pulses.
- ebur128: -14.1 LUFS, true peak -1.5 dBFS, LRA 18.4.
- check_framing.py: ok (but see #3).
- Luma: night 20 to 30 (flashes 51, eye flash 45), morning 104 to 109, PV push to 80. Cuts at 13.0, 13.5, 13.8, 14.07,
  14.6, 15.8, 17.0, 19.0 are single-frame clean changes (no double exposure).

## 7. What is good (do not break)

- The walk now reads on a phone and still rises step by step to the dead stop at the door.
- The lit gap makes the flashes' wedge make sense; it pulses and decays with the lightning.
- The eye: the milky eye is the only bright thing, no teeth, held long enough to see (19 lit frames), only in light,
  black before and after. This is the scare; keep it exactly.
- The 0.45 s of quiet and the bell on the punch-in frame; the ring carried across the cut and killed under his hand.
- PV recents screen and the frown ending.
