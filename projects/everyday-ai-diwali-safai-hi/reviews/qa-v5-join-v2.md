# QA: out/v5/join-v2-draft-1.mp4 (full reel, 119.17 s, p1-v2-draft-2 + p2-v2-draft-2 + p3-v2-draft-2 + p4-v2-draft-1)

Reviewer: independent QA (reel-qa skill, full-reel mode), 2026-10-22. Sources: STORYBOARD-v5.md (v2 PASS, sections B, C,
D, J, K, L; L is the clock), SCENES-v5.md, ART-MAP.md, media/sfx/v5/timeline.json, media/sfx/v5/radio-D.wav,
video/compositions/v5-p1..p4.html, media/sfx/make/radio_v7.py. Frames and strips are in the scratchpad, not the project.

## 1. Verdict: FAIL (1 critical, 7 major, 6 minor)

The joins, the flame-out, the black, the loudness and the year-by-year darkening are all good. It fails on: the
"Diwali 2019" leaf missing from the hook (critical), two smiles that break the face arc, four pose crossfades that
show doubled arms (the three-hand risk is real, plus one more on the horn and one on CF-5 to CF-1), the calendar flick
sounds landing about 0.3 s before the visible page turn, and a visible extension seam in the lying wide.

## 2. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 0.00 to 3.47 | critical | key text missing | The calendar leaf "Diwali 2019" is NOT on screen in the hook (frame 0 top-left is bare wall). The code means it to be on (`gsap.set(cal, {opacity:1})`, fade out at 3.47), but the later `tl.fromTo(cal, {opacity:0}, ...)` at 25.29 renders immediately and sets opacity 0 from frame 0. The viewer first sees "2019" only as it flips away at 25.3. | **p1 (v5-p1.html, the leaf fade-in at 25.29):** add `immediateRender: false` to that `fromTo` (or replace it with `tl.set(cal,{opacity:0},3.67)` plus `tl.to(cal,{opacity:1,duration:0.15},25.29)`). Re-check frame 0 shows the leaf. |
| 2 | 22.54 to 23.99 (CF-5) | major | face arc (smile) | CF-5 has no face patch, so the drawn base plays: a warm, eyes-closed, contented smile while she lights the diya alone (full-res crop at 23.1 and 23.6). Section B: CF-5 and CF-1 = `cf1-quiet`, no smile. | **p1:** a no-smile face cell for `clock-cf5c` (eyes on the flame, lips pressed), batched into the next FB retry image, placed like `cf1-quiet`. If no image is spent: move the CF-5 to CF-1 change earlier (23.45, right after the wick catches) so the smile is under 0.4 s and mostly hidden by the match flare. |
| 3 | 25.29 to 28.09 (K1a, year dissolve and establishing) | major | face arc (smile) | The K1a drawn base reads as a full warm smile (cheeks lifted, eyes crescent, crops at 26.6 and 27.5), as bright as 2019's packing, right after 2019's hurt. B wants hope smaller every year. | **p2 (v5-p2.html, K1a patches):** show `k-up` (pleading, brows pinched) from the dissolve start 25.29 through the establishing beat to "Munna", then `k-down` and `k-up` as now. No new art. |
| 4 | 36.80 to 36.93 (K1a to K1b on the horn) | major | hands (arm ghosting) | The 8-frame crossfade swaps two arm poses: for about 4 frames there are two right arms, two phones (one at the ear, one at the face) and a doubled face. | **p2:** make the K1b swap a hard swap (0 to 2 frames) exactly on the horn 36.76; the horn and the swell carry it. |
| 5 | 45.55 to 45.80 and 46.30 to 46.63 (CF-2, `cf2-spoon`) | major | hands (three-hand risk) | Both spoon fades (8 and 10 frames) show the arm at the bowl and the arm at the lips at once, plus two spoons and a doubled face (frame 46.47 at full size: ghost arm and spoon over the face). | **p2 (v5-p2.html line 309):** replace `fade(sp,0,1,L(45.52),8)` and `fade(sp,1,0,L(46.30),10)` with 1 to 2 frame swaps (`tl.set` opacity), ideally the second on a blink. |
| 6 | 23.99 to 24.25 (CF-5 to CF-1) | major | hands (arm ghosting) | 8-frame crossfade between "hands lighting the diya" and "hands in her lap": doubled arms and a doubled body for 5 frames. | **p1 (v5-p1.html line 200, `xf("cf5","cf1",23.99,8)`):** 2 frames, or a hard swap. |
| 7 | 25.45, 25.90, 26.35, 47.95, 48.45, 69.05, 69.55, 100.13 | major | SFX sync (calendar) | Every paper flick sound lands about 0.30 s before the page visibly turns. The turn is `rotationX 0 to -88, 0.40 s, sine.in`: the page barely moves for 0.2 s, curls and vanishes at t+0.40. Measured mid-curl: 25.77, 26.17, 26.63; 48.30, 48.77; 69.40, 69.87; 100.42. Settle taps (26.80, 48.95, 70.05) are on time. | **Picture side (keeps the approved mix):** in `turn()` of v5-p1, p2, p3 and p4 change the ease to `power2.out` and the duration to 0.32 s, so the page lifts on the sound and is gone by t+0.32. (Sound side alternative: `radio_v7.py` `flips()` places each flick at tp + 0.28.) |
| 8 | 93.28 to 98.0 (LY wide, p3) | major | extended-edge seam | The right extension of `l1-unlit-ext.png` shows: a vertical line at frame x about 975 to 985 from the wall plinth (y about 980) down through the ground to y about 1600, with mirrored ground texture to its right. It is outside the button zone above y 900 and below y 1500, and it stays through the push. | **p3 asset:** rebuild the right extension with a 150 px feathered blend from the source (no mirroring) and a soft darkening vignette over the right 120 px; or reduce the panel offset so less extension is on screen. Recheck at 97.3 (push end). |
| 9 | 56.49 to 56.85 (S24) | minor | lip flap | The mouth holds one half-open shape under the tail of "tumhe" (speech to 56.85, about 0.35 s). All other lines flap well (Mummy 87 of 87 speech frames, Nani 01 65/67, 03 25/27, 04 125/132, 09 109/110 with a mouth change within 3 frames). | **p2:** continue the `s24-m1/m2` alternation to 56.85, closed at 56.90. |
| 10 | 59.10 to 61.6 (S24 `s24-hear`) | minor | face arc (taste) | At 61.0 the eyes close over a soft closed smile; it reads close to happiness rather than "one breath of relief". | **p2:** hold the eyes open (no blink inside `s24-hear`) or move `s24-after` to 61.80. Optional. |
| 11 | 89.50 to 90.05 (D2) | minor | say-see | After the end-key click (sound 89.54, cut 89.50) the screen stays lit "BITIYA 00:16" for about 0.5 s; storyboard: dark just after the click. | **p3:** screen-off at 89.55 (2 frames). |
| 12 | 110.55, 117.10 | minor | pills | "Share" starts 0.45 s before "share" (111.03), full at 110.87; "Follow" starts 0.40 s before "follow" (117.49). "Comment" is on its word (50 percent at 115.92 vs 115.94). | **p4:** start each pill fade 0.10 s before its word (Share 110.93, Follow 117.39). |
| 13 | 97.0 to 98.0 (LY push end) | minor | safe zone | The diya's bowl base reaches y about 1490 at the end of the push (flame and bowl above 1480, base rim just below). Still above the 1500 line. | **p3:** `FY` 1430 to 1415. |
| 14 | 9.77 to 16.43, 18.83 to 21.37, 67.3 to 68.93, 104.97 to 107.2 | minor | everything moves | freezedetect flags these designed sad holds; only face patches, a falling leaf, flames or motes move. Designed (sad mode), mouths checked under speech (not frozen). | None, or accept as designed. |

## 3. Joins (the three crossfades)

| Join | Window | Picture | Sound | Verdict |
|---|---|---|---|---|
| p1 to p2 | 25.8 to 26.6 | Inside the 2019 to 2022 year dissolve. Luma curve smooth (82 to 67 to 77), frame diffs 0.8 to 3.1, no spike, no flash. One calendar, no doubled page; pages 2020 and 2021 turn cleanly across it. | continuous | PASS |
| p2 to p3 | 69.3 to 70.1 | Inside the 2024 to 2026 dissolve; luma 31 to 25 to 35, smooth. One calendar; 2025 and 2026 pages clean. | continuous | PASS |
| p3 to p4 | 100.08 to 100.48 | Out of black into AV; fade-up smooth (luma 0 to 48 over 0.6 s), no flash. "2026" page fades in then turns to "Agli Diwali". | continuous | PASS |

Audio null test: the MP4 audio against `radio-D.wav` leaves -69 dB RMS residual at zero offset (-15 dB at 512 samples
off): the reel's sound IS the one continuous mix, sample aligned. MP4 audio ends 33 ms short of the mix, inside the final
digital zero.

## 4. Say-see (one row per line)

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.30 to 4.50 | Nani "Bitiya... is Diwali aa jaaun? Kuch din?" | N2, `n2-hope` flap, her warm hope (the arc's top) | MATCH |
| 4.70 to 9.81 | Mummy "Agli Diwali..." | F1 (mattresses) then F3, flap on every phrase | MATCH |
| 9.81 to 11.31 | (reaction) | N3 `n2-hit` | MATCH |
| 11.39 to 14.34 | Nani "haan haan... theek hai" | N3 `n2-brave` flap; `n2-fall` from 14.60 | MATCH |
| 28.09 to 35.19 | Nani "Munna beta... kheer banayi hai" | K1a flap, `k-down`, `k-up` (but see issue 3 for the base before it) | MATCH |
| 36.95 to 41.77 | Mama (phone band) | K1b, phone to her face, wince, `k1b-hurt`; line drop 41.77 | MATCH (voice over, by design) |
| 51.04 to 57.05 | Nani "Sourabh... dekh lungi tumhe" | P1 tap insert to 51.32 (voice over hands), then S24 flap | MATCH (tail, issue 9) |
| 58.60 to 61.58 | Beta "Haan Nani! Pakka..." | S24 listening, `s24-hear` | MATCH |
| 72.78 to 78.23 | Papa (phone band) | CF-4 then S26 on "Woh andar" | MATCH |
| 80.23 to 87.68 | Nani "Nahi nahi, rehne do... Sabko Happy Diwali kehna" | S26 brave flap, `s26-down` in the pause; `s26-break` after (full res: corners down, chin, no smile) | MATCH |
| 109.48 to 118.37 | Narrator (share, question, comment, follow) | BG bag dimming, pills (issue 12) | MATCH |

## 5. SFX on picture

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| match strike | 23.04 | match flare appears 23.04 | 0 |
| flicks (8) | see issue 7 | page turn | about -0.30 s (sound early) |
| settle taps | 26.80, 48.95, 70.05 | last page lies down | within 2 frames |
| spoon on bowl | 45.49 | spoon held at the bowl | OK |
| horn / K1b swap | 36.76 | swap 36.80 | +1 frame |
| network drop | 41.77 | inside the shot (designed sound event) | n/a |
| keys | 71.48, 71.93, 72.46 | digits 9, 94, 947 appear | within 2 frames |
| end-key click | 89.48 (transient 89.54) | hard cut 89.50 | +1 frame; screen dark late (issue 11) |
| flame out | 99.08 | audio falls from -28 dB to digital zero over 99.075 to 99.105; picture black from frame 99.100 (99.067 still lit) | under 1 frame. PASS |
| far pops | 100.95 to 104.2 | about 0.6 s after each bloom (designed) | OK |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 119.167 s (clock 119.18). PASS.
- blackdetect: one black 99.10 to 100.13 (1.03 s), the designed black. silencedetect: 99.08 to 100.09 only (plus the
  0.8 s digital zero at the end). PASS.
- freezedetect: 0 to 3.5, 9.77 to 16.43, 18.83 to 21.37, 67.3 to 68.93, 104.97 to 107.2; all designed holds; mouth
  crops move under every line (issue 14).
- flicker_scan: 3575 frames, 0 flash. dropout_scan: 0 suspect.
- ebur128: -14.1 LUFS integrated, true peak -1.9 dBTP, LRA 17.8 (sad dynamics by design). PASS.
- check_framing: gate ok (all character scales at most 1.10; AV push to 1.5 is a no-character aerial).
- Safe zones: calendar leaf x 70 to 370, y 252 to 464; pills x about 330 to 750, y about 1150 to 1420; LY diya see issue
  13; no face or text under the right buttons.
- Darkening by year (mean frame luma / face box): 2019 day 129/131, 2019 night 80/107, 2022 74/105 then 59/96, 2024
  47/78 and 43/88, H3 26 (shape readable), 2026 26/73 and 24/64, LY 21/89. Each year darker, every face readable. PASS.

## 7. What is genuinely good (do not break)

- The flame-out: sound cut and black within one frame of each other, then a true 1 s black and silence. It lands.
- The three joins are invisible: they sit inside dissolves, one calendar, one continuous mix (null test -69 dB).
- The aerial push from black is smooth and ends on her dark courtyard; the match dissolve to EC works.
- Lip flap is tight on Mummy and on every Nani line; `s26-break` and `n2-hit` read exactly as written.
- The light steps down every year and her face stays readable; the D1 keypad with "BITIYA 9, 94, 947" sells the dial.
- Calendar pages read clearly at phone size and the multi-page flips sell the passing years (once the sound is on them).
