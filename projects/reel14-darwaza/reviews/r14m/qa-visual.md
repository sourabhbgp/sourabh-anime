# Reel 14 Darwaza r14m: independent visual QA (report only, nothing fixed)

Render: `video/r14m/darwaza-r14m.mp4`, 2:21.03, 4231 frames, 30 fps. Reviewer did not build it. Skills applied:
reel-qa, continuity-check, reel-expression, hand-action. Times and frames are r14m unless marked r14l (r14m = r14l
minus 12 frames after 0:56.93).

## Verdict: FAIL on the 7.5 gate (0 must open)

All 8 musts of r14l (M1-M8) are closed or reduced to a should. No new must. New in r14m: 3 should, 8 nit. Still
open from r14l in the unchanged parts: 21 should, 8 nit (listed below, retimed).

**First-viewer craft score: 7.2 / 10** (r14l 6.5; gate 7.5 not met). The ghosts at the desk and at 2:00, the wrong
bell side and the adult shoes are gone, and the 2:00 line now talks. What a viewer still feels: scene 9 is now 14.6 s
of two locked faces in a row (her 7.4 s, his 7.2 s, only mouth, eyes and blinks move), and four old drawing-to-drawing
ghost dissolves plus the cab wave jitter in the first minute.

### The 5 changes that raise it most
1. **Scene 9, 1:20.2-1:34.8 (new S-n2):** break the two locked faces. Her: a small head bob on "Seedha ghar aana" and
   her free hand on the pallu (arm-only drawings on the locked plate); a 1 s cutaway on "ghanti aaram se bajana" (the
   front door or the dusty shoes by it) keeps her line on the clock. Him: the phone hand dropping 10-15 px at "Rakhti
   hoon" and one breath (M8's undone half), or cut the silent tail after "kaam hai" (2810-2844, 1.1 s, audio cut with it).
2. **The four old ghost dissolves and the cab jitter (unchanged frames):** Mummy 55 phone lower 0:50.2 (S4), face into
   trunk 1:05.0 (S5), airport head 0:30.7 (S15), age flare 0:36.7 (S6), cab wave 0:20.2 (S1). Same method that fixed
   M6: in-place limb drawings on the locked plate, hard swaps on twos.
3. **"Ghar jaiye" two-shot 2:08.6-2:13.6 (S3, S22):** the pallu wipe (3 region drawings on threes) and his pose jump
   at the cut from the full bow (2:08.57) to kneeling upright (2:08.60).
4. **Coat pop 1:57.07-1:57.13 (new S-n1):** three frames of a different body drawing in his hand-to-trolley move.
5. **Her mid mouth in scene 9 (new S-n3) and the chair rise at "Aa gaya!" 1:38.3 (S11):** open shape on her loud
   open vowels; the rise in 3 drawings.

## What was checked, and how much
- **Every frame of every changed range by eye** (1,513 frames incl. join margins, 29 every-frame sheets at 180 px),
  then 360 px phone-size sheets and full-size crops (1x to 2x) of every face, mouth, hand, the bell, the shoes, the
  temples and the trolley move (about 120 crops). Work files: `reviews/r14m/qa-visual-work/` (`sh/`, `f/`, scripts).
- **Lip sync charted** against the r14m voice stem level per frame (`stems-r14m-voice.wav`, 1/30 s RMS,
  `qa-visual-work/voice_db.json`) on mouth strips of every talking shot in the ranges: office close, corridor, her
  phone close, his close, her 2:00 close (`sh/m_*.jpg`).
- **Every join** into and out of the 9 ranges, -6..+12 frames (on the sheets: every range was extracted with margins).
- **Spot check of the frame-identical claim:** 7 frames outside the ranges (287, 905, 1132, 1720, 2050, 3080, 3990)
  decoded from r14m and r14l (with the -12 shift): mean diff 0.0, max 0 on all 7. Claim holds.
- **Whole reel** once at phone size on 2 fps sheets (`sh/reel_01-04.jpg`). I cannot play sound and picture together
  here; sound is left to the sound QA.

## Scripted results

| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30 fps, H.264 yuv420p, AAC 48 kHz stereo, 141.033 s = 4231 frames (as the splice report) |
| blackdetect (0.1 s, pix 0.10) | only 2:20.87-2:21.00, the designed fade end |
| freezedetect (n 0.003, 1.0 s) | none |
| flicker_scan | 0 flash frames |
| dropout_scan | 48 suspects, all looked at. Unchanged parts: cab wave 612-650, blink 775-777, Beta's "o" 3092-3161 (= r14l S8, still real). Changed parts: 1683 (crash zoom after the thud, designed), 2474-2618 (her mouth and blink swaps), 2825-2826 (his blink). No missing panel. |
| check_framing | "framing gate: ok (all camera scales <= 1.1)" |
| Safe zones (new frames) | nothing that matters under the UI in any changed frame; the last picture's trolley still sits in the right band (N7, unchanged) |

## Old ids: r14l M1-M8 (and the S ids inside the changed ranges)

| Id | Status | Evidence |
|---|---|---|
| M1 2:00 face-over-face dissolve | **FIXED** | One head for the whole close; eyes and brows swap under a blink 3656-3658, head outline, nose and mouth register within a few px (`sh/s10_headswap.jpg`). No double features anywhere in 3572-3719. |
| M2 crooked pasted "o" | **FIXED** (nit left) | The "o" now sits on the mouth line; at 3579-3581 the base smile's left tail and right curl still show beside it (n-4). 3667-3670 and 3686-3689 clean. |
| M3 laugh mouth through "mat bajaya" | **FIXED** | Four shapes (closed, mid, open, o), closes in every voice dip (3590-3592, 3600-3601, 3610-3612, 3636-3638, 3652-3665) and in silence; no held laugh mouth. |
| M4 bell on the door's left | **FIXED** | New wide 1:36.83-1:38.30: switch on the wall right of the door seen from the lane, right arm reaching across, finger on the button, watch on the pocket hand (left wrist, as in scene 9). Matches the POV 1:41.3. Plate shape differs from the inserts (n-1). |
| M5 adult black shoes | **FIXED** | Small dusty brown pair inside the threshold in all three wides (3440, 3790, 3850, 4100 at full size), about 0.6 of her sandal. |
| M6 desk phone ghost | **FIXED** | Clean in-place arm drawings 1346-1350, no double arm, phone or watch; colleague walks off on his own drawings (`sh/s5_lower.jpg`, `s5_cups*.jpg`). |
| M7 corridor 5.1 s still | **FIXED** | Corridor now 2.5 s (2331-2405) with his line and a blink; her face carries her whole line. |
| M8 his frozen close | **PARTLY**, now should (S-n2) | Eyes widen, "...Mummy?" charted, lips part under her line, 3 blinks, sad drop at the end. Not done: phone hand drop, breath. 7.2 s with the hand and body fixed. |
| S7 crescent eyes, doorway | **FIXED** | Irises visible through the laugh (3470, 3540 at full size). |
| S19 desk wide still | **FIXED** | Blink, glance, mouse slide, colleague's knock and watch tap. |
| S20 last picture sobs | **FIXED** | Shoulders and head heave on fours (4100-4108), full length kept. |
| Bow pop (judges) | **FIXED** (nit left) | Crouch, one knee, both knees, then the old bow; quick (n-3). |
| S13 echo steps | **GONE** with the re-cut (the hook itself is unchanged and keeps its 2-drawing step at 0:01.0). |
| N5 line inside the white dip | **OPEN** | Corridor still enters through the dip; his mouth is open at 2337 while the frame is about 30% faded. |

## New issues in r14m (by time)

| # | Time (frames) | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| n-6 | 0:44.87-0:45.00 (1346-1350) | nit | timing | The phone comes down in 5 drawings on ones (0.17 s) and his smile flips to the sad mouth on the same frame the arm moves (1349). Reads a bit quick, not wrong. | Hold 1348 and 1350 one frame each; let the sad mouth land 2 frames after the arm stops. |
| n-7 | 0:55.23-0:55.67 (1657-1670) | nit | prop | A sliver of her other slipper at the right edge (builder's note, confirmed) and her foot catches the runner in one swap at 1664. | Paint the sliver out; one in-between of the toe catching. |
| n-8 | 0:55.70-0:56.90 vs 1:00.9 | nit | continuity (pose) | She ends the echo on hands and knees; at 1:00.9 she lies flat on the floor. Reads as a second collapse. | Accept (time passes), or end the echo on the flat drawing. |
| S-n3 | 1:21.53-1:22.07 (2446-2462), also 2500-2511, 2552-2558, 2570-2577 | should | lip flap | Her "mid" shape is a thin teeth line under a closed smile; under full voice ("School ki chhutti...") it is held up to 17 frames and at 360 px she looks like she is smiling, not talking (`sh/s9her_phone.jpg`). | Use the open shape on the loud open vowels (stem above about -12 dB) and alternate mid and closed on the rest, so the mouth visibly changes at least every 3 to 4 frames. |
| S-n2 | 1:20.20-1:34.80 (2406-2844) | should | still (7.4 s + 7.2 s) | Scene 9 is two locked faces back to back for 14.6 s; only mouth, eyes and blinks move, the push is the only other motion. This is where all 3 blind judges swiped on r14l; the picture is better but still flat there. | Change 1 above. |
| n-9 | 1:28.63-1:29.27 (2659-2678) | nit | lip flap | His "...Mummy?" is a thin parted line with one closed M; at 360 px the word barely shows on his mouth. | A slightly wider "u" on "Mu", closed on both M. |
| n-1 | 1:36.63 vs 1:36.83 (2904/2905) | nit | continuity (prop) | The insert's switch is a square brass plate; the new wide (like the POV 1:41.3) has a tall rectangular plate. The two-shot, the bow and the 2:04 insert use the square one. | Repaint the plate in the bell wide (and the POV) as the square plate with the round button, same height. |
| S-n1 | 1:57.07-1:57.13 (3512-3514) | should | pop (body) | His hand-to-trolley move: for 3 frames a different body drawing comes in: the coat skirt balloons to the right over the trolley's edge, the hand hovers clawed above the handle, then at 3515 the narrow coat and the grip snap back (`sh/s10_trolley.jpg`). | Redraw 3512-3514 as arm-only in-place edits of 3511 (coat untouched): arm lifting, hand over the handle, fingers closing; composite with a tight arm matte. |
| n-4 | 1:59.30-1:59.37 (3579-3581) | nit | pasted mouth | The "o" keeps the base smile's left tail and right curl beside it (a smirk-o at full size). | Inpaint the smile tails with skin on the "o" frames only. |
| n-3 | 2:05.20-2:05.37 (3756-3761) | nit | timing | The bow's ease-in is there but 6 frames long; his torso goes bent, then upright on one knee, then bent again. | Hold each sink drawing 3 frames (on threes), keep the torso angle rising only. |

## Still open from r14l (unchanged frames, retimed to r14m)

S1 cab wave jitter and flap 0:20.2-0:21.8; S2 boy at the door still 0:06.2-0:08.9; S3 no wipe in the "Ghar jaiye"
two-shot 2:08.6-2:13.6; S4 Mummy 55 phone ghost 0:50.2; S5 face into trunk dissolve 1:05.0; S6 age flare pop 0:36.7;
S8 Beta's "o" cheek pop 1:44.9-1:45.4; S9 open mouth before "Ji" 1:45.7; S10 ringer smear 0:59.6-0:59.9; S11 chair
"Aa gaya!" only a mouth 1:38.3-1:41.3; S12 young Mummy 0.4 s 0:05.8; S13 hook step pop 0:01.0; S14 Beta's legs 0:16.7;
S15 airport head 0:30.7; S16 hand off the switch one-frame pop 2:04.27 (3728/3729); S17 Mummy 48 stills 0:23.6 and
0:26.6; S18 0:34.1; S21 call-ended insert 0:50.7; S22 pose jump at 2:08.60; S23 second box on the pillar in the lane
0:56.9 (seen at 1740); S24 scene 5 grade jumps. Nits N1-N4, N6 (2:04 insert no push), N7, N8, N9 as in r14l, N5 above.
Exact fixes: `reviews/r14l/qa-visual.md`.

## Joins (each changed range, -6..+12 frames)

| Join | Frames | Result |
|---|---|---|
| into office | 1137/1138 | clean hard cut (Mummy 48 to desk wide) |
| wide to close | 1230/1231 | clean; colleague in the same place in both |
| out of office | 1363/1364 | clean hard cut to Mummy 55 |
| into echo | 1634/1635 | clean (chair to bell insert); the ring starts 2 frames before the cut while she is still in the chair, reads as her hearing it |
| echo inside | 1647/1648, 1670/1671, 1677-1680 | clean cuts; crash zoom blur 1679 lands the thud on 1680 (scene stem peak +4 dB at 1680) |
| out of echo | 1707/1708 | clean to the boys |
| into scene 9 | 2325-2337 | white dip from r14l, then the corridor fades in; 2340-2342 codec-only (as reported) |
| corridor to her | 2405/2406 | clean |
| her to him | 2628/2629 | clean |
| out of scene 9 | 2844/2845 | clean to the colleague wide |
| bell | 2904/2905, 2949/2950 | clean; plate shape note n-1 |
| scene 10 | 3430/3431, 3571/3572, 3719/3720, 3755/3756, 3857/3858, 4080/4081 | all clean hard cuts; 3857/3858 is the old pose jump (S22) |

## Say-see (lines inside the changed ranges)

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 0:38.3-0:40.5 | Beta, is saal toh aaoge na? (phone) | desk wide, he listens, blinks, glances | MATCH |
| 0:41.3-0:44.9 | Dekhta hoon, Mummy... meeting shuru ho rahi hai, kal karta hoon. | his close, flap closes in every pause (1263-1268, 1279-1287, 1322-1329) | MATCH |
| 0:54.6-0:55.5 | aa rahi hoon (echo) | bell insert, then her feet | MATCH |
| 0:56.5-0:56.9 | (her cry) | her pained face on the floor | MATCH |
| 1:17.8-1:20.1 | Mummy, office mein hoon. Kaisi ho? | corridor, flap good | MATCH (N5) |
| 1:20.4-1:27.5 | Beta! School ki chhutti ho gayi? Seedha ghar aana... aur ghanti aaram se bajana! | her phone close, closes in pauses | MATCH (mid shape weak, S-n3) |
| 1:28.6-1:29.3 | ...Mummy? | his close | MATCH (n-9) |
| 1:29.9-1:33.6 | Rakhti hoon, Beta. Tumhare aane se pehle bahut kaam hai. (phone) | his face, lips parted, still | MATCH |
| 1:54.6-1:58.7 | [laughs softly] Mera Beta? Woh toh itna sa hai. | doorway two-shot, eyes open | MATCH |
| 1:59.3-2:03.7 | Aur aap ghanti aise mat bajaya kijiye... mujhe laga woh aa gaya. | her close, charted, finger then hand to pallu, gaze down | MATCH |
| 2:05.9-2:07.7 | (sobs) | the bow | MATCH |
| 2:16.4-2:16.9 | (sob) | last picture, heave | MATCH |

No listener makes the gesture of their own coming line.

## Continuity ledger (changed ranges)
- **Beta 45 grey temples:** both temples grey in the corridor, his close, the bell wide, the two-shot, the bow and the
  last picture (`sh/s9_t1.jpg`, `s9_t2.jpg`, `bell_full.jpg`).
- **Bump:** on her forehead in every Mummy 68 frame of scenes 9 and 10; absent in the echo fall (correct, before it).
- **Bell side:** right of the door from the lane in every view now. Plate shape: n-1.
- **Shoes:** scene 8's small dusty pair in all three scene 10 wides, same spot inside the threshold.
- **Trolley:** right of him in the bell wide, two-shot, bow and last picture; same bag.
- **Watch:** his left wrist in the office, scene 9 and the bell wide.
- **Hands:** every hand in the changed ranges counted at full size (office arm, finger on the bell, her finger, her
  hand to the pallu, his hands in the bow, the heave, the trolley grip): five fingers, thumb side right, no doubles.
  The only fault is the coat pop (S-n1).

## What is good (do not break it)
- Every join into and out of the nine ranges is a clean cut; the frame-identical claim holds on 7 of 7 spot checks.
- The 2:00 close: one head, charted mouths, gaze down under a blink, the finger and hand on the pallu as arm-only
  drawings. This was Sourabh's note twice and it now reads as her talking.
- The office phone lower and the colleague's exit: clean drawings, no ghosts.
- The new bell wide: believable reach, profile grin with a welling tear, switch on the right side.
- The echo re-cut: it no longer reads as the hook replayed; the thud lands on the crash zoom.
- The last picture's heave and the dusty child shoes in every scene 10 wide.
- No black, frozen, flash or dropout frame; no text, no em-dash, nothing private on screen.
