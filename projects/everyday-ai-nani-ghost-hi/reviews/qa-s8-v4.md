# QA: out/s8-v4.mp4 (hook to S8, 110.9 s), 2026-10-29

Independent QA per `.claude/skills/reel-qa`. Scope: every qa-s8-v2 fix, Sourabh's notes (night a bit lighter than
s8-v2 but still dark; peeks 1 and 2 held about 0.7 s longer; complete silence after the slams and the diya until S8),
full checklist on S6 to S8, regression spot-check on the earlier scenes. Audio is approved: only its sync is judged.
I read the `render_s8.py` / `grade_night.py` diff, `mix_s8_v3.py` (the clock) and `mix_s67_v8.py` notes, pulled every
frame from 85 s to the end, measured luma per frame and on her figure, scanned the peeks for warm (diya) pixels, and
measured audio onsets on the steps and the hit. Evidence:
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/25ce4e5d-52c7-4edc-84d9-4f18a69dd485/scratchpad/qa8v4/`
(`peeks.jpg` peeks 1, 1-late, 2, 2-late, 3; `v2v4.jpg` s8-v2 vs s8-v4 at 85 s and 62 s; `cut_n6d.jpg` S7 to N6d to
B8; `n6d_zoom.jpg`; `hit.jpg` peek 3 to R8d to R8v3; `luma.txt` per-frame luma and diff; `sheet01-13.jpg`; full
frames in `f/`).

## 1. Verdict: PASS (0 critical, 0 major, 3 minor; no MISMATCH, no continuity break)

Every v2 fix landed. She now reads in peeks 1 and 2, the diya is gone from every peek frame, the steps play over him
getting up, and the bedroom door's frame, panels and hinges read again. The night is lighter than s8-v2 (median luma
2 -> 5 or 6) and still reads as a dark horror night. The silence after the diya is true digital silence.

## 2. Issues

| # | Timecode | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 94.80 to 95.90 (N6d) | minor | staging / SFX picture | Both steps (onsets 95.18 and 95.68) play over one drawing of him seated on the bed edge, feet on the floor (`cut_n6d.jpg`, `n6d_zoom.jpg`). It reads as "he gets up" and the cut to B8 at the door follows at 95.90, so it works. But he is still sitting on step 2, so the step has no foot moving under it. | Optional: on step 2 (95.68), a hard cut to B8 or a quick standing pose (an edit of N6d). Otherwise leave it. |
| 2 | 109.30 (cut R8d to R8v3) | minor | continuity check (carried from v2 #6) | R8d now reads well (leaf and handle visible, `hit.jpg`): handle on picture-left. R8v3 shows a lever handle at the picture-right edge beside her. If it is the same door from his side, the handle flips sides. Nobody tracks this on a 1 s scare. | Confirm the intent; if same door, crop the handle out of R8v3 or mirror it. |
| 3 | 105.73 to 109.30 (peek 3) | minor | readability | Peek 3 sits darker than peeks 1 and 2 (frame mean 7.4 vs 8.8 to 9.9; blackdetect at pix_th 0.10 flags 105.73 to 107.20 and 108.03 to 109.30). The window, its floor patch and the end door still read on the contact sheet, so "empty corridor" lands. | None needed; if lifting anything, lift P8c's window patch to match P8a's level so the three peeks feel like one corridor. |

## 3. qa-s8-v2 fixes and Sourabh's notes, checked

| Item | Status |
|---|---|
| v2 #1: Nani readable in peeks 1 and 2 (phone, mid brightness) | **Fixed.** Peek 1 (f3000): her box p90 luma 57, p99 179, surround 7.8, frame mean 8.8. Peek 2 (f3110): p90 57, p99 191, surround 10.1. Her sari and hair edges are in the 45 to 70 target band against a corridor of about 8 to 10. Peeks 1 and 2 are no longer flagged by blackdetect. Peek 2 is clearly closer and her eye glints read (`peeks.jpg`). |
| v2 #2: diya fully out of the peek frames | **Fixed.** Peeks now framed at 1.26 to 1.36 (peek 3 at 1.30) with cy 1000 to 1010. Warm-pixel scan (R - B > 25, R > 40) over every peek frame (f2960 to 3047, 3068 to 3155, 3173 to 3271): zero warm pixels in any frame. No bowl, no smoke. Bottom 420 px is plain floor. |
| v2 #3: steps with a picture | **Fixed.** Hard cut S7 to N6d at f2844 (94.80, inside the silence). N6d = him seated on the bed edge, bare feet down, phone left on the sheet, eased push 1.12 to 1.17. Steps at 95.18 and 95.68 over N6d; cut to B8 at f2877 (95.90). Same camera as S7 (door in the same place), same grey tee, hands and feet clean at full size. See minor #1. |
| v2 #4: bedroom door outline in S6/S7 | **Fixed.** Frame, two panels, hinge plates and handle read in every S6/S7 door shot (`v2v4.jpg`, sheets 10 and 11); the wall stays darker than the door edge. |
| v2 #5: R8d readability | **Fixed** (bonus): the leaf and handle now read (`hit.jpg`). |
| v2 #6: R8v3 handle side | Open, minor #2. |
| Note: night slightly lighter, still dark | **Landed.** s8-v2 vs s8-v4 frame mean / median: 50 s 4.8/2 -> 8.6/5; 75 s 7.5/2 -> 11.9/5; 85 s 6.4/2 -> 10.9/6; 97 s (B8) 3.0/1 -> 6.7/5. Faces, phone screen and threshold glow still the only real lights. |
| Note: peeks 1 and 2 held about 0.7 s longer | **Landed.** Peek 1 fully open 98.98 to 101.57 (shut sweep f3044 to 3047, B8 at 101.70): 2.6 s vs 2.0 s in v2. Peek 2 102.58 to 105.17 (B8 at 105.30): 2.6 s. The slow push runs through the extra hold; no freeze (freezedetect: none). |
| Note: complete silence after the slams and the diya, until S8 | **Landed.** Slams end 89.9; rain under -45 RMS to the diya (91.85) and its fade; true digital silence 92.65 to 94.70 (no breath, no tone); room tone fades in from 94.8, first step 95.18. silencedetect: 92.65 to 95.07 only. |
| Hit frame-exact | **Kept.** Audio onset 109.312; R8v3 first frame f3279 (109.300 to 109.333). |
| Lips on "Mummy" | **Kept.** Mouth states identical to v2 (closed f2882 to 2884, opens 2885, closes 2889 to 2890; line 2 likewise), same clock in S8. |

## 4. Say-see (S8)

| Time | Words / event | On screen | Verdict |
|---|---|---|---|
| 92.65 to 94.80 | silence | S7: dark room, door outline, him frozen in bed | MATCH |
| 95.18, 95.68 | two steps | N6d: he sits up, feet on the floor | MATCH (minor #1) |
| 95.90 | (cut) | B8 wide at his door, barefoot | MATCH |
| 96.07 to 98.33 | BETA [whispering] "Mummy...? ...Mummy..." | B8 push to his face, lips close on each m | MATCH |
| 98.63 | latch, creak | crack opens | MATCH |
| 98.98 to 101.57 | peek 1, drone rising | P8a: her far at the end door, readable | MATCH |
| 101.68 | soft shut | edge sweep f3044 to 3047, black, B8 f3051 | MATCH |
| 102.23 to 105.17 | peek 2, clink 103.58 | P8b: her closer, eyes glint | MATCH |
| 105.28 | fast shut | edge sweep f3152 to 3155, B8 f3159 | MATCH |
| 105.73 to 109.03 | peek 3 empty, drone drops, relief breath 107.53 | P8c, same corridor without her; look-around drift settles | MATCH |
| 109.03 to 109.30 | door closing | crack closes, R8d | MATCH |
| 109.31 | ONE hit | R8v3 f3279 | MATCH |
| 110.33 to 110.9 | ring-out, black | black | MATCH |

## 5. SFX (S8)

| Cue | Audio onset | Picture | Offset |
|---|---|---|---|
| step 1 | 95.18 | N6d, feet on the floor | MATCH |
| step 2 | 95.68 | N6d (still seated) | minor #1 |
| latch and creak | 98.63 / 98.73 | crack opening f2959 | 0 |
| soft shut | 101.68 | sweep f3044 to 3047 | within 2 |
| clink | 103.58 | far, unseen | n/a |
| fast shut | 105.28 | sweep f3152 to 3155 | within 2 |
| relief breath | 107.53 | drift settling | MATCH |
| door closing | 109.03 | R8d | 0 to 1 |
| hit | 109.312 | R8v3 f3279 | 0 |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 110.90 s, 3327 frames.
- ebur128: -14.7 LUFS integrated, true peak -1.3 dBTP, LRA 18.8.
- blackdetect (d 0.2, pix_th 0.10): 57.60 to 61.07 (S5, as in v2), 98.63 to 98.83 (crack opening), 105.73 to 107.20
  and 108.03 to 109.30 (peek 3, minor #3), 110.33 to 110.87 (designed black). Peeks 1 and 2 no longer flagged.
  freezedetect: none. silencedetect (-45 dB, 1 s): 92.65 to 95.07 only (Sourabh's designed silence).
- flicker_scan: 3327 frames, 0 flash frames. dropout_scan: 20 suspects: f108 to 111, 150 to 153, 298 to 299 (hook,
  known), 2371 to 2373 (S7 blink), 2660, 2680, 2689, 2690 (S7 slam shakes), 3225 to 3227 (peek 3 look-around drift,
  steady luma ramp, no dropout). None is a real dropout.
- Regression: hook to S4 (0 to 46.3 s) vs s8-v2: PSNR Y 73.6 dB (identical). S5 to S7 differ only by the lighter
  grade; spot-checked sheets 6 to 11, no new problem.
- Safe zones: B8 face and hands clear; peeks: her figure x 600 to 870, y 630 to 1410, clear of the right UI band and
  the caption zone; R8v3 eye clear.

## 7. Genuinely good (keep)

- The peeks now work as the reel's key picture: a dark corridor, one cold window, and her pale sari as the only thing
  that reads. Peek 2 being closer is felt at once.
- The diya gone from the peeks: the glow dying in S7 already said it.
- The true silence from 92.65 into N6d: the cut to him sitting up lands in dead quiet, then the first step. Strong.
- The lighter night: still horror, but the door, his face and the room read on a phone.
- R8d then the hard cut to R8v3 on the hit, frame-exact; R8d now readable.
