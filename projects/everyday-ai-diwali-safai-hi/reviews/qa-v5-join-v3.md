# QA: out/v5/join-v3-draft-1.mp4 (full reel, 118.63 s, p1/p2/p3/p4-v3-draft-2, mix radio-E.wav)

Reviewer: independent QA (reel-qa skill, full-reel mode), 2026-10-22. Sources: STORYBOARD-v5.md (v2 PASS, B, C, M; M is
the clock), SCENES-v5.md, ART-MAP.md v2, video/compositions/v5-p1..p4.html, media/sfx/v5/radio-E.wav. Frames, strips and
crops are in the scratchpad, not the project.

## 1. Verdict: PASS (0 critical, 2 major, 7 minor)

Every v2 issue is fixed or no longer applies. Fix the 2 majors before Sourabh sees it (both are one-line code changes,
no new art): a dissolve that lays her face over her face (CF-4 to S26), and the `k1b-pot` face that reads as an angry
frown in the 2022 stare.

## 2. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 71.80 to 72.17 (CF-4 to S26) | major | doubled face, ghost arm | The 15-frame dissolve is between two nearly identical framings of her, so at about 71.98 two faces sit side by side and overlap: the wide's face and phone hand under the close face, the close's arm crossing the wide's face. It reads as a glitch, not a cut. | **p3 (v5-p3.html line 267):** replace `dissolve(SH.cf4, SH.s26, R(75.26), R(75.76))` with a hard cut (or at most 3 frames) at reel 72.20, on "Woh andar" (Papa's phrase starts 72.22). |
| 2 | 39.05 to 40.50 (K1b stare, `k1b-pot`) | major | face arc | `k1b-pot` ("eyes to the full pot") has its brows knitted down and lips pressed hard: at full size it reads as irritation or a glare, the look section M retired ("hurt, not irritation"). The 38.2 `k1b-hurt` before it is right. | **p2 (v5-p2.html line 324):** delete `xfade(q("bhurt"), q("bpot"), L(39.02), 8)` so `k1b-hurt` holds into the CF-2 dissolve (40.33). Or put a redrawn `k1b-pot` with the brows lifted in the middle into the next face batch. |
| 3 | 89.57 to 89.93 (H4 to LY) | minor | doubled face | During the dissolve the sitting face and the lying face overlap at about 89.75: two faces, one above the other. The dissolve is designed, but it is the one most like a ghost. | **p3 line 270:** shorten to 8 frames, or dip through a darker frame (veil 0 to 0.4 to 0) like the year dissolves. |
| 4 | 40.33 to 40.73 (K1a to CF-2) | minor | doubled figure | Two Nanis at once for 13 frames (the big frowning stirrer over the small one eating). It is the designed dissolve, so this is acceptable; it will look cleaner once issue 2 removes the frown. | Optional, **p2:** 8 frames. |
| 5 | 44.92 to 46.12 (C1 combing) | minor | face arc (taste) | `c1-fragile` reads as a soft, content closed smile with cheeks lifted (crops at 45.3 and 45.9). The brows are only slightly pinched. It is short and dim, but it is the warmest face after 2019. | Optional: next face batch, a thinner `c1-fragile` (corners barely up, brows pinched more). No code change. |
| 6 | 47.37 to 49.83 (S24, line 06) | minor | lip flap | The first half of her line alternates slowly: one open shape is held about 0.45 s per phrase (48.23 to 48.70 over the 48.24 to 48.73 phrase, 49.37 to 49.83). From 49.83 on the flap is tight. Coverage 81 percent compared with 94 to 100 percent on every other line. | **p2:** re-run the mouth string for 46.87 to 49.83 at the 3-frame step used from 49.83 on (`align_mouths.py`). |
| 7 | 0.00 to 1.50 (frame 0) | minor | feed preview | Frame 0 reads (bag, charpai, cobwebs, tiffin; mean luma 40, bag 56), but it is flat grey with no moonlight on the bundle, so at feed size it is a dim, low-contrast square. Section M asked for moonlight on the bundle. | **p1 and p4 (same BG asset):** a soft cool radial light over the bundle (about +15 luma on the bag, background unchanged) so the knot and tiffin pop at thumbnail size. |
| 8 | 103.43 to 105.67 (EC) | minor | everything moves | freezedetect: 2.23 s of a fully still frame in the empty courtyard (no drift, no leaf). It is a sad hold with no speech, so it is allowed, but it is the only true freeze in the reel. | **p4:** a slow drift 1.00 to 1.02 over EC, or one falling leaf. |
| 9 | 5.50 (Mummy "Amma") | minor | not verified | Section M asks for "Amma" to be checked by ear. This review cannot listen. | Sourabh or the builder checks it by ear. |

## 3. v2 issues: status

| v2 # | Issue | Status in v3 |
|---|---|---|
| 1 | "Diwali 2019" missing from the hook | FIXED. Fades in with the courtyard at 1.50 to 2.30, as section M says (frame 0 is now the bag, so the hook frame is BG); fades out on the F1 cut-in at 4.40; returns on CF-1 at 21.04 (0.25 s fade). |
| 2 | CF-5 smile | NO LONGER APPLIES (CF-5 dropped). CF-1 at 20.9: no smile. |
| 3 | K1a warm base smile | FIXED. `k-up` from the 2022 dissolve (23.4) on. A faint closed smile is left in the drawn mouth, not bright. |
| 4 | Horn crossfade, two arms | FIXED. One-frame swap at 32.53 (horn 32.51). |
| 5 | `cf2-spoon` fades, three hands | FIXED. Hard swaps at 41.27 (spoon sound 41.24) and 42.07. |
| 6 | CF-5 to CF-1 ghosting | NO LONGER APPLIES. |
| 7 | Page flick sound early | FIXED. The page's motion starts on the first frame after each flick: 21.37, 21.97, 22.57; 43.53, 44.13; 65.57, 66.17. The settle sways come to rest at 23.13, 44.73 and 66.73, on the taps (23.14, 44.72, 66.73). |
| 8 | LY extension seam | FIXED. At 91.0 and 95.0 no luma step above 1 between x 900 and 1080 in rows 950 to 1600 (a smooth vignette); nothing visible with gamma lifted. |
| 9 | S24 tail flap | FIXED. Mouth closes at 52.50 (phrase ends 52.51). |
| 10 | `s24-hear` eye close | FIXED. Eyes stay open through 54.2 to 57.1; `s24-after` lowers them by 58.4. |
| 11 | D2 screen lit after the click | FIXED. Cut 85.93, click transient 85.99, the screen dims from 86.00 and is dark by 86.03. |
| 12 | Pills early | FIXED. The fades start 0.10 s before the narrator's onsets (110.42, 115.72, 116.95); pills x 60 to 940, y 1150 to 1442, clear of the right buttons. |
| 13 | Diya near y 1500 | FIXED. At the end of the push (95.4) the bowl base is at about y 1465 and the flame tip at about 1340, so all of it is above y 1480. |
| 14 | Designed freezes | Only EC is left (issue 8). |

## 4. Say-see (one row per line)

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.30 to 4.38 | Nani "Bitiya... is Diwali aa jaaun? Kuch din?" | BG bag (voice over, designed), dissolve 1.50, N2 `n2-hope` flap (96 percent of speech frames) | MATCH |
| 5.70 to 10.41 | Mummy "Agli Diwali..." | F3, flap 100 percent | MATCH |
| 10.61 to 12.11 | (reaction) | N3: the smile stops at 10.61, `n2-hit` | MATCH |
| 12.37 to 14.96 | Nani "haan haan... theek hai" | N3 `n2-brave` flap (98 percent), `n2-fall` after | MATCH |
| 24.03 to 30.80 | Nani "Munna beta... kheer banayi hai" | K1a `k-up`, `k-down`, flap (94 percent) | MATCH |
| 32.88 to 37.27 | Mama (phone) | K1b wince, `k1b-hurt` from 34.90; drop 37.52 | MATCH (voice over, designed) |
| 46.87 to 52.51 | Nani "Sourabh... dekh lungi tumhe" | P1 tap to 46.87 then S24 (flap slow in the first half, issue 6) | MATCH |
| 54.29 to 56.97 | Beta "Haan Nani! Pakka..." | S24 listening, `s24-hear` | MATCH |
| 69.48 to 74.44 | Papa (phone) | CF-4, then S26 (dissolve, issue 1) | MATCH |
| 76.95 to 83.95 | Nani "Nahi nahi, rehne do... Sabko Happy Diwali kehna" | S26 `s26-brave` flap (100 percent), `s26-break` after | MATCH |
| 109.10 to 117.56 | Narrator (share, comment, follow) | BG bag, pills on the words | MATCH |

## 5. SFX on picture

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| flicks (8) | 21.34, 21.94, 22.54, 43.52, 44.12, 65.53, 66.13, 98.58 | page starts to lift | +1 frame (98.58 is inside the fade up from black) |
| settle taps | 23.14, 44.72, 66.73 | last page comes to rest | 0 to 1 frame |
| horn / K1b | 32.51 | swap 32.53 | +1 frame |
| spoon on bowl | 41.24 | spoon swap 41.27 | +1 frame |
| keys | 67.93, 68.38, 68.91 | digits 9, 94, 947 | within 2 frames |
| PW tick (silent) | 61.60 | 11:58 to 11:59 at 61.63 to 61.67 | +1 to 2 frames |
| end key | 85.93 (transient 85.99) | hard cut 85.93, screen dark 86.03 | OK |
| flame out | 97.53 | last lit frame 97.50, black (ember only) from 97.533; music falls from -21 to -38 dB RMS in the 97.53 window, the gust tail dies by 97.79 | 0 frames. PASS |
| silence | 97.79 to 98.52 | black | true digital zero (0.73 s) |
| festival | 98.52 to 103.13 | aerial push from black, fireworks | -16 to -22 dB RMS, clearly audible; HARD cut at 103.13 to -30 to -37 (courtyard). PASS |
| bag silence | 105.93 to 108.93 | BG | -55 dB RMS (near silence, not digital), narrator 108.93. PASS |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 118.63 s (video stream 118.60). Clock 118.63. PASS.
- blackdetect: 97.53 to 98.60 only (the designed black). freezedetect: 103.43 to 105.67 only (issue 8).
- silencedetect (-45 dB, 1 s): 105.97 to 108.24 only (the designed bag silence).
- flicker_scan: 3558 frames, 0 flash. dropout_scan: 0 suspect.
- ebur128: -14.0 LUFS integrated, true peak -1.9 dBTP, LRA 16.1. PASS.
- Null test against radio-E.wav: -53 dB residual at 0 offset (AAC), -16 dB at 512 samples, so it is sample aligned and is the one mix.
- check_framing: gate ok (all camera scales at most 1.1).
- Joins: p1/p2 inside the 21.84 to 22.84 year dissolve (frame diffs at most 4.6, no spike); p2/p3 inside 65.93 to 66.63 (at most 1.8); p3/p4 is the fade up from black at 98.53. One calendar, no doubled page. PASS.
- Darkening by year (frame / face luma): 2019 day 131/141 to 159, 2019 night 82/129, 2022 74/118 then 59/94, 2024 43/90 and 43/87, H3 26, 2026 28/80 and 28/92, H4 24/82, LY 20/81. Each year is darker and every face stays readable. PASS.
- Her eyes in LY: heavy 90.9, slow blink 91.6 to 91.9, half open 92.15, closing 92.2 to 93.9, fully closed and held 93.9 to 95.6. PASS.

## 7. What is genuinely good (do not break)

- The flame-out: the music cut and the black land on the same frame (97.533), the gust tail dies in 0.26 s, then 0.73 s of true silence, then the festival comes up with the picture. It lands hard.
- The festival-to-courtyard hard sound cut at 103.13, and the 3 s of near silence on the bag before the narrator.
- The calendar is now locked to its sounds, and the settle taps land exactly as the page comes to rest.
- The joins are invisible and the reel plays as one mix.
- The light steps down every year and her face is always readable; the eye close in LY is slow and complete.
- Lip flap on Mummy, and on Nani's 2019, 2022 and 2026 lines, is 94 to 100 percent, with closed mouths in the pauses.
