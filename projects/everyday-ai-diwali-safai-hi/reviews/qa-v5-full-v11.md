# QA: out/v5/full-v11.mp4 (full reel, 122.35 s; p1-v6-draft-1, p2-v8-draft-1, p3-v10-draft-1, p4-v6-draft-3; mix radio-J.wav)

Reviewer: independent QA (reel-qa skill, full-reel mode), 2026-10-23. Every frame was extracted (3670); faces were cropped
every 3rd frame at 2x (Nani in every shot, Mummy in F3), and every dissolve was checked frame by frame. Crops of bad frames
are in `reviews/qa-v5-full-v11/`.

## 1. Verdict: FAIL (4 critical, 4 major, 2 minor)

All four v10 fixes landed. But the frame-by-frame dissolve check finds **faces fading over other faces in p1** (4.40,
5.26, 10.23, 18.80). These dissolves were already in v10 and the v10 review missed them. They are on the creator's
"never again" list, so the reel fails. Every fix is a code change only (no new art), in p1 and p2.

## 2. v10 issues: re-check

| v10 # | Issue | v11 |
|---|---|---|
| 1 | H4 face over LY (89.64 to 89.73) | FIXED. 89.70 shows H4 alone, 89.73 is true black, LY comes up from 89.77 (p3 line 277 `M(89.74)`). |
| 2 | Mummy eye patches ghosting (6.80, 7.90, 9.30) | FIXED. Hard swaps on one frame (6.73, 7.83, 9.23). No doubled lids or see-through irises, and the blinks are clean (6.00, 8.55). |
| 3 | CF-4 dead still under Papa (69.23 to 72.23) | FIXED. Push 1.00 to 1.03, and freezedetect no longer hits. |
| 4 | S24 near-still (46.87 to 48.83) | FIXED. Push 1.00 to 1.05, front-loaded, and freezedetect no longer hits. |
| 6 | CF-2 to pot ghost (40.60, 42.93) | NOT FIXED, now WORSE: `DISS` gives 10 frames (it was 4). See #8 below. |
| 7 | Possible tear on the H3/CF-3 profile | CLEARED. At 3.5x (60.20, 63.50) it is a cheek wrinkle line, not a wet streak. |
| 9 | Fade to black ends short of black | Still minor: the last frame has luma 4.6 (#10). |
| 10 | C1 soft smile | Kept (taste). The smile is closed and dim, not bright. |

## 3. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 10.23 to 10.57 | **critical** | face over face | F3 to A1 dissolves over 10 frames. At 10.33 to 10.47, Nani's big face is half-transparent over Mummy's face and the girl's. Frames: `nani-over-mummy-10.40.jpg`, `p1-dissolves-strip.jpg` (row 1). | **p1** v5-p1.html line 214: `xf("f3", "a1", 10.23, 10)` becomes a hard cut, `hs("f3", "a1", 10.23)`. Set `aover` with `tl.set` (no fade) at line 215. |
| 2 | 18.80 to 18.93 | **critical** | face over face | H1 to F5 (the selfie) dissolves over 4 frames. At 18.87, Nani's face sits ghosted over the five selfie faces. Frame: `nani-over-selfie-18.87.jpg`. | **p1** line 223: `xf("h1", "f5", 18.80, 4)` becomes `hs("h1", "f5", 18.80)`. The shutter at 18.92 already justifies a hard cut. |
| 3 | 4.40 to 4.60 | **critical** | face over face | A1 to F1 dissolves over 6 frames. At 4.47 and 4.53, Nani's face ghosts over the room and the two running kids' faces. Frame: `face-over-kids-4.47.jpg`. | **p1** line 211: `hs("a1", "f1", 4.40)`. Cut `aover` with `tl.set` (line 212). |
| 4 | 5.26 to 5.46 | **critical** | face over face | F1 to F3 dissolves over 6 frames. At 5.33, Mummy's face and body ghost over the kids and the sofa: two compositions of her at once. Frame: `mummy-over-room-5.33.jpg`. | **p1** line 213: `hs("f1", "f3", 5.26)`. |
| 5 | 15.95 to 16.20 | major | ghosting | A4 to B1 over 8 frames: her face shows through her own hands on the zip at 16.03 to 16.10. Frame: `face-under-hands-16.07.jpg`. | **p1** line 219: `hs("a4", "b1", 15.95)` (the zip sound covers the cut). |
| 6 | 17.64 to 18.10 | major | ghosting | E to H1 over 15 frames: her face comes up through the charpai weave (17.90 to 18.00), so the face looks pasted on the weave. Frame: `face-through-weave-17.93.jpg`. | **p1** line 222: a hard cut at 17.64, or 3 frames at most. |
| 7 | 23.25 to 23.65, 35.70 to 36.10, 37.00 to 37.40 | major | ghosting | The pot and fire cutaways fade over 12 frames, so her face ghosts through the pot (23.40) and the fire (35.87, 37.23). Frames: `face-through-pot-23.40.jpg`, `k1b-over-fire-35.87.jpg`, `fire-over-k1b-37.23.jpg`. | **p2** v5-p2.html lines 404 and 405: replace the three `fade(..., 12)` with `tl.set` at the same times (sPot off at L(23.25); sFire on at L(35.70) and off at L(37.00)). |
| 8 | 40.60 to 40.93, 42.93 to 43.27 | major | ghosting | CF-2 to the pot insert and back now dissolve over 10 frames: her face and body show under the pot, with two bowls. Frame: `cf2-under-pot-40.77.jpg`. | **p2** line 280: `[40.60, 0]` and `[42.93, 0]`. |
| 9 | 19.84 to 20.33 | minor | check | F4 to CF-1 is a 15-frame match dissolve, from Mummy's door flame to Nani's lit row. No face overlaps a face (Mummy is at the right edge and Nani is small, at the left), but check that it stays so. | None, or 8 frames. |
| 10 | 121.55 to 122.35 | minor | fade | The last frame has luma 4.6 (not black). The audio ends cleanly. | **p4** line 264: end the fade at 122.30 (duration 0.75) or use `"none"` easing. |

The fix pattern: in this reel, every dissolve between two shots that both show a face, or show a face over a busy
picture, becomes a hard cut or a dip through dark (as was already done at 59.73 and 89.73). Keep only the year dissolves
through the veil (Y1 21.84, Y2 43.9, Y3, the 100.53 grey).

## 4. Requested checks

| Check | Result |
|---|---|
| Nani's face, every 3rd frame, 2x crops (N2, A2, A3, H1, CF-1, K1a/b, K1c, CF-2, C1, S24, CF-3/H3, CF-4, S26, LY) | No missing mouth, no doubled corners, no toothy grin (the K1a open mouths at 3x show a thin dark gap, no teeth), no glow, no pasted patch inside a shot. Mouths close in pauses (K1a 25.2, 27.1, 31.0; S24 from 52.6; S26 between phrases and from 84.1). LY: slow blink 91.6 to 91.9, closed from 93.13 and held to 95.73. No random bright smile. PASS inside shots; FAIL at the cuts (#1 to #8). |
| Mummy (F3, 5.50 to 10.57) | Flap opens on syllables and closes in pauses. Eye swaps are hard. PASS. |
| Tear-like marks | None (the H3 line is a wrinkle). PASS. |
| Joins (21.94, 65.83, 100.53) | Seamless and inside the year dissolves. Calendar pages lift at 21.37, 21.97, 22.57, 43.53, 44.47, 65.57, 66.17 and 100.57, within 0 to 1 frame of the flicks (mix timing unchanged from radio-I before 112 s). PASS. |
| Travel bag | The same blue-grey zip bag in N2, the zip close-up, E, LY (under the charpai) and O5. Clothes only. No utensils, no bundle. PASS. |
| Flame-out and ring-out | Last lit frame 97.50, smoke 97.53 to 100.57 (moves). Audio unchanged from v10. PASS. |
| Empty house and clock | O1 to O5 hold no people; the door "Agli Diwali" leaf is spelled right. The O3 second-hand steps were verified in v10, and the p4 picture before 110 s is unchanged. PASS. |
| Narrator pills | Share is full at 115.33 (word 115.43), Comment at about 119.93 (word 120.01), Follow at about 120.60 (word 120.69). Each is on screen at least 1.6 s. They sit at y 930 to 1004, x 124 to 876, clear of the UI. PASS. |
| Safe zones | check_framing gate ok. PASS. |
| Each year darker (mean luma) | 2019 day 143, night 106; 2022 80; 2024 C1 40, S24 36, H3 31; 2026 CF-4 27, S26 26; LY 30 (the diya). PASS. |
| Loudness | -14.0 LUFS integrated, true peak -1.9 dBTP, LRA 10.6. PASS. |

## 5. Say-see (one row per line)

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.30 to 4.50 | Nani "Bitiya... is Diwali aa jaaun? Kuch din?" | N2, flap | MATCH |
| 5.50 to 10.61 | Mummy "Amma... agli Diwali pakka" | F3, flap | MATCH |
| 12.19 to 15.15 | Nani "Haan haan... theek hai" | A3, flap | MATCH |
| 23.84 to 30.94 | Nani "Munna beta... kheer banayi hai" | K1a, flap | MATCH |
| 32.70 to 37.52 | Mama (phone) | K1b wince, fire cutaway | MATCH (voice over) |
| 46.59 to 52.62 | Nani "Sourabh... dekh lungi tumhe" | S24 with push, flap | MATCH |
| 54.15 to 57.13 | Beta (phone) | S24 listening | MATCH |
| 69.23 to 72.20 | Papa (phone) | CF-4 with push | MATCH |
| 76.68 to 84.13 | Nani "Nahi nahi, rehne do... Sabko Happy Diwali kehna" | S26, flap | MATCH |
| 112.13 to 121.35 | Narrator (new, shorter take) | O5 bag, pills on the words | MATCH |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo; 122.35 s (3670 frames). PASS.
- blackdetect: 97.53 to 100.60 only (the designed smoke). freezedetect: 63.10 to 65.30 (H3 wait, no speech, designed) and
  97.53 to 100.57 (the smoke). The two v10 freezes under speech are gone.
- silencedetect (-45 dB, 1 s): none.
- flicker_scan: 3670 frames, 0 flash. dropout_scan: 0 suspect. check_framing: gate ok.

## 7. What is genuinely good (do not break)

- The hard face swaps everywhere inside shots: Nani and now Mummy too.
- The 89.73 dip to true black, then the LY wide: the model for every other face transition.
- The pushes on S24 and CF-4: the frame breathes without calling attention to itself.
- The new narrator take is tighter, and the pills land just before each word.
- The year-by-year darkening and the one bag from the hook to the last frame.
