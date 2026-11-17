# QA: Thoda Waqt Scenes 1-5 (`thoda-waqt-S1-S5.mp4` + `-30fps`), 2026-11-17

Report only; nothing in the film was changed. Music missing in Scenes 1-2 ignored (Edits adds it). Picture QA was run
in parallel by 5 reviewers (one per range); every blocker below was re-checked by eye by the orchestrator. Per-range
detail with proof paths: `work/qa15/{S1,S2,S3a,S3b,S4S5}/FINDINGS.md`. Audio work: `work/qa15/audio/`. Safe-zone
sheet: `work/qa15/safezone-sheet.jpg`.

**Verdict: FAIL.** 10 blockers: 6 face- or body-over-body dissolves, 3 continuity breaks, and the S5 laugh with eyes
shut. Technical checks and audio pass, apart from delivery loudness.

Build confirmed: `plan-s5-24.json` = S1 v10, S2 v12, S3 v5c, S4 v4, S5 v2, as `JOINS.md` says.

## PASS / FAIL

| Check | Result |
|---|---|
| Format 24: 1080x1920, 24/1, H.264 High, yuv420p, AAC LC 48 kHz stereo, 3110 fr = 129.583 s | PASS |
| Format 30: same at 30/1, 3887 fr = 129.567 s | PASS |
| blackdetect 0.2 s / freezedetect 1.5 s / silencedetect -45 dB 1 s (both files) | PASS (none) |
| flicker_scan / dropout_scan, every frame (both files) | PASS (0 / 0) |
| Dropped or doubled frames | PASS (one encoder I-frame hitch at 59.75, nice to have) |
| A/V sync 24 fps vs each scene file (envelope xcorr at line times) | PASS: lag 0 ms in all 5 scenes |
| 30 fps matches 24 fps | PASS: same audio signal (residual -23 dB at exact lag; S2 -25 ms, S3 -50 ms, S4/S5 -33.3 ms vs 24 fps, picture moves with it); S5 picture ~1/60 s ahead of its sound (documented, inside lip sync) |
| Integrated loudness / true peak | FAIL (minor): -16.6 LUFS (target -14 to -16), TP -1.6 dBTP PASS, sample peak -1.62, 0 clipped samples |
| Per scene | S1 -16.1, S2 -18.8, S3 -17.1, S4 -22.4 (music only), S5 -14.4 LUFS |
| Dialogue level scene to scene | PASS: Mummy S2 -11.1 / S3 -10.5 (0.6 LU); him S1 -11.3 / S5 -11.5; quiet lines are designed (S3 "Haan maa" -13.8, S5 friend reply -14.5 background). One outlier: A2 |
| Clicks / pops at joins and cuts, dropouts | PASS (no 2nd-derivative outlier anywhere; no 10 ms hole) |
| Room tone under every cut | PASS (no digital silence; S2 gaps at -48 to -51 M wait for the Edits music) |
| Mono / phone | PASS: mono loss 0.2-0.5 dB (S4 1.4 dB, wide music); S1 rain is the brightest (>6 kHz -18.5 dB of total), A5 |
| Music S3-S5 (Simple Duet) | PASS: continuous through S3 > S4 > S5, M -28 to -24 across the S4 > S5 join, no jump |
| Footsteps | NOTE A4 (Mummy's bare steps exist; his are silent) |
| Cuts and dissolves | FAIL: 6 face-over-face / body-over-body dissolves (B1-B6) |
| Lip sync, say-see | PASS all lines, except his silent half-open mouth (S5 128.48) and B's late close (S5 127.96) |
| Blinks only at changes | PASS (all 5 ranges) |
| Eyes open when laughing | FAIL: S5-04 (B8), S3-08 friend A (S11) |
| Hands at 1:1 | PASS as anatomy everywhere; FAIL on continuity (B7, S9, S10, S12, S14) |
| Continuity | FAIL: S1 fists/open hands (B7), S3 quilt (B9), S5 B's glass (B10) |
| Safe zones | FAIL (should fix): S1 umbrella, S2 eye, S3 thali and phone; S4 title 11 px into the right rail |
| S4 title | Text right ("kuch mahine baad" in Devanagari over "A FEW MONTHS LATER", Eczar SemiBold, no em-dash, not over a face); FAIL on time on screen (~0.85 s fully readable, need 1.2 s) |
| Private data, em-dash, sticker info | PASS (phone shows a grey avatar and waveform only) |
| Every shot moves (no dead still > 1.5 s) | PASS |

## Issues (by time)

Severity: **blocker** = would stop posting; **should fix**; **nice to have**. Proof paths are under `work/qa15/`.

| # | Film time | Scene / shot | Severity | What is wrong | Proof | Exact fix |
|---|---|---|---|---|---|---|
| A2 | 0.35-2.38 | S1 girl line 1 | should fix | First words of the film are 4-5 LU softer than her other lines (-16.9 vs -11.5 to -13.1 LUFS); the tail drops to M -18 to -20 | audio/ebu24.txt | +3 dB ride on her line 1 only (0.35-2.4), re-limit |
| S1 | 3.71-3.83 | S1 shot 2 > 3 | should fix | Small full-figure head inside the big face 2-3 frames (four eyes) | S1/faces/dissolve-0380.jpg | Hard cut at 3.875 or 2-frame blend |
| B1 | 12.83-12.96 | S1 shot 6 > 7 (eye close-up) | blocker | Medium face and giant eyes both visible 3-4 frames: four eyes, second jaw and nose | S1/faces/cutin-1290.jpg | Hard cut at 12.875 (f309) |
| S2 | 14.54-14.75 | S1 shot 7 brow change | should fix | Two brows, doubled lid ~5 frames in the extreme close-up | S1/faces/brow-swap-1460.jpg | Hard swap or 2-frame blend |
| S3 | 17.10-18.51 | S1 shot 8 | should fix | Her umbrella and skirt half under the right UI column | S1/safe-f425.jpg | Reframe ~150 px left (umbrella ends x <= 940) |
| S4 | 19.17-19.50 | S1 shot 9 puddle | should fix | His flip-flop feet blend into her skirt and boot in the same spot | S1/strips/s1933.jpg | Crop plate a so no feet show, or keep his feet in plate b |
| S5 | 21.08-21.21 | S1 shot 10 fist | should fix | Ghost fingers, second forearm 4 frames | S1/hands/s10-fist-dissolve.jpg | Hard swap at 21.30 or a half-closed drawing held 3 frames |
| S6 | 21.95 | S1 shot 10 > 11 | should fix | Tight fist, then loose hand 0.65 s later | S1/hands/s10-fist-f515.jpg, s11-f535.jpg | Paste the fist into 06a/06b or show it release |
| B2 | 22.63-22.88 | S1 shot 11 (06a > 06b) | blocker | Dissolve between two face drawings: two noses, mouths, fringes ~6 frames (his "double jaw" note) | S1/faces/head-swap-2270.jpg | Keep 06a's head, paste only 06b's eyes/brows/mouth, or hard swap as the eyes drop |
| S7 | 23.54-23.58 | S1 shot 11 > 12 | should fix | Double head 2 frames | S1/faces/reg-2356.jpg | Hard cut at 23.56 |
| B3 | 23.92-24.08, 24.38-24.50 | S1 shot 12, the fall | blocker | Upright head ghosts over the bowed head, then the standing body over the crouch, on the main action | S1/faces/fall-2400.jpg, S1/strips/fall.jpg | Hard steps of 3-4 frames, or one drawn in-between per step |
| B7 | 24.57-30.75 | S1 shot 13 > 14 | blocker | Fists in the top view, open hands in the close-up at 29.0, grip again at 30.75 | S1/hands/B4-fist-open-fist.jpg | Edit S1-07t's hands flat on the thighs as in S1-08ga |
| S8 | 30.37-32.60 | S1 shot 14 | should fix | Tear on his hand is an opaque amber bead (reads as a gold stud) | S1/hands/s14-fist-f760.jpg | Repaint as clear water |
| N1 | 30.75 | S1 grip | nice to have | One-frame flat-to-fist jump (approved v4) | S1/strips/s3075.jpg | One half-curled in-between |
| N2 | 36.458 | S1 > S2 match cut | nice to have | S1 pushes in, S2 nearly still for 0.4 s: motion stops dead on the cut | S1/strips/cutS2.jpg | Start S2's pull-out on the cut |
| A4 | 38.9-40.2, 51.2-52.8, 70.97-71.97 | S2, S3 | nice to have (his call) | Mummy's bare footsteps are in the mix (credited in S2/S3 CREDITS); the no-footsteps rule came from the intro; his own walks are silent | audio/S2/SOUND.md | Keep or drop the step layer |
| A3 | 43.5-43.9 | S2 Mummy "nahi?" | nice to have | Momentary -8 LUFS, ~2 LU hotter than any other line's peak | audio/ebu24.txt | -2 dB ride on the last word |
| S9 | 45.0-47.5 | S2 shot 3 eyes | should fix | Brown eye under the right button column; gold eye touches the left edge | S2/safe/safe-zones.jpg | Start the zoom wider (cam width 38.5), eyes centred at x ~500 |
| S10 | 52.96-53.33 | S2 shot 5 > 6 (12b > 14a) | should fix | His big face dissolves over the two-shot, covering Mom's face | S2/cuts/dissolve-1275-full.jpg | Hard cut on the bed creak (f1279) or a 3-frame dissolve |
| B4 | 55.33-55.63 | S2 shot 6 > 7 (14b > 16a) | blocker | Heavy double exposure: two heads of him, two heads and braids of her, three of her hands | S2/cuts/dissolve-1331-full.jpg | Hard cut on the touch (14b to f1332, 16a from f1333), or push shot 6 to 16a's framing and dissolve features only |
| S11 | 58.21>58.25 | S2 16a > 16b | should fix | Both her hands jump in one frame (diff 24 vs ~1) | S2/cuts/lean-cut-1397-vs-1398.jpg | One in-between on f1396-1397 |
| N3 | 53.3-58.2 | S2 shots 6-7 | nice to have | His face reads stern/numb at phone size; breath and swallow over a held drawing | S2/faces/sh7-16a-his-face-2x-1380.jpg | Inner brows up, wet lids; shoulder-rise paste |
| N4 | 59.75 | S2 16c | nice to have | One-frame hold + double step from a scene-cut I-frame (also in the S2 v12 master) | ffprobe pict_type | Re-encode with x264 scenecut=0 |
| S12 | 67.40, 69.70 | S3 shots 1 > 2 > 3 | should fix | His hand flat on a wooden frame vs hooked on a rusty iron bar at chin height | S3a/hand-pose-sh1-sh2-sh3.jpg | Edit S3-01b's hand area only |
| S13 | 69.83-72.40 | S3 shot 3 | should fix | Thali and her near hand below y 1500 (caption zone) | S3a/safe-zones.jpg | Re-crop, near rim above y 1480 |
| S14 | 70.42>70.46 | S3 02ab > 02b | should fix | Mummy's arms and sari vanish in one frame | S3a/sari-exit.jpg | Slide them out right over S3 6.04-6.55 |
| S15 | 70.20 | S3 shot 3 | should fix (minor) | Plate clink on a still picture | S3a/swap-02a-02b.jpg | 3-4 frame plate settle onto 5.78 |
| B5 | 74.33-74.46 | S3 shot 4 > 5 (03 > 03c) | blocker | His wide face over the close-up: two noses, four closed eyes, 3 frames | S3a/faceover-10.0.jpg | Hard cut at fr 1786 (eyes shut in both) |
| S16 | 80.18-84.0 | S3 shot 7 | should fix | Face-down phone and its glow in the bottom zone | S3a/phone-glow-sh7.jpg | End the push higher or move the phone to y ~1420 |
| B6 | 86.92-87.21 | S3 shot 8 > 9 | blocker (S3a said should fix; raised: body-over-body + small faces over A on a "same moment" cut) | Mid-stride a body length from the bench, seated 8 frames later; walking body blends into the seated one | S3a/cut8-s22.6.jpg, S3a/faceover-22.6.jpg | Hold the wide 0.3-0.5 s more to the turn-to-sit, or hard cut on the last step |
| S17 | 93.87-98.52 | S3-08 friend A | should fix | Closed laughing crescent eyes held ~4.6 s (eyes-open rule) | S3b/sheets/mouth-A-08.jpg | Paste open laughing eyes on A's locked head |
| B9 | 101.18-105.67 | S3-10, S3-11 | blocker (continuity; low visibility under the night grade) | Quilt plain grey-white in the S3-09 wide and S4 room; deep blue with the pillow's flowers in the close-ups | work/qa15/verify-quilt.jpg | Repaint S3-11's (and S3-10's top-left) quilt grey-white, fist unchanged, night grade on |
| S18 | 104.27 | S3-11 | should fix | Fist never tightens on the blanket sound | S3b/diff.tsv | 2 in-betweens at 104.25-104.42 |
| N5 | 96-104, 93.2, 107 | S3 | nice to have | Small smile barely reads; tear 1-2 px; he shows twice in the 07c > 08 dissolve (no overlap); scooter in the caption band | S3b/FINDINGS.md | See S3b file |
| S19 | 116.17-117.00 | S4 title | should fix | Fully readable only ~0.85 s (need 1.2 s) | S4S5/sheets/title-band.jpg | Words in from S4 4.65, 0.9 s per part, all in by film 115.82, exit before the dissolve centre |
| N6 | 115.9-117.1 | S4 title | nice to have | English line ends 11 px into the right rail | S4S5/crops/title-2800-1to1.png | Shift the title 15 px left |
| B10 | 117.2-119.8 | S5-01 > 02 > 04 | blocker (continuity; low visibility) | Friend B holds a tea glass in S5-01, empty hand in S5-02 and S5-04 | work/qa15/verify-s5.jpg | Edit S5-01: B's hand empty on his thigh |
| N7 | 119.32-121.29 | S5-01/02 him | nice to have | The turn to his friends happens in the cut; one open mouth shape ~15 frames on "kya chal raha hai" | S4S5/sheets/mouth-him-*.jpg | 2-3 head-turn frames; slight mouth on the dips |
| N8 | 122.83, 127.21 | S5 soft cuts | nice to have | 2-3 frames of his face over A's face (different people) | S4S5/sheets/softcut-*-faces.jpg | 4-5 frame soft cuts |
| B8 | 127.29-129.54 | S5-04 | blocker (eyes-open rule) | He and A laugh with closed crescent eyes the whole shot; B's eye shut from 128.44; this shot also opens the S5 > S6 dissolve in the full film | work/qa15/verify-s5.jpg | Redraw his and A's faces with eyes open and bright, rebuild mouth states on them; drop B's squeeze states |
| S20 | 127.96-128.21 | S5-04 B | should fix | Mouth wide open ~6 frames into the silent pause | S4S5/sheets/laugh-B-S504.jpg | Move B's pause smile from S5 t 10.92 to 10.70 |
| S21 | 128.48-128.93 | S5-04 him | should fix | Half-open laughing mouth with no voice | S4S5/sheets/laugh-him-S504.jpg | Hold his closed smile from 127.75 |
| A1 | whole film | delivery | should fix (at delivery) | -16.6 LUFS integrated, under the -16 floor | audio/ebu24.txt | Set the level on the Edits export after the S1/S2 music is in; target -14.5 to -15, TP <= -1 |
| A5 | 0-36.5 | S1 rain | nice to have | Brightest scene on a phone (rain hiss, >6 kHz -18.5 dB of total vs -22 to -29 elsewhere) | audio/an.py output | Optional -2 dB high shelf above 8 kHz on the rain bed |
| N9 | 129.54 | file end | note | S1-S5 file ends on a moving S5-04 frame with a 0.55 s audio fade; the full film continues into S6 | S4S5/sheets/sheet2fps-2.jpg | Only matters if this file is shown alone |

Counts: **10 blockers** (B1-B10), **23 should fix** (S1-S21, A1, A2), **12 nice to have** (N1-N8, A3-A5, plus
the grouped S3 items in N5), 1 note (N9).

## Say-see (all spoken lines)

| Film time | Words | On screen | Verdict |
|---|---|---|---|
| 0.35-2.38 | Girl: "Mujhe ab tumhare saath nahi rehna." | Wide lane, then over her shoulder; his mouth closed | MATCH |
| 3.87-4.98 | Girl: "Bhool jao mujhe." | His face listening, mouth closed | MATCH |
| 6.71-10.14 | Him: "Tumne kaha tha... kabhi chhodkar nahi jaogi." | Mouth opens on 6.667, closed through the 0.9 s pause, "jaogi" over the dissolve to his hand (planned) | MATCH |
| 11.42-12.30 | Girl: "Kaha tha to?" | His face, mouth closed | MATCH |
| 13.22-14.45 | Girl: "Ab mann badal gaya." | Eye close-up, brows knit 0.45 s after (planned reaction) | MATCH |
| 42.16-43.97 | Mummy: "Raat bhar soya nahi?" | Wide; mouth opens 42.25, shut in the pause, closed by 44.00 | MATCH |
| 65.42-66.81 | Mummy (off): "Thoda kha le beta." | Wide, him at the window | MATCH |
| 67.77-69.07 | Him: "Haan maa, rakh do." | Profile close-up, within 1 frame, shut in the gap | MATCH |
| 73.60-76.82 | Old message: laugh, "Sun na... main aaj na, soch rahi th-" | Phone glow on his face; his mouth closed | MATCH; stop tap seen 1.6 s late (by design) |
| 87.57-90.75 | Friend A: "Tu aaya kar, baat karne ka mann nahi hai toh mat kar." | A's flap from 87.583, shut in the comma pause, closes 90.50 | MATCH |
| 119.57-121.43 | Him: "Aur suna, tera kya chal raha hai?" | Mouth opens 119.708 (0.14 s after the voice), shut in the pause | MATCH |
| 122.27-127.39 | Friend A's reply (background) | A's flap from 122.333, then A from behind while he listens | MATCH |
| 127.14-129.58 | Laughs (B, A, him) | Mouths open on bursts; B closes 0.25 s late; his mouth half open in silence 128.48-128.93 | MATCH with S20, S21 |

## What is good (keep)

The lip sync on every line, closed mouths in every pause; blinks only at picture changes; every shot moves; the S1 > S2
hair match cut with the tear; the rain and room beds unbroken at every join; Simple Duet carried as one track from
Scene 3 into Scene 5; the S3 glass handover as one move; the S4 room stable over seven days with its soft title;
voices in sync at 0 ms against every scene file; 24 and 30 fps carry the same mix.

## Sourabh's decisions (2026-11-17 night)
- DONE: B1-B6 (hard cuts, S1 v11 / S2 v13 / S3 v5d), B8 + S20 + S21 (S5 eyes, mouths; S5 v5 group laugh).
- LOW PRIORITY (only if time later): B7 (S1 fists in the top view vs open hands), A2 (girl's first line ~4 dB soft).
- FIX (batch): S19 S4 title readable >= 1.2 s (words in earlier, held longer, same scene length) + N6 shift the title ~15 px left out of the right rail.
- 22:4x Sourabh: "fix ALL the QA" = every remaining blocker, should-fix and nice-to-have in this report, incl. B7 and A2
  (un-parked). Exceptions: A4 footsteps (kept as is, his earlier call), N9 (note only), A1 (set at the Edits export).

## Sourabh's notes on thoda-waqt-S1-S5-qafix.mp4 (23:53)
1. 1:11 (Scene 3, after Mother places the thali): her arms/sari sliding out (QA fix S14) looks like a CUTOUT moving: REVERT to the previous version (v5d behaviour).
2. 1:37 (Scene 3 three-shot at the tea stall): the rightmost friend (light blue shirt) has NO MOUTH: his mouth is missing; something went wrong (likely a paste in the qa23 round). Restore his mouth / mouth states.
