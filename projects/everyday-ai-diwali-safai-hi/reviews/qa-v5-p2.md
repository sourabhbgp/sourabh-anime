# QA: v5 p2 draft 1 (`out/v5/p2-draft-1.mp4`, reel 18.991 to 49.082: 2022 Mama, 2024 Beta)

Reviewer: independent QA (reel-qa skill), 2026-10-22. Times are REEL seconds (local = reel - 18.991).

## 1. Verdict: PASS (with 2 majors to fix before the final)

No critical, no MISMATCH, no continuity break, 2 majors. The light rule (Sourabh's "Light dies with the diyas") is
broken between 2022 and 2024, and the 2024 wait ends with her face too dark to read. Both are grade fixes, no art.

## 2. Issues

| # | Reel time | Severity | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 34.365 to 45.582 (C1, P1, S24) | major | light rule | 2024 opens BRIGHTER than 2022 ends. Mean frame luma: K1a 77, CF-2 (2022 wide) 63, C1 69, P1 82, S24 69. The 2024 courtyard is evenly lit like early evening; the 4 diyas light nothing. The rule asks 4 diyas = "a small pool around her and the phone", darker than 2022. Frames `f2/p2_14.0.png` vs `p2_15.6.png`, `p2_18.0.png`. | Whole-frame grade on C1, P1, S24: brightness about -20 percent (target mean luma 50 to 55), saturation -30, cooler (blue-grey), plus a tighter vignette than CF-2 so the frame falls off outside her and the diyas. Keep her face at or above the S26 level (S26 face is readable at mean 36 frame luma). |
| 2 | 47.282 to 49.082 (CF-3 after the screen dies) | major | light rule floor | Darkest frames of the part (frame mean 9). Her profile face crop: mean 17, max 60 of 255. At phone size, low brightness, her eye and mouth do not read; she is a grey shape. The rule's floor: eyes and mouth always readable. Frames `f2/p2_29.5.png`, `f2/cf3face.png`. | Keep the frame dark but add a faint warm side light from the 4 diyas on her face and hands (soft radial, screen blend, around frame x 330, y 1000, radius about 160 px), or lower `dark3` so her face keeps max about 110 to 120. Check on a phone at 30 percent brightness. |
| 3 | 18.991 to 49.082 | minor | join consistency | The year leaf stays on screen the whole year (about 15 s in 2022 and in 2024). p3 fades it after 1.3 s, p1 hides it at 3.51, p4 after about 3 s. Viewers will see the card behave differently in 2026. | Fade the leaf out 1.3 s after each turn completes (as p3: `fade 0.3 s` at turn + 1.3), i.e. gone by about 20.8 and 36.2. Then the CF-3 `ldim` dim is not needed. |
| 4 | 34.365 to 34.95 (C1) | minor | safe zone | The new smartphone and the green-circle slip (the setup of the 2024 call) lie at y 1700 to 1850, under Instagram's caption. P1 shows them clearly next, so not a story break. | Accept, or shift C1's camera up about 120 px (scale stays 1.0) so the props sit above y 1500. |
| 5 | 34.95 to 35.70 (P1) | minor | text on screen | "Sourabh" on the call screen is up 0.75 s (rule 1.2 s). Her spoken "Sourabh..." follows at 35.70, so the name is heard anyway. | Accept, or start P1 0.3 s earlier (cut C1 at 34.65). |
| 6 | 33.015 (spoon_bowl), 34.615 and 35.065 (comb) | minor | SFX cause | The spoon and comb sounds play over still poses (CF-2, C1 are pose-only panels): nothing moves on the sound. | Give each a 3 to 4 frame cause: a tiny glint pulse on the spoon at 33.015; on C1 a 2 px vertical shift of the comb hand box is a part move (not allowed), so instead a soft hair-highlight flicker overlay on the comb at each stroke, or accept. |
| 7 | 32.30 to 34.365 (CF-2), 35.70 to 45.582 (S24) | minor | safe zone, count | Of the 10 diyas in CF-2, the one at her sack corner sits at y about 1860 (under the caption) and one chaura diya at x about 1022 (inside the right button band); in S24 one of the 4 is half cut by the right edge. Counts still read as "about 10" and "4". | Accept (storyboard and ART-MAP already flag it). |
| 8 | 45.582 to 49.082 (CF-3) | minor | prop read | The propped phone's lit screen reads 3/4 toward the camera rather than toward her (she is in profile at picture-left). | Accept, or narrow the pinned screen quad by about 30 percent in x so it reads more edge-on toward her. |
| 9 | 45.582 | minor | continuity (taste) | Her hair is loose in C1/S24 (combing) and in a bun in CF-3. "Later" covers it. | Accept. |
| 10 | whole part | minor | join | p2 has film grain; p1 and p3 have none (p4 has). Texture jumps at 18.991 and 49.082. | Pick one for the reel: add the same seeded grain to p1 and p3, or drop it here. |

## 3. Say-see table

| Reel time | Words (romanized) | On screen | Verdict |
|---|---|---|---|
| 19.78 to 26.55 | Nani: "Munna beta... didi toh nahi aa payi. Tum hi ek din aa jaao? Kheer banayi hai." | K1a, Nani single, flap on from 19.76, closed in gaps (blink at 23.10 in the 22.92 to 23.54 gap), k-down/k-up/k-proud on their phrases | MATCH |
| 26.561 | (horn, platform swells) | K1b pose swap on the horn: phone lifted off her ear, wince | MATCH |
| 27.12 to 31.52 | Mama (phone): "Amma, hum sasural ja rahe hain... train chhootne wali hai! Aapke paas jaldi aata h..." | K1b, she listens, mouth closed, hurt patch 28.70 | MATCH (phone voice heard only) |
| 31.765 | (three network tones) | K1b look patch 31.80, eyes on the dead phone | MATCH |
| 35.70 to 41.34 | Nani: "Sourabh... raat ko ek video call kar lena? Dekh lungi tumhe." | S24 from 35.70 (cut on her first word), flap opens 35.85 (0.15 s, inside tolerance), closed in the 39.59 to 40.13 gap | MATCH |
| 41.64 to 44.32 | Beta (phone): "Haan Nani! Pakka karta hoon, thodi der mein." | S24 bright smile, mouth closed (checked at 42.5) | MATCH |

Visual event spacing: K1a 7.6 s single has patch changes every 1.7 to 2.3 s plus steam and fire; S24 9.9 s single has
changes every 1.0 to 2.8 s. OK.

## 4. SFX table

| Cue | Time | Visual event | Offset |
|---|---|---|---|
| tick | 19.041 | leaf turn 2019 to 2022 | 0 |
| bell | 19.291 | far, off picture (designed) | n/a |
| horn | 26.561 | K1b pose swap | 0 |
| network tones | 31.765 | look patch 31.80 | +1 frame |
| spoon_bowl | 33.015 | none (pose only) | issue 6 |
| bell | 33.315 | off picture | n/a |
| tick | 34.415 | leaf turn 2022 to 2024 | 0 |
| comb x2 | 34.615, 35.065 | none moving (C1 still; second stroke over P1) | issue 6 |
| tap | 35.365 | green halo bloom on the button | 0 |
| boys, shutter, cracker, end beeps | 44.532 to 45.232 | earpiece only, she lingers | designed |
| hum on | 45.582 | cut to CF-3, screen lit | 0 |
| hum off | 47.282 | screen and its light out in 3 frames | 0 |

## 5. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo; 30.100 s (target 30.091). OK.
- Audio slice cross-correlated against `media/sfx/v5/radio-C.wav` 18.991 to 49.082: lag 0 ms. OK.
- blackdetect: none. freezedetect (n 0.003, d 1.5): none. At n 0.001 only 47.39 to 49.08 (the designed post-hum hold; diya flames still flicker).
- flicker_scan: 903 frames, 0 flash. dropout_scan: 0 suspect.
- ebur128: -13.6 LUFS, sample peak -2.3 dBFS, LRA 13.4. silencedetect (-45 dB, 1 s): none (the cricket bed stays under the pauses). OK.
- check_framing.py: ok. Safe-zone sheet: see issues 4 and 7; faces, leaf and phone overlays clear.

## 6. Cuts (6 before to 12 after, every frame)

26.561 (K1b swap), 32.30 (CF-2), 34.365 (C1), 34.95 (P1), 35.70 (S24), 45.582 (CF-3): all clean hard cuts, no strip,
no double exposure, no overlay on the wrong shot. The leaf turn starts 0.05 s after the C1 cut (designed: tick 34.415).

## 7. Hands, phones, continuity (full size)

- K1a: keypad (black, orange band) wedged at her right ear, back to camera; left hand on ladle, right on pot rim. K1b:
  right hand holds it in front of her face, back of the phone to us, screen to her. OK.
- CF-2: bowl in LEFT hand, spoon in RIGHT; 10 diyas (3 step, 2 strip, 4 chaura, 1 sack corner); charpai leaning; bag a
  dark bundle at the charpai foot at the left edge; no stick (correct for 2022).
- C1: pallu off, right hand combing (picture-left), stick by the door, phone in film + slip on the sack, 4 diyas.
- P1: right hand holds the phone, thumb on picture-right edge, fingers on the left (correct for a right palm seen from
  behind her); left index taps the green button, back of the left hand to camera; 3 bangles each wrist; film corner curled.
- S24: smartphone (black, no coloured case) at her right ear, back to camera, thumb picture-left; comb under left hand.
- CF-3: exactly 4 diyas (2 step, 2 chaura top), phone propped on the chaura, she in profile, stick by the door.
- No em dashes, no Devanagari, no private data on screen.

## 8. Genuinely good (do not break)

- The K1b pose swap landing exactly on the horn, and the look patch on the network tones.
- The P1 tap: one soft green bloom and "calling...", no pop.
- CF-3: the auto-dim step (46.45) then the screen and its pool dying with the hum on the same frame (47.282).
- Lip flap closes cleanly in every pause and stays shut under Mama and Beta.
