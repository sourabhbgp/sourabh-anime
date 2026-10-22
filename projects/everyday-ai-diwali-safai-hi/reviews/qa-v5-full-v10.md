# QA: out/v5/full-v10.mp4 (full reel, 124.93 s; p1-v5-draft-1, p2-v7-draft-1, p3-v9-draft-1, p4-v6-draft-2; mix radio-I.wav)

Reviewer: independent QA (reel-qa skill, full-reel mode), 2026-10-22. Sources: STORYBOARD-v5.md (M, N, O and the section O
timing table), SCENES-v5.md, ART-MAP.md, media/sfx/v5/timeline.json (section O clock), video/compositions/v5-p1..p4.html.
Crops of bad frames are in `reviews/qa-v5-full-v10/`; working sheets are in the scratchpad.

## 1. Verdict: FAIL (2 critical, 2 major, 5 minor; #5 and #8 are notes, not defects)

Both criticals are on the creator's "never again" list, and both are fixes in code only (no new art):
a face fading over another face (H4 into LY), and ghosting face patches (Mummy's eye swaps).

## 2. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 89.64 to 89.73 (H4 to LY) | critical | face over face | The H4 fade-out and the LY fade-in overlap by about 3 frames. At 89.70 her big H4 face (about 40 percent opacity) sits over the lying LY Nani, so the chins overlap: two Nanis at once. Frame: `qa-v5-full-v10/h4-ly-dissolve-89.70.png`. | **p3 (v5-p3.html lines 276 and 277):** start the LY fade-in only once X3 is fully out. Change `M(89.64)` on line 277 to `M(89.74)` so LY comes up from true dark. Or cut X3 hard to dark at 89.73. |
| 2 | 6.77 to 6.83, 7.87 to 7.93, 9.27 to 9.33 (F3, Mummy) | critical | ghosting face patch | The eye patches cross-fade over 5 frames (`fade(ms,...,5)`, `fade(md,...,5)`, `fade(mi,...,5)`). On the middle frames you see two sets of lids and grey, see-through irises. The 9.30 frame on "pakka" is the worst. Frames: `qa-v5-full-v10/mummy-eye-ghost-6.80.png`, `-7.90.png`, `-9.30.png`. | **p1 (v5-p1.html lines 317 to 320):** use hard swaps. Replace each `fade(X, 0, 1, t, 5)` with `tl.set(X, {opacity: 1}, t)` and hide the earlier patch on the same frame (`tl.set(ms, {opacity: 0}, 7.80)`, `tl.set(md, {opacity: 0}, 9.20)`). |
| 3 | 69.23 to 72.23 (CF-4, under Papa's line) | major | dead still under speech | freezedetect: 3.0 s with no change while Papa talks. She only listens, her mouth is shut and the camera does not move. | **p3:** give CF-4 a slow push 1.00 to 1.03 from 69.23 to 72.23 (like X3). A visible breeze on the shawl edge or the neem leaves would also work. |
| 4 | 46.87 to 48.83 (S24 wide, start of her line 06) | major | near-still under speech | freezedetect: 1.97 s. The push runs 1.00 to 1.02 over 13 s, which you cannot see. The lip flap is there but tiny at this size. | **p2 (v5-p2.html, camS):** a push of 1.00 to 1.05 over 46.70 to 59.98, or 1.00 to 1.03 over 46.87 to 52.62 and then hold. |
| 5 | 89.70 (LY wide) and 17.4 (E) | minor | continuity (checked) | Not a defect: the zip travel bag is the same (blue-grey, cloth handles, patch) in N2, the zip close-up, E, the LY wide and the bag at night. There is no cloth bundle anywhere and only clothes in the bag. | None. |
| 6 | 40.73 to 40.87, 43.07 to 43.13 (CF-2 to the pot insert and back) | minor | ghost figure | 4-frame dissolves: her body and face show faintly under the pot, and there are two bowls for a moment. It is not face over face, but it is the same ghosting family. | **p2 (`DISS` line 280):** use 0 frames (a hard cut) at 40.60 and 42.93, as the other H2 cuts already do. |
| 7 | 63.0 to 65.5 (H3 profile), also 60.2 (CF-3) | minor (check) | possible tear | At 2x, a pale grey streak runs down her cheek in front of the ear. It is probably a hair strand or an earring, but it can read as a tear trail, and the rule is no tears. | Sourabh or the builder checks it at full size. If it reads as a tear, paint it out of the CF-3 and H3 profile panel (the art fix is batched with the next face edits). |
| 8 | 89.70 (H4 dark dip) | minor | taste | Same moment as #1: after the fix, check that the dip actually reaches dark. | Covered by #1. |
| 9 | 124.13 to 124.90 | minor | fade | The fade to black is mostly in the last 0.4 s (luma 41 at 124.4, then 34 down to 3.4). The last frame is not quite black (luma 3.4), while the audio reaches digital zero at 124.63. | **p4:** run the fade linearly from 124.13 to 124.90 so it ends at opacity 1. |
| 10 | 44.5 to 46.1 (C1 combing) | minor | face (carried from v3 #5) | `c1-fragile` is still a soft, content closed smile. It is short and dim. It is not a bright smile, but it is the warmest face after 2019. | Optional: next face batch. |
| 11 | 5.5 to 10.4 | minor | not verified | "Amma" by ear, and playback in QuickTime end to end: not possible in this review. | The builder checks both before Sourabh sees it. |

## 3. Requested checks

| Check | Result |
|---|---|
| Nani's face, every 3rd frame, 2x crops (N2, N3, H1, CF-1, K1a/b, stare, CF-2, C1, S24, CF-3, H3, CF-4, S26, H4, LY) | No missing mouth, no toothy grin, no glow or haze, no pasted-looking patch. All face changes are hard swaps (K1b 32.51/34.90/37.52, S24 52.62/54.65/57.95/58.95, LY closed 91.60 to 91.87 then 93.10). LY: slow blink, then fully closed from 93.1 and held to 95.73. PASS, except #1 (the dissolve). |
| Mummy | Lip flap on her line PASS; eye patches ghost (#2). |
| Lip flap | 01 (0.48 to 4.38), 03, 04, 06, 09 (measured from mouth pixels: opens on every phrase 76.95, 78.00, 79.28 to 81.35, 81.88 to 83.95, closed in each pause and at 84.0), 02 Mummy. PASS. |
| Joins | p1/p2 inside the Y1 dissolve (page 2021 lifts on its flick, no doubled page); p2/p3 inside the Y3 dissolve; p3/p4 goes from the smoke through grey into O1 at 100.53 to 100.93; the audio is continuous. PASS. |
| Calendar flips (page starts to lift, compared with the flick sound) | 21.367/21.34, 21.967/21.94, 22.567/22.54, 43.533/43.52, 44.467/44.44, 65.533/65.53, 66.133/66.13, 100.667/100.63: all within 0 to 1 frame. The settle taps land as the page comes to rest. "Agli / Diwali" leaf on O1, spelled right. PASS. |
| Travel bag | The same zip bag everywhere, clothes only, no utensils, no cloth bundle. PASS. |
| Flame-out | Last lit frame 97.50, black (ember, then smoke) from 97.533. The smoke rises and curls 97.6 to 100.5, so it is not frozen (blackdetect and freezedetect hit only because it is so dark). PASS. |
| Bansuri ring-out | The tanpura and pulse release at 97.53. The long Sa holds at about -11 to -15 dB RMS to 99.3, then decays to about -40 by 99.55. Cricket 98.6, soft far cracker 99.65. Then no music. PASS (the ring is about 2 s, not 3: taste). |
| Empty house | O1 door, padlock, leaf drift; O2 dead tulsi; O3 clock; O4 upturned pot and unused diyas; O5 bag. No people. The O3 second hand steps on 105.567 to 105.633, 106.567 to 106.633 and 107.567 to 107.633, against ticks at 105.60, 106.60 and 107.60. PASS. |
| Narrator pills | Share in at 116.63 (word at 116.83), Comment 121.27 (121.43), Follow 122.40 (122.57): each fades in about 0.2 s before its word. They sit at x 124 to 876, y 930 to 1004, clear of every UI zone. PASS. |
| Safe zones | check_framing gate ok (scale at most 1.1). Calendar leaf at x 70 to 369, y 282 to 463. Pills as above. Safe-zone sheet clean. PASS. |
| Each year darker (mean luma) | 2019 day 143, night 83; 2022 80 then 73; 2024 47, 34, H3 24.5; 2026 24.4, 23.8, H4 21.9; LY 28 (lit by the diya). Darker every year (2026 only just below H3). PASS. |
| Loudness | -14.0 LUFS integrated, true peak -1.9 dBTP, LRA 10.4. PASS. |

## 4. Say-see (one row per line)

| Time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 0.30 to 4.50 | Nani "Bitiya... is Diwali aa jaaun? Kuch din?" | N2 packing, flap | MATCH |
| 5.50 to 10.61 | Mummy "Amma... agli Diwali pakka" | F3, flap (eye ghost #2) | MATCH |
| 12.19 to 15.15 | Nani "Haan haan... theek hai" | N3/N2b, flap | MATCH |
| 23.84 to 30.94 | Nani "Munna beta... kheer banayi hai" | K1a, flap3 | MATCH |
| 32.70 to 37.52 | Mama (phone) | K1b wince, hurt, fire cutaway, back on her by 37.27 | MATCH (voice over) |
| 46.59 to 52.62 | Nani "Sourabh... dekh lungi tumhe" | P1 tap, then S24 from 46.87, flap | MATCH (still, #4) |
| 54.15 to 57.13 | Beta "Haan Nani! Pakka..." | S24 listening | MATCH |
| 69.23 to 74.68 | Papa (phone) | CF-4, hard cut to S26 72.23 | MATCH (still, #3) |
| 76.68 to 84.13 | Nani "Nahi nahi, rehne do... Sabko Happy Diwali kehna" | S26, flap | MATCH |
| 112.13 to 123.44 | Narrator | O4 then the bag, pills on the words | MATCH |

## 5. SFX on picture

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| flicks (8) | see section 3 | page lifts | 0 to +1 frame |
| zip shut | 15.95 (heard about 16.15) | zip pull, close-up 16.07 | ok |
| drag | 16.83 (heard 16.95) | bag pushed under the charpai | ok |
| horn | 32.51 | K1b wince swap 32.53 | +1 frame |
| spoon on bowl | 41.24 | bowl insert | ok |
| end key | 85.93 | hard cut D2, screen dark 86.07 | ok |
| flame out | 97.53 | last lit frame 97.50 | 0 |
| clock ticks | 101.59, then every 1.00 s | O3 second hand steps on each | 0 to 1 frame |

## 6. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo; 124.93 s (video 124.90, 3747 frames). PASS.
- blackdetect: 97.53 to 100.60 only (the designed smoke beat, which moves).
- freezedetect: 46.87 to 48.83 (#4), 63.10 to 65.30 (H3 wait, designed, no speech), 69.23 to 72.23 (#3), 97.53 to 100.57 (the smoke, which moves but is too dark to register).
- silencedetect (-45 dB, 1 s): 123.27 to 124.95 only (after the narrator's last word, into the fade).
- flicker_scan: 3747 frames, 0 flash. dropout_scan: 0 suspect.
- check_framing: gate ok.

## 7. What is genuinely good (do not break)

- The flame-out, then the bansuri resolving on one long note under the smoke, then the cut to grey daylight: it lands.
- The calendar is locked to its sounds on every page, including the "Agli Diwali" page on the shut door.
- The O3 clock: the second hand steps exactly on the audible tick.
- The bag is one bag from the hook to the last frame, and it carries the open and the close.
- Hard face swaps everywhere in Nani's close-ups: no doubled lids on her.
- The light falls year by year and her face stays readable; the LY eye close is slow and complete.
