# QA: Thoda Waqt Scene 1, motion v4 (`anim/S1/S1-motion-v4.mp4`, 24 fps; 30 fps copy checked too)

Independent QA, 2026-11-16, run against `QA-BRIEF-S1-v4.md` and the reel-qa skill (one 9:16 scene, so no stickers or
safe zones). Evidence frames: `anim/S1/motion/work/qa-v4/` (each tile is labelled with the frame number and time).

## Verdict: FAIL

- **Item 3 fails.** The tear never lands on the hand: it is painted on from the first frame of shot 14.
- **Item 2 passes the brief but breaks Sourabh's newer note.** After seeing v4 he said the cry is "TOO MUCH": ONE
  mouth open-and-close on the catch, then a still face, and no quiver chains (memory `alive-crying-face`). The v4 chart
  is the old busy one.
- **Items 1 and 4 pass.**

## Items from the brief

| # | Item | Result |
|---|---|---|
| 1 | Shot 4 lip sync, one plate S1-03c | **PASS** |
| 2 | Living quiet cry, final shot | **PASS to the brief, FAIL to his latest note** (see issue 2) |
| 3 | Shot 14: tear lands 30.37, grip after 30.52 | **FAIL** on the tear; the grip passes |
| 4 | Match frame 34.67 against S2-10 | **PASS** |

## Issues, in the order a viewer would notice them

| # | Time | Severity | What is wrong | Evidence | Exact fix |
|---|---|---|---|---|---|
| 1 | 28.83 to 30.96 (fr 692 to 743) | **critical** (a key story beat is missing) | The amber tear bead is painted on S1-08ga/gb, so it sits on his hand (picture-left hand) from the dissolve into shot 14 onward. Nothing falls or lands at 30.37: a difference image of 30.08 against 30.50 shows only the push and the rain. The faint drop sound at 30.35 to 30.40 (fx stem, about -52 dB) therefore has no visible cause. His rule (`heartbreak-faces-read`) is that the first tear is "one drop seen landing on his hand". | `work/qa-v4/tearhand.png`, `diff.png` | 1. Paint the bead out of S1-08ga and S1-08gb so the hand is clean. 2. Add a drop layer: a small drop enters from the top of frame and falls in 3 to 4 frames (30.25 to 30.37). It lands where the bead now is, flattens and spreads over 2 frames, then holds as the bead through the grip (ga to gb) and the dissolve. 3. Keep the sound at 30.37, on the landing frame. |
| 2 | 31.00 to 39.62 | **major** (his explicit note) | About 20 mouth state changes, listed below. Every swap is a clean hard cut, but he asked for ONE open-and-close on the catch and otherwise a still face ("he is not speaking"). | `work/qa-v4/cryA.png`, `cryB.png`, `cryC.png` | Re-chart `cryface/states.json`: hold `press` from the join (31.11) to the end, with one exception, a single open-close on the catch: `catch` 33.58 to 33.92, then `press` again. Drop the plate's teeth clench at the start too (start on `press`). The exhale at 31.4 stays closed; let the shoulder and the camera carry it. The tear and the creep keep the shot alive (freezedetect confirms it still moves). If the orchestrator keeps the brief's version, at least remove the silent open mouth (36.21 to 36.67) and the silent teeth clenches. |
| 3 | 6.29 to 6.42 (fr 151 to 154) | major (also in v3, not new) | In the registered dissolve from S1-02a (frontal) to S1-03c (three-quarter), the eyes register but the faces do not. For 4 frames there are two mouths, two jawlines and a doubled chin drip. The skill rule: a dissolve between two drawings of one face is major. | `work/qa-v4/dissolve.png` | Hard cut at 6.35 on the eye registration, which is already exact, or shorten the dissolve to 2 frames. The line starts at 6.71, so a cut is clean. |
| 4 | 30.71 to 30.79 (fr 737 to 739) | minor | The ga to gb grip is a 3-frame dissolve, so both hands show ghost fingers (two sets) mid-blend. | `work/qa-v4/grip.png` | Hard swap at 30.75, or one drawn in-between grip. |
| 5 | 31.83 to 34.45 | minor | Tear 1 works (it forms at 31.83, slides slowly down the cheek, runs along the jaw at about 33.5 to 34.2 and leaves the chin at about 34.4), but it is about 10 px wide. At full size it reads; on a phone it is a small glint next to the painted bead line. | `work/qa-v4/streak4.png` | Optional: make the bead 1.3 to 1.5 times larger with a stronger highlight. Keep the speed. |

Issue 2 in detail, all times in seconds:

- **Teeth clench:** 31.00 to 31.21 (the plate's own mouth).
- **Exhale (open mouth):** 31.42 to 31.88.
- **Quiver chains:** 32.50 to 32.96, 34.00 to 34.42, 35.29 to 35.67 and 38.42 to 38.83.
- **Catch:** 33.58 to 33.92.
- **In silence, after the voice ends at 33.95:**
  - an open mouth at 36.21 to 36.67;
  - teeth clenches at 36.71 to 37.67 and 39.00 to 39.62.

## Item 1 detail (shot 4 lip sync): PASS

Voice stem against the mouth chart (`lipsync/states.json`):

| Event | Voice | Mouth | Offset |
|---|---|---|---|
| Line starts | 6.675 | opens 6.667 (fr 160) | 0 |
| "tha" ends | about 7.65 | closes 7.667 (fr 184) | 0 |
| Pause | silent 7.68 to 8.50 | closed the whole time (fr 184 to 203) | |
| "kabhi" | 8.55 | reopens 8.50 (fr 204) | 1 frame early, fine |
| Line ends | 10.0 | under shot 5 (the hand), out of view after the 9.55 to 9.85 dissolve | |

- Shapes are small, one mouth per frame, with no ghost and no patch edge at full size.
- The mouth stays on the face through the push (`mouthwide.png`).
- There is no c to d blend at 8.70 and no double nose: shot 4 is one plate.
- The "aa" shape shows a thin row of upper teeth on a few frames (7.00, 7.33 to 7.46, 8.50, 9.17). It is still small and soft, so it passes.

## Item 4 detail (match frame at 34.67, fr 832): PASS

Frame 832 compared with `board/frames/S2-10.png` cropped to the box (7, 7, 83.3, 83.3) and scaled to 1080x1920:

| Measure | S1 at 34.67 | S2-10 box |
|---|---|---|
| Head centre | about 45% across, 31% down | about 46% across, 30% down |
| Hair outline (share of frame width) | about 19 to 72% | about 18 to 73% |
| Bow, turn, both shoulders, collar | match | match |

- In the 50% overlay the hair outlines sit on each other within about 1 to 2% of the frame.
- Lips are closed (`press`) on the match frame.
- Files: `match_side.png`, `match_blend.png`.

## Scripted checks

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 24 fps, 952 frames, 39.667 s, H.264, AAC 48 kHz stereo. The 30 fps copy has 1190 frames. |
| blackdetect (0.2 s) | none |
| freezedetect (n=0.003, d=1.0, and n=0.001, d=0.5) | none (the end moves) |
| flicker_scan | 0 flash frames |
| dropout_scan | 0 suspect frames |
| silencedetect (-45 dB, 1 s) | none |
| ebur128 | -17.0 LUFS integrated, true peak -1.8 dBTP. This is the approved final audio for the scene; master the film to target. |
| 30 fps copy | Mouth and cry swaps stay hard (no blended double mouths) at 6.6 to 7.4 and 31.3 to 32.1 (`lip30.png`, `cry30.png`). |

## Say-see

| Time | Words or sound | On screen | Verdict |
|---|---|---|---|
| 0.35 | "Mujhe ab tumhare saath nahi rehna." | Wide, then over her shoulder | MATCH |
| 3.87 | "Bhool jao mujhe." | His face, S1-02a | MATCH |
| 6.71 | "Tumne kaha tha... kabhi chhodkar nahi jaogi." | S1-03c, lip-synced | MATCH |
| 11.42 | "Kaha tha to?" | Her shrug | MATCH |
| 13.22 | "Ab mann badal gaya." | His eyes | MATCH |
| 30.37 | Tear drop sound | Bead already sitting on the hand | **MISMATCH** (issue 1) |
| 30.52 | His cry | Grip tightens at 30.67 to 30.85 | MATCH |
| 31.45 | Exhale | Exhale mouth from 31.42 | MATCH (too busy, per issue 2) |
| 33.60 | Catch | Catch mouth from 33.58 | MATCH |

## Standing notes

- **Everything moves:** yes, through 39.67 (rain, creep, tear 2 forming at about 38.5).
- **No wind on close hair, cloth or leaves:** none seen.
- **No camera shake:** none seen.
- **He is strong:** no wail and no big open mouth. The widest is the exhale, a small dark slit.
- **Smooth joins:** fine, apart from the 6.35 double face (issue 3) and the 30.75 grip ghost (issue 4).

## Genuinely good: do not break these

- The shot 4 lip sync timing, the closed pause, and the single plate.
- The 14 to 15 join with no double head.
- Tear 1's slow path and the second tear.
- The match frame.
- The hard swaps in the cry, which stay hard in the 30 fps copy.
