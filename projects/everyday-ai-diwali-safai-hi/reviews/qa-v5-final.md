# QA: out/final-instagram.mp4 (full reel, pre-publish; 122.15 s; p1-v6-draft-2, p2-v8-draft-2, p3-v10-draft-1, p4-v6-draft-5; mix radio-K.wav)

Reviewer: independent QA (reel-qa skill, full-reel mode), 2026-10-23. All 3664 frames extracted. Faces (Nani in every
shot, Mummy in F3) cropped every 3rd frame (791 crops), with 2x and 3x zooms on mouths and eyes at key moments. Every
transition found by a per-frame scene score was checked frame by frame (6 before to 12 or more after). Working images are
in the QA scratchpad (not in the project).

## 1. Verdict: NOT POSTABLE YET (1 critical, 2 major, 4 minor)

**Technical score: 8 / 10.**

All ten v11 issues are fixed or improved. The p1 dips are clean (one hard swap under the dark frame, never two faces).
But two p1 dissolves that v11 did not list still show faces over another picture, and the H3 phone-insert dissolves
in p2 ghost her through the insert. All three are code changes only (no new art, no new audio). Fix them and the reel
is postable; nothing else blocks.

## 2. v11 issues: re-check

| v11 # | Issue | Final |
|---|---|---|
| 1 | F3 to A1 face over face (10.23) | FIXED. Dip: Mummy dims to 10.20, Nani alone and dark at 10.23, up by 10.40. No overlap. |
| 2 | H1 to F5 (18.80) | FIXED. Dip, hard swap at 18.80 under the dark. |
| 3 | A1 to F1 (4.40) | FIXED. Dip, one picture per frame. |
| 4 | F1 to F3 (5.26) | FIXED. Dip, one picture per frame. |
| 5 | A4 to B1 (15.95) | FIXED. Hard cut at 15.97. |
| 6 | E to H1 (17.64) | FIXED. Hard cut at 17.67. |
| 7 | Pot and fire cutaways (23.45, 35.80, 37.20) | FIXED. Hard cuts, single frame each. |
| 8 | CF-2 to pot insert and back | FIXED. Hard cuts now at 40.77 and 43.10; the spoon (41.24) still lands on EB. |
| 9 | F4 to CF-1 match dissolve (19.84) | NOT CHANGED. Re-rated major below (#2), by the creator's "ghosting" rule and v11's own fix pattern. |
| 10 | End not black | IMPROVED. The last frame (122.13) is luma 0.2, but only that one frame is black (#7). |

## 3. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 19.33 to 19.40 | **critical** | face over picture | F5 (selfie) to F4 (Mummy's door) is a 4-frame dissolve. At 19.37 the five selfie faces and the sofa sit half-transparent over the doorway and the red-sari woman: two compositions at once. This is the same pattern as v11 #2 (also 4 frames, rated critical). | **p1** v5-p1.html line 233: `xf("f5", "f4", 19.30, 4)` becomes `hs("f5", "f4", 19.30)`. |
| 2 | 19.97 to 20.30 | major | ghosting | F4 to CF-1 is a 15-frame dissolve. From 20.03 to 20.20, Mummy fades out as a ghost over Nani's courtyard while Nani comes up half-transparent over the red-sari woman's body. No face sits directly on a face, but both people are see-through at once. | **p1** line 234: `xf("f4", "cf1", 19.84, 15)` becomes `dip("f4", "cf1", 19.84)` (the same treatment as the other face changes). If the flame-to-flame match matters more, keep the dissolve at 4 frames at most. |
| 3 | 60.70 to 60.93 and 62.73 to 63.00 | major | ghosting | CF-3 to the phone insert (12 frames) and back (15 frames). Her seated body and face show through the plinth and the phone (60.77 to 60.83), and the 11:58 screen floats over the door (60.63 to 60.70). Coming back, she rises through the dark phone (62.80 to 62.93). Same class as v11 #7. | **p2** v5-p2.html line 489: `fade(pw, 0, 1, L(60.53), 12)` becomes `tl.set(pw, { opacity: 1 }, L(60.53))`. Line 495: `fade(pw, 1, 0, L(62.63), 15)` becomes `tl.set(pw, { opacity: 0 }, L(62.63))`. Or use a short dark dip like the one at 59.73. |
| 4 | 74.75 to 76.30 | minor | mouth held open | S26 `-part` reaction after "bulaaun?": lips parted, with a thin pale band of upper teeth, held 1.55 s in silence. It is a designed acting beat (not a stuck flap), and v11 passed it, but it sits close to the "mouth frozen open in pauses" and "toothy" items on the never-again list. | Optional: close the lips from about 75.6 (swap to `-decide` earlier), or keep it as acting. Creator's call. |
| 5 | 21.97 to 22.40 | minor | designed year dissolve | Y1: Nani's seated figure ghosts through the kheer pot insert. It is a year dissolve that v11 said to keep, and no face sits on a face. | None (keep), or note for the creator. |
| 6 | 66.03 to 66.47 | minor | designed year dissolve | Y3: her small profile fades out under the phone-and-diya hands. It is a kept year dissolve with a dark veil. | None (keep). |
| 7 | 122.10 to 122.15 | minor | end black | Only the very last frame is pure black (122.07 luma 6.4, 122.10 luma 2.8, 122.13 luma 0.2). The audio is clean digital zero from 121.86. | **p4** line 264: end the fade at 121.95 (`fade(endB, 0, 1, R(121.30), 0.65, "sine.in")`, then the `tl.set` at R(121.95)) so about 5 frames are true black. |

## 4. Requested checks

| Check | Result |
|---|---|
| Nani's face, every 3rd frame (N2, A1, A2, A3, A4, H1, CF-1, K1a/b/c, EA, ES, EL, C1, S24, CF-3, H3, CF-4, S26, LY) | Inside shots: no ghosting, no pasted patch, no doubled mouth corners, no missing mouth, no glow. K1a open mouths show a dark gap with no teeth. All face changes are hard swaps on one frame (for example K1a to wince 32.53, to hurt 34.90, S24 listen 52.63, pakka 54.65, S26 swaps). LY: eyes close by 93.13 and stay closed to the cut. PASS (S26 `-part` noted, #4). |
| Mummy (F3, 5.30 to 10.20) | Flap opens on syllables and closes in pauses; eye swaps are hard (6.73, 7.83, 9.23). PASS. |
| Random bright smiles | None. A1 at 10.27 to 10.60 is a soft closed smile on "pakka" (hope before A2); C1 and S24 `pakka` are closed and dim. PASS. |
| Tear-like marks | None. The LY wide (89.8 to 90.7) has eye and nose highlights at 3x, no wet streak. PASS. |
| Transitions | Dips at 4.40, 5.26, 10.23, 18.80, 59.73, 89.73: one picture per frame under the dark. Hard cuts at 10.63, 12.07, 15.40, 15.97, 17.67, 23.47, 32.53, 34.90, 35.80, 37.20, 37.53, 39.03, 39.60, 40.77, 43.10, 44.27 (in the Y2 near-black), 46.13, 46.87, 69.23, 72.23, 85.93, 86.73, 90.73, 95.73: clean. B1 to E (16.50, 12 frames) is hands to hands with no face: fine. Fails: #1 to #3. |
| Joins (21.94, 65.83, 100.53) | Seamless, inside the year dissolves; same style, colour and loudness. PASS. |
| Calendar flips on sound | Picture: 21.97, 22.57, 43.53, 44.47, 65.57, 66.17, 100.57 (Agli Diwali). radio-K is sample-identical to radio-J before 32 s and from 38 to 54, 58 to 69 and 75 to 100 s, so the flicks v11 verified are unchanged. PASS. |
| Mix changes from radio-J | Only the three phone-voice spans (32 to 38, 54 to 58, 69 to 75 s, about -28 dB difference: the phone treatment), a tiny change at 100 to 111 s (-49 dB) and the new narrator from 112 s. Final audio matches radio-K exactly (correlation 1.000, offset 0 ms at 10, 50, 90, 116 s). |
| Travel bag | The same blue-grey zip bag in N2, the zip insert (clothes only), E under the charpai, the LY wide (under the charpai) and O5. No utensils inside or beside it; the brass pot and clay pots are only at the cold chulha (O4). PASS. |
| Lip flap sync | Nani N2, A3, K1a, S24, S26 and Mummy F3 flap with their lines and close in pauses; listeners stay closed under phone voices (K1b, S24 54 to 57, CF-4). PASS (one designed hold, #4). |
| Flame-out and ring-out | Flame shrinks 97.20 to 97.50, out at 97.53, smoke moves 97.53 to 100.57. Audio unchanged in this span. PASS. |
| Empty house and clock | O1 to O5 hold no people; the O3 clock and shelf (105.37 to 107.7) unchanged from v11, where the second-hand steps were verified; audio there differs from radio-J by only -49 dB. PASS. |
| Narrator pills | Share full at 115.05 (word 115.13); Comment full at 119.57 (onset measured 119.65); Follow full at 120.35 (onset about 120.47, after a gap 120.37 to 120.45). Each is on screen at least 1.7 s; all three fade with the end. Latin, spelled right. PASS. |
| Safe zones | check_framing gate ok. Pills at y 930 to 1004, x 124 to 876; the calendar card sits below y 230. Nothing under the right-hand UI. PASS. |
| Each year darker (mean luma) | 2019 day 143, night 80; 2022 80; 2023 74; 2024 C1 49, S24 36, H3 26; 2026 CF-4 27, S26 26, LY 30 (the diya). Then the grey empty house (O1 118, O5 65). PASS. |
| Loudness | -14.0 LUFS integrated, true peak -1.9 dBTP, LRA 10.4. PASS. |
| Pure black end | Audio: digital zero 121.86 to 122.15. Picture: only the last frame is black (#7). |

## 5. Say-see (one row per line)

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.30 to 4.50 | Nani "Bitiya... is Diwali aa jaaun? Kuch din?" | N2, flap | MATCH |
| 5.50 to 10.61 | Mummy "Amma... agli Diwali pakka" | F3, flap | MATCH |
| 12.19 to 15.15 | Nani "Haan haan... theek hai" | A3, flap | MATCH |
| 23.84 to 30.94 | Nani "Munna beta... kheer banayi hai" | K1a, flap | MATCH |
| 32.70 to 37.52 | Mama (phone) | K1b wince and hurt, fire cutaway | MATCH (voice over) |
| 46.59 to 52.62 | Nani "Sourabh... dekh lungi tumhe" | S24 with push, flap | MATCH |
| 54.15 to 57.13 | Beta (phone) | S24 listening, soft `pakka` | MATCH |
| 69.23 to 72.20 | Papa (phone) | CF-4 with push | MATCH |
| 76.68 to 84.13 | Nani "Nahi nahi, rehne do... Sabko Happy Diwali kehna" | S26, flap | MATCH |
| 112.13 to 121.15 | Narrator (share, comment, follow) | O5 bag, pills just before each word | MATCH |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo; 122.15 s, 3664 frames. PASS.
- blackdetect: 97.53 to 100.60 only (the designed smoke). freezedetect: 63.10 to 65.30 (H3 wait, no speech, designed) and
  97.53 to 100.57 (the smoke). No freeze under speech.
- silencedetect (-45 dB, 1 s): none.
- flicker_scan: 3664 frames, 0 flash. dropout_scan: 1 suspect (frame 307, 10.23): the designed dark frame of the
  F3 to A1 dip, not a dropout.
- check_framing: gate ok.

## 7. What is genuinely good (do not break)

- The p1 dips: every face change from the hook to the selfie now passes through one dark frame with a single picture.
- Every in-shot face change is a hard swap; no doubled lids, corners or see-through features anywhere.
- The year-by-year darkening, the one bag from the first frame to the last, and the flame-out into smoke.
- The narrator's pills land just before each word, and the audio ends in true digital silence.
