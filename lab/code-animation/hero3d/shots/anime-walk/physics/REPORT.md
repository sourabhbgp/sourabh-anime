# Walk physics report

Made by `shots/anime-walk/physics/measure.mjs` on 2026-11-10 19:25 UTC. Rules and limits: `RULEBOOK.md`.
Code state: commit 2d6dfde plus the working tree as served by Vite. Walk data (sha1, first 10): walkAnime.json 5a513cb95d (uncommitted edits by job 3b), walk.json c724422c2a, walkClean.json a79a184558.

## Proud (100STYLE, on threes, camera on ones: what ?shot=anime-walk plays)

Page: `?shot=anime-walk`. Page says walk "threes", 10 drawings a cycle held 3, camera on ones. Dense read: 60 samples a cycle, 1.25 s as performed. Height 1.72 m, leg 0.821 m, his left is +x; L strike at sample 29, R at 0.

**43 pass, 16 fail, 2 not measured, 4 info.**

| Id | Part | Rule | Result | Measured | Limit |
|---|---|---|---|---|---|
| P1 | pelvis | bob: up and down, peak to peak, % of height | PASS | 2.39% (4.1 cm) | 1 to 3 |
| P2 | pelvis | lowest just after each heel strike, % of cycle after the strike (L, R) | PASS | 3, 8 | 0 to 15 |
| P3 | pelvis | highest at passing, % of cycle after the strike (L, R) | PASS | 28, 28 | 20 to 40 |
| P4 | pelvis | bob is two even beats a cycle (2nd harmonic bigger than the 1st) | PASS | 2nd 1.89 cm, 1st 0.38 cm | 2nd > 1st |
| P5 | pelvis | sway: side to side, peak to peak, % of height | **FAIL** | 1.33% (2.3 cm) | 1.5 to 6 |
| P6 | pelvis | sways over the standing leg (cm toward it at mid stance: L, R) | PASS | 1.1, 1.1 | both > 0 |
| P7 | pelvis | turn: hip line yaw, peak to peak, degrees | PASS | 10.2 | 4 to 14 |
| P8 | pelvis | the hip of the leading leg is forward at its heel strike (degrees: L, R) | PASS | 3.6, 3.4 | both > 0 |
| P9 | pelvis | drop: hip line roll, peak to peak, degrees | PASS | 4.0 | 3 to 12 |
| P10 | pelvis | the hip of the swinging leg drops in early stance (degrees: on L stance, on R stance) | **FAIL** | -0.7, -0.5 | both > 0 |
| P11 | pelvis | forward and back tilt, peak to peak, degrees | PASS | 2.5 | 0 to 6 |
| C1 | shoulders | turn: shoulder line yaw, peak to peak, degrees | PASS | 6.3 | 3 to 14 |
| C2 | shoulders | shoulders turn against the hips: relative phase, degrees (180 = fully opposite) | **FAIL** | 14 (correlation 0.92) | >= 60 |
| C3 | shoulders | the shoulder on the leading leg side is back at its heel strike (degrees back: L, R). Craft rule; real gait is looser | **FAIL** | -1.9, -1.0 | both > 0 |
| C4 | shoulders | shoulders stay level: shoulder line roll, peak to peak, degrees | PASS | 2.0 | <= 6 |
| C5 | chest | chest pitch (nodding forward and back), peak to peak, degrees | PASS | 3.4 | <= 4 |
| H1 | head | bob rides the body: head bob / pelvis bob | PASS | 1.01 (head 4.2 cm, 2.42% of height) | 0.7 to 1.3 |
| H2 | head | no shake: yaw / pitch / roll in space, peak to peak, degrees | PASS | 3.1 / 1.7 / 1.4 | each <= 6 |
| H3 | head | side sway, peak to peak, % of height | PASS | 2.46% (4.2 cm) | <= 6 |
| H4 | neck | neck takes the turn out: head yaw is no bigger than chest yaw, degrees | PASS | head 3.1, chest 6.3 | head <= chest + 1 |
| A1 | arms | opposite arm and leg: hand lead against foot lead, correlation (-1 = opposite, +1 = same side) | PASS | -1.00 | <= -0.7 |
| A2 | arms | arm and leg swing half a cycle apart: relative phase, degrees | PASS | 179 | >= 150 |
| A3 | upper arm | swing front to back, degrees (L, R) | PASS | 34.7, 21.5 | 15 to 45 |
| A4 | upper arm | left and right swing alike: difference as a share | **FAIL** | 0.38 | <= 0.35 |
| A5 | forearm | elbow never locked and never a marching forearm: bend min to max, degrees (L; R) | PASS | 5.1 to 40.1; 4.7 to 36.5 | 3 to 60 |
| A6 | forearm | elbow bends more at the front of the swing than at the back, degrees front / back (L; R) | PASS | 25.0 / 10.9; 8.4 / 5.2 | front > back |
| A7 | hand | hand drags: wrist reaches its front after the upper arm does, % of cycle late (L, R) | **FAIL** | -3, 20 | 0 to 15 |
| A8 | hand | hand never crosses the body centre line: closest, cm outside the centre (L, R) | PASS | 19.7, 22.9 | > 0 |
| A9 | hand | wrist travel front to back, % of height (L, R) | INFO | 18.8, 14.2 | real about 20 to 35 |
| L1 | legs | front knee nearly straight at heel strike, degrees (L, R) | PASS | 5.1, 5.1 | 0 to 10 |
| L2 | legs | knee gives under the weight after the strike (the down pose), peak in early stance, degrees (L, R) | **FAIL** | 24.6, 31.7 | 10 to 25 |
| L3 | legs | knee folds in swing, peak, degrees (L, R) | PASS | 59.4, 56.1 | 55 to 70 |
| L4 | legs | foot on the ground this share of the cycle, % (L, R) | PASS | 62, 60 | 58 to 64 |
| L5 | legs | left and right steps take the same time: L to R step, % of cycle | PASS | 52 | 50 +/- 4 |
| L6 | legs | no limp: early-stance knee, L against R, degrees apart | PASS | 7.1 | <= 8 |
| L7 | legs | no limp: lowest pelvis after L strike against after R strike, cm apart | PASS | 0.25 | <= 0.5 |
| F1 | feet | heel first: toes up at heel strike, degrees (L, R) | PASS | 14.8, 16.7 | 10 to 30 |
| F2 | feet | pushes off the ball: heel raised on the last planted sample, degrees (L, R) | PASS | 50.7, 52.3 | >= 25 |
| F3 | feet | toes point slightly out when flat, degrees (L, R) | PASS | 8.0, 8.0 | 0 to 15 |
| F4 | feet | step width: heel to heel across, % of height | PASS | 6.5% (11.1 cm) | 3 to 9 |
| F5 | feet | planted foot does not slide, cm (L, R) | PASS | 0.01, 0.01 | <= 0.5 |
| F6 | feet | never under the floor: lowest planted point, cm | PASS | 0.00 | >= -0.3 |
| V1 | pelvis, chest, head, shoulders | shake in position: what is left above the 4th harmonic (3.2 Hz), RMS cm | PASS | pelvis 0.13, chest 0.12, head 0.11, shoulderL 0.13, shoulderR 0.11 | each <= 0.15 |
| V2 | pelvis, chest, head, shoulders | shake in rotation: same residue, RMS degrees | PASS | hipYaw 0.07, hipRoll 0.11, shoulderYaw 0.15, shoulderRoll 0.02, headYaw 0.08, headPitch 0.04, headRoll 0.06, chestPitch 0.07 | each <= 0.5 |
| V3 | head, pelvis, shoulders | direction changes per cycle (a bob has 4, a sway or a turn has 2; more is wobble) | **FAIL** | headUp 4, pelvisUp 4, headSide 2, headYaw 4, headPitch 4, headRoll 4, shoulderYaw 6 | up 4, side and shoulder turn 2, head rotation 4 |
| V4 | whole body | only a few things move: head travel per cycle against the quieter hand | **FAIL** | 0.41 (travel per cycle, % of height: head 15, chest 15, pelvis 16, shoulderL 15, handL 46, handR 36, footL 87, footR 84) | <= 0.4 |
| T1 | timing | held on 3s: drawings per step (L step, R step), frames per step | INFO | 5, 5 drawings; 15, 15 frames; 1.25 s a cycle | anime ref 308866: on threes, about 8 a step |
| T2 | timing | the contact drawing shows a straight front leg: knee on the first planted drawing, degrees (L, R) | PASS | 5.1, 5.1 | 0 to 10 |
| T3 | timing | even spacing: biggest / smallest forward gap between drawings | PASS | 1.40 (11.6 to 16.2 cm) | <= 1.6 |
| V5 | whole body | held drawing stays on its ground spot while the camera moves on ones: slip inside a hold, px | PASS | 0.03 | <= 0.5 |
| V6 | whole body | a held drawing is held on screen (camera on ones): move of the figure in the frame inside a hold, px a frame; and the saw it makes, px peak to peak | **FAIL** | 8.9 px a frame; saw 36.9 (RMS 12.72) | <= 1 px a frame |
| R-fringe | hair fringe | clump swing against the head, peak to peak, degrees (smallest to biggest of 9) | **FAIL** | 3.0 to 5.4 | 0.5 to 4 |
| R-top | hair top | clump swing against the head, peak to peak, degrees (smallest to biggest of 5) | **FAIL** | 17.9 to 18.3 | 1 to 6 |
| R-side | hair side | clump swing against the head, peak to peak, degrees (smallest to biggest of 10) | **FAIL** | 9.3 to 18.4 | 1.5 to 8 |
| R-back | hair back | clump swing against the head, peak to peak, degrees (smallest to biggest of 6) | **FAIL** | 6.2 to 18.3 | 1.5 to 8 |
| R5 | hair | fringe moves less than side and back clumps (mean degrees) | PASS | fringe 3.9, side and back 14.8 | fringe < side and back |
| R6 | hair | hair answers the head late: drawings behind the head bob (mean over moving clumps) | PASS | 1.0 | 1 to 2 |
| K1 | tee hem | hem lags the hips: lift of the hem bone, cm peak to peak (approximate: bone scale times hem distance) | **FAIL** | 4.8 (scale 0.840 to 1.160, side shift 1.7 cm) | 0.5 to 3 |
| K2 | tee hem | hem is late: drawings behind the hip move | PASS | 1 (correlation -0.99) | 1 to 2 |
| K3 | tee sleeves | sleeve lags the arm: sleeve bone against the shoulder, degrees peak to peak (L, R) | **FAIL** | 0.0, 0.0 | 2 to 12 |
| K4 | shorts hem | shorts leg against the thigh, degrees peak to peak (L, R). Bone only: the cloth mesh is not read | INFO | 0.2, 0.2 | rulebook: hem trails the thigh a little |
| K5 | tee body, folds | cloth surface buzz and fold flicker | NOT MEASURED | needs pixels, not bones (see tools/cloth-buzz.py) |  |
| S1 | flip-flops | sole hangs off the heel after push off, is back on the foot at the strike and when flat: lag asked for by the walk table, 0 to 1: widest / at strike / flat (L; R) | PASS | 1.00 / 0.00 / 0.01; 1.00 / 0.00 / 0.02 | widest >= 0.5, others <= 0.15 |
| S2 | flip-flops | widest gap, % of cycle after toe off (L, R) | INFO | 2, 2 | rulebook: at or just after toe off, shut by mid swing |
| S3 | flip-flops | how the sole mesh shows that lag on screen | NOT MEASURED | mesh bend, needs pixels |  |

## Proud, camera on the drawings (?cam=held, the compare page)

Page: `?shot=anime-walk&cam=held`. Page says walk "threes", 10 drawings a cycle held 3, camera on the drawings. Dense read: 60 samples a cycle, 1.25 s as performed. Height 1.72 m, leg 0.821 m, his left is +x; L strike at sample 29, R at 0.

**44 pass, 15 fail, 2 not measured, 4 info.**

| Id | Part | Rule | Result | Measured | Limit |
|---|---|---|---|---|---|
| P1 | pelvis | bob: up and down, peak to peak, % of height | PASS | 2.39% (4.1 cm) | 1 to 3 |
| P2 | pelvis | lowest just after each heel strike, % of cycle after the strike (L, R) | PASS | 3, 8 | 0 to 15 |
| P3 | pelvis | highest at passing, % of cycle after the strike (L, R) | PASS | 28, 28 | 20 to 40 |
| P4 | pelvis | bob is two even beats a cycle (2nd harmonic bigger than the 1st) | PASS | 2nd 1.89 cm, 1st 0.38 cm | 2nd > 1st |
| P5 | pelvis | sway: side to side, peak to peak, % of height | **FAIL** | 1.33% (2.3 cm) | 1.5 to 6 |
| P6 | pelvis | sways over the standing leg (cm toward it at mid stance: L, R) | PASS | 1.1, 1.1 | both > 0 |
| P7 | pelvis | turn: hip line yaw, peak to peak, degrees | PASS | 10.2 | 4 to 14 |
| P8 | pelvis | the hip of the leading leg is forward at its heel strike (degrees: L, R) | PASS | 3.6, 3.4 | both > 0 |
| P9 | pelvis | drop: hip line roll, peak to peak, degrees | PASS | 4.0 | 3 to 12 |
| P10 | pelvis | the hip of the swinging leg drops in early stance (degrees: on L stance, on R stance) | **FAIL** | -0.7, -0.5 | both > 0 |
| P11 | pelvis | forward and back tilt, peak to peak, degrees | PASS | 2.5 | 0 to 6 |
| C1 | shoulders | turn: shoulder line yaw, peak to peak, degrees | PASS | 6.3 | 3 to 14 |
| C2 | shoulders | shoulders turn against the hips: relative phase, degrees (180 = fully opposite) | **FAIL** | 14 (correlation 0.92) | >= 60 |
| C3 | shoulders | the shoulder on the leading leg side is back at its heel strike (degrees back: L, R). Craft rule; real gait is looser | **FAIL** | -1.9, -1.0 | both > 0 |
| C4 | shoulders | shoulders stay level: shoulder line roll, peak to peak, degrees | PASS | 2.0 | <= 6 |
| C5 | chest | chest pitch (nodding forward and back), peak to peak, degrees | PASS | 3.4 | <= 4 |
| H1 | head | bob rides the body: head bob / pelvis bob | PASS | 1.01 (head 4.2 cm, 2.42% of height) | 0.7 to 1.3 |
| H2 | head | no shake: yaw / pitch / roll in space, peak to peak, degrees | PASS | 3.1 / 1.7 / 1.4 | each <= 6 |
| H3 | head | side sway, peak to peak, % of height | PASS | 2.46% (4.2 cm) | <= 6 |
| H4 | neck | neck takes the turn out: head yaw is no bigger than chest yaw, degrees | PASS | head 3.1, chest 6.3 | head <= chest + 1 |
| A1 | arms | opposite arm and leg: hand lead against foot lead, correlation (-1 = opposite, +1 = same side) | PASS | -1.00 | <= -0.7 |
| A2 | arms | arm and leg swing half a cycle apart: relative phase, degrees | PASS | 179 | >= 150 |
| A3 | upper arm | swing front to back, degrees (L, R) | PASS | 34.7, 21.5 | 15 to 45 |
| A4 | upper arm | left and right swing alike: difference as a share | **FAIL** | 0.38 | <= 0.35 |
| A5 | forearm | elbow never locked and never a marching forearm: bend min to max, degrees (L; R) | PASS | 5.1 to 40.1; 4.7 to 36.5 | 3 to 60 |
| A6 | forearm | elbow bends more at the front of the swing than at the back, degrees front / back (L; R) | PASS | 25.0 / 10.9; 8.4 / 5.2 | front > back |
| A7 | hand | hand drags: wrist reaches its front after the upper arm does, % of cycle late (L, R) | **FAIL** | -3, 20 | 0 to 15 |
| A8 | hand | hand never crosses the body centre line: closest, cm outside the centre (L, R) | PASS | 19.7, 22.9 | > 0 |
| A9 | hand | wrist travel front to back, % of height (L, R) | INFO | 18.8, 14.2 | real about 20 to 35 |
| L1 | legs | front knee nearly straight at heel strike, degrees (L, R) | PASS | 5.1, 5.1 | 0 to 10 |
| L2 | legs | knee gives under the weight after the strike (the down pose), peak in early stance, degrees (L, R) | **FAIL** | 24.6, 31.7 | 10 to 25 |
| L3 | legs | knee folds in swing, peak, degrees (L, R) | PASS | 59.4, 56.1 | 55 to 70 |
| L4 | legs | foot on the ground this share of the cycle, % (L, R) | PASS | 62, 60 | 58 to 64 |
| L5 | legs | left and right steps take the same time: L to R step, % of cycle | PASS | 52 | 50 +/- 4 |
| L6 | legs | no limp: early-stance knee, L against R, degrees apart | PASS | 7.1 | <= 8 |
| L7 | legs | no limp: lowest pelvis after L strike against after R strike, cm apart | PASS | 0.25 | <= 0.5 |
| F1 | feet | heel first: toes up at heel strike, degrees (L, R) | PASS | 14.8, 16.7 | 10 to 30 |
| F2 | feet | pushes off the ball: heel raised on the last planted sample, degrees (L, R) | PASS | 50.7, 52.3 | >= 25 |
| F3 | feet | toes point slightly out when flat, degrees (L, R) | PASS | 8.0, 8.0 | 0 to 15 |
| F4 | feet | step width: heel to heel across, % of height | PASS | 6.5% (11.1 cm) | 3 to 9 |
| F5 | feet | planted foot does not slide, cm (L, R) | PASS | 0.01, 0.01 | <= 0.5 |
| F6 | feet | never under the floor: lowest planted point, cm | PASS | 0.00 | >= -0.3 |
| V1 | pelvis, chest, head, shoulders | shake in position: what is left above the 4th harmonic (3.2 Hz), RMS cm | PASS | pelvis 0.13, chest 0.12, head 0.11, shoulderL 0.13, shoulderR 0.11 | each <= 0.15 |
| V2 | pelvis, chest, head, shoulders | shake in rotation: same residue, RMS degrees | PASS | hipYaw 0.07, hipRoll 0.11, shoulderYaw 0.15, shoulderRoll 0.02, headYaw 0.08, headPitch 0.04, headRoll 0.06, chestPitch 0.07 | each <= 0.5 |
| V3 | head, pelvis, shoulders | direction changes per cycle (a bob has 4, a sway or a turn has 2; more is wobble) | **FAIL** | headUp 4, pelvisUp 4, headSide 2, headYaw 4, headPitch 4, headRoll 4, shoulderYaw 6 | up 4, side and shoulder turn 2, head rotation 4 |
| V4 | whole body | only a few things move: head travel per cycle against the quieter hand | **FAIL** | 0.41 (travel per cycle, % of height: head 15, chest 15, pelvis 16, shoulderL 15, handL 46, handR 36, footL 87, footR 84) | <= 0.4 |
| T1 | timing | held on 3s: drawings per step (L step, R step), frames per step | INFO | 5, 5 drawings; 15, 15 frames; 1.25 s a cycle | anime ref 308866: on threes, about 8 a step |
| T2 | timing | the contact drawing shows a straight front leg: knee on the first planted drawing, degrees (L, R) | PASS | 5.1, 5.1 | 0 to 10 |
| T3 | timing | even spacing: biggest / smallest forward gap between drawings | PASS | 1.40 (11.6 to 16.2 cm) | <= 1.6 |
| V5 | whole body | held drawing stays on its ground spot while the camera moves on ones: slip inside a hold, px | PASS | 0.00 | <= 0.5 |
| V6 | whole body | a held drawing is held on screen (camera on the drawings): move of the figure in the frame inside a hold, px a frame; and the saw it makes, px peak to peak | PASS | 0.0 px a frame; saw 12.3 (RMS 3.13) | <= 1 px a frame |
| R-fringe | hair fringe | clump swing against the head, peak to peak, degrees (smallest to biggest of 9) | **FAIL** | 3.0 to 5.4 | 0.5 to 4 |
| R-top | hair top | clump swing against the head, peak to peak, degrees (smallest to biggest of 5) | **FAIL** | 17.9 to 18.3 | 1 to 6 |
| R-side | hair side | clump swing against the head, peak to peak, degrees (smallest to biggest of 10) | **FAIL** | 9.3 to 18.4 | 1.5 to 8 |
| R-back | hair back | clump swing against the head, peak to peak, degrees (smallest to biggest of 6) | **FAIL** | 6.2 to 18.3 | 1.5 to 8 |
| R5 | hair | fringe moves less than side and back clumps (mean degrees) | PASS | fringe 3.9, side and back 14.8 | fringe < side and back |
| R6 | hair | hair answers the head late: drawings behind the head bob (mean over moving clumps) | PASS | 1.0 | 1 to 2 |
| K1 | tee hem | hem lags the hips: lift of the hem bone, cm peak to peak (approximate: bone scale times hem distance) | **FAIL** | 4.8 (scale 0.840 to 1.160, side shift 1.7 cm) | 0.5 to 3 |
| K2 | tee hem | hem is late: drawings behind the hip move | PASS | 1 (correlation -0.99) | 1 to 2 |
| K3 | tee sleeves | sleeve lags the arm: sleeve bone against the shoulder, degrees peak to peak (L, R) | **FAIL** | 0.0, 0.0 | 2 to 12 |
| K4 | shorts hem | shorts leg against the thigh, degrees peak to peak (L, R). Bone only: the cloth mesh is not read | INFO | 0.2, 0.2 | rulebook: hem trails the thigh a little |
| K5 | tee body, folds | cloth surface buzz and fold flicker | NOT MEASURED | needs pixels, not bones (see tools/cloth-buzz.py) |  |
| S1 | flip-flops | sole hangs off the heel after push off, is back on the foot at the strike and when flat: lag asked for by the walk table, 0 to 1: widest / at strike / flat (L; R) | PASS | 1.00 / 0.00 / 0.01; 1.00 / 0.00 / 0.02 | widest >= 0.5, others <= 0.15 |
| S2 | flip-flops | widest gap, % of cycle after toe off (L, R) | INFO | 2, 2 | rulebook: at or just after toe off, shut by mid swing |
| S3 | flip-flops | how the sole mesh shows that lag on screen | NOT MEASURED | mesh bend, needs pixels |  |

## old (CMU 35_02, on twos, camera on ones: the walk Sourabh saw vibrate)

Page: `?shot=anime-walk&old=1`. Page says walk "old", 14 drawings a cycle held 2, camera on ones. Dense read: 28 samples a cycle, 1.17 s as performed. Height 1.72 m, leg 0.821 m, his left is +x; L strike at sample 27, R at 13.

**46 pass, 13 fail, 2 not measured, 4 info.**

| Id | Part | Rule | Result | Measured | Limit |
|---|---|---|---|---|---|
| P1 | pelvis | bob: up and down, peak to peak, % of height | PASS | 2.70% (4.6 cm) | 1 to 3 |
| P2 | pelvis | lowest just after each heel strike, % of cycle after the strike (L, R) | PASS | 0, 0 | 0 to 15 |
| P3 | pelvis | highest at passing, % of cycle after the strike (L, R) | PASS | 25, 29 | 20 to 40 |
| P4 | pelvis | bob is two even beats a cycle (2nd harmonic bigger than the 1st) | PASS | 2nd 2.15 cm, 1st 0.22 cm | 2nd > 1st |
| P5 | pelvis | sway: side to side, peak to peak, % of height | **FAIL** | 1.45% (2.5 cm) | 1.5 to 6 |
| P6 | pelvis | sways over the standing leg (cm toward it at mid stance: L, R) | PASS | 1.2, 1.1 | both > 0 |
| P7 | pelvis | turn: hip line yaw, peak to peak, degrees | PASS | 4.8 | 4 to 14 |
| P8 | pelvis | the hip of the leading leg is forward at its heel strike (degrees: L, R) | PASS | 1.9, 1.9 | both > 0 |
| P9 | pelvis | drop: hip line roll, peak to peak, degrees | PASS | 6.5 | 3 to 12 |
| P10 | pelvis | the hip of the swinging leg drops in early stance (degrees: on L stance, on R stance) | PASS | 1.2, 1.4 | both > 0 |
| P11 | pelvis | forward and back tilt, peak to peak, degrees | PASS | 1.3 | 0 to 6 |
| C1 | shoulders | turn: shoulder line yaw, peak to peak, degrees | PASS | 7.1 | 3 to 14 |
| C2 | shoulders | shoulders turn against the hips: relative phase, degrees (180 = fully opposite) | PASS | 169 (correlation -0.89) | >= 60 |
| C3 | shoulders | the shoulder on the leading leg side is back at its heel strike (degrees back: L, R). Craft rule; real gait is looser | PASS | 3.3, 3.6 | both > 0 |
| C4 | shoulders | shoulders stay level: shoulder line roll, peak to peak, degrees | PASS | 2.7 | <= 6 |
| C5 | chest | chest pitch (nodding forward and back), peak to peak, degrees | PASS | 1.6 | <= 4 |
| H1 | head | bob rides the body: head bob / pelvis bob | PASS | 1.00 (head 4.7 cm, 2.70% of height) | 0.7 to 1.3 |
| H2 | head | no shake: yaw / pitch / roll in space, peak to peak, degrees | PASS | 1.8 / 1.1 / 1.3 | each <= 6 |
| H3 | head | side sway, peak to peak, % of height | PASS | 1.45% (2.5 cm) | <= 6 |
| H4 | neck | neck takes the turn out: head yaw is no bigger than chest yaw, degrees | PASS | head 1.8, chest 7.0 | head <= chest + 1 |
| A1 | arms | opposite arm and leg: hand lead against foot lead, correlation (-1 = opposite, +1 = same side) | PASS | -0.99 | <= -0.7 |
| A2 | arms | arm and leg swing half a cycle apart: relative phase, degrees | PASS | 173 | >= 150 |
| A3 | upper arm | swing front to back, degrees (L, R) | **FAIL** | 15.5, 13.4 | 15 to 45 |
| A4 | upper arm | left and right swing alike: difference as a share | PASS | 0.13 | <= 0.35 |
| A5 | forearm | elbow never locked and never a marching forearm: bend min to max, degrees (L; R) | PASS | 26.0 to 35.7; 18.8 to 33.2 | 3 to 60 |
| A6 | forearm | elbow bends more at the front of the swing than at the back, degrees front / back (L; R) | PASS | 35.7 / 26.1; 32.7 / 19.8 | front > back |
| A7 | hand | hand drags: wrist reaches its front after the upper arm does, % of cycle late (L, R) | PASS | 0, 0 | 0 to 15 |
| A8 | hand | hand never crosses the body centre line: closest, cm outside the centre (L, R) | PASS | 22.7, 22.3 | > 0 |
| A9 | hand | wrist travel front to back, % of height (L, R) | INFO | 10.7, 10.1 | real about 20 to 35 |
| L1 | legs | front knee nearly straight at heel strike, degrees (L, R) | **FAIL** | 17.6, 21.8 | 0 to 10 |
| L2 | legs | knee gives under the weight after the strike (the down pose), peak in early stance, degrees (L, R) | PASS | 21.1, 21.8 | 10 to 25 |
| L3 | legs | knee folds in swing, peak, degrees (L, R) | PASS | 66.0, 69.0 | 55 to 70 |
| L4 | legs | foot on the ground this share of the cycle, % (L, R) | PASS | 61, 61 | 58 to 64 |
| L5 | legs | left and right steps take the same time: L to R step, % of cycle | PASS | 50 | 50 +/- 4 |
| L6 | legs | no limp: early-stance knee, L against R, degrees apart | PASS | 0.6 | <= 8 |
| L7 | legs | no limp: lowest pelvis after L strike against after R strike, cm apart | **FAIL** | 0.78 | <= 0.5 |
| F1 | feet | heel first: toes up at heel strike, degrees (L, R) | PASS | 15.1, 14.0 | 10 to 30 |
| F2 | feet | pushes off the ball: heel raised on the last planted sample, degrees (L, R) | PASS | 40.8, 38.7 | >= 25 |
| F3 | feet | toes point slightly out when flat, degrees (L, R) | PASS | 8.0, 8.0 | 0 to 15 |
| F4 | feet | step width: heel to heel across, % of height | PASS | 7.4% (12.8 cm) | 3 to 9 |
| F5 | feet | planted foot does not slide, cm (L, R) | PASS | 0.00, 0.00 | <= 0.5 |
| F6 | feet | never under the floor: lowest planted point, cm | PASS | -0.00 | >= -0.3 |
| V1 | pelvis, chest, head, shoulders | shake in position: what is left above the 4th harmonic (3.4 Hz), RMS cm | PASS | pelvis 0.12, chest 0.12, head 0.12, shoulderL 0.12, shoulderR 0.12 | each <= 0.15 |
| V2 | pelvis, chest, head, shoulders | shake in rotation: same residue, RMS degrees | PASS | hipYaw 0.04, hipRoll 0.07, shoulderYaw 0.02, shoulderRoll 0.03, headYaw 0.00, headPitch 0.02, headRoll 0.01, chestPitch 0.03 | each <= 0.5 |
| V3 | head, pelvis, shoulders | direction changes per cycle (a bob has 4, a sway or a turn has 2; more is wobble) | PASS | headUp 4, pelvisUp 4, headSide 2, headYaw 2, headPitch 2, headRoll 2, shoulderYaw 2 | up 4, side and shoulder turn 2, head rotation 4 |
| V4 | whole body | only a few things move: head travel per cycle against the quieter hand | **FAIL** | 0.55 (travel per cycle, % of height: head 13, chest 13, pelvis 14, shoulderL 13, handL 25, handR 24, footL 73, footR 75) | <= 0.4 |
| T1 | timing | held on 2s: drawings per step (L step, R step), frames per step | INFO | 7, 7 drawings; 14, 14 frames; 1.17 s a cycle | anime ref 308866: on threes, about 8 a step |
| T2 | timing | the contact drawing shows a straight front leg: knee on the first planted drawing, degrees (L, R) | **FAIL** | 21.1, 17.5 | 0 to 10 |
| T3 | timing | even spacing: biggest / smallest forward gap between drawings | PASS | 1.00 (8.5 to 8.5 cm) | <= 1.6 |
| V5 | whole body | held drawing stays on its ground spot while the camera moves on ones: slip inside a hold, px | PASS | 0.02 | <= 0.5 |
| V6 | whole body | a held drawing is held on screen (camera on ones): move of the figure in the frame inside a hold, px a frame; and the saw it makes, px peak to peak | **FAIL** | 7.8 px a frame; saw 26.1 (RMS 8.29) | <= 1 px a frame |
| R-fringe | hair fringe | clump swing against the head, peak to peak, degrees (smallest to biggest of 9) | **FAIL** | 3.0 to 5.4 | 0.5 to 4 |
| R-top | hair top | clump swing against the head, peak to peak, degrees (smallest to biggest of 5) | **FAIL** | 17.1 to 18.3 | 1 to 6 |
| R-side | hair side | clump swing against the head, peak to peak, degrees (smallest to biggest of 10) | **FAIL** | 9.3 to 18.4 | 1.5 to 8 |
| R-back | hair back | clump swing against the head, peak to peak, degrees (smallest to biggest of 6) | **FAIL** | 6.2 to 18.1 | 1.5 to 8 |
| R5 | hair | fringe moves less than side and back clumps (mean degrees) | PASS | fringe 3.9, side and back 14.7 | fringe < side and back |
| R6 | hair | hair answers the head late: drawings behind the head bob (mean over moving clumps) | PASS | 1.0 | 1 to 2 |
| K1 | tee hem | hem lags the hips: lift of the hem bone, cm peak to peak (approximate: bone scale times hem distance) | **FAIL** | 4.8 (scale 0.840 to 1.160, side shift 1.3 cm) | 0.5 to 3 |
| K2 | tee hem | hem is late: drawings behind the hip move | PASS | 1 (correlation -0.99) | 1 to 2 |
| K3 | tee sleeves | sleeve lags the arm: sleeve bone against the shoulder, degrees peak to peak (L, R) | **FAIL** | 0.0, 0.0 | 2 to 12 |
| K4 | shorts hem | shorts leg against the thigh, degrees peak to peak (L, R). Bone only: the cloth mesh is not read | INFO | 0.3, 0.4 | rulebook: hem trails the thigh a little |
| K5 | tee body, folds | cloth surface buzz and fold flicker | NOT MEASURED | needs pixels, not bones (see tools/cloth-buzz.py) |  |
| S1 | flip-flops | sole hangs off the heel after push off, is back on the foot at the strike and when flat: lag asked for by the walk table, 0 to 1: widest / at strike / flat (L; R) | PASS | 1.00 / 0.00 / 0.04; 1.00 / 0.00 / 0.03 | widest >= 0.5, others <= 0.15 |
| S2 | flip-flops | widest gap, % of cycle after toe off (L, R) | INFO | 4, 4 | rulebook: at or just after toe off, shut by mid swing |
| S3 | flip-flops | how the sole mesh shows that lag on screen | NOT MEASURED | mesh bend, needs pixels |  |

## clean (job 3b: CMU 35_02 cleaned), camera on ones

Page: `?shot=anime-walk&walk=clean`. Page says walk "clean", 14 drawings a cycle held 2, camera on ones. Dense read: 28 samples a cycle, 1.17 s as performed. Height 1.72 m, leg 0.821 m, his left is +x; L strike at sample 27, R at 13.

**46 pass, 13 fail, 2 not measured, 4 info.**

| Id | Part | Rule | Result | Measured | Limit |
|---|---|---|---|---|---|
| P1 | pelvis | bob: up and down, peak to peak, % of height | PASS | 2.67% (4.6 cm) | 1 to 3 |
| P2 | pelvis | lowest just after each heel strike, % of cycle after the strike (L, R) | PASS | 0, 0 | 0 to 15 |
| P3 | pelvis | highest at passing, % of cycle after the strike (L, R) | PASS | 25, 25 | 20 to 40 |
| P4 | pelvis | bob is two even beats a cycle (2nd harmonic bigger than the 1st) | PASS | 2nd 2.15 cm, 1st 0.22 cm | 2nd > 1st |
| P5 | pelvis | sway: side to side, peak to peak, % of height | **FAIL** | 1.45% (2.5 cm) | 1.5 to 6 |
| P6 | pelvis | sways over the standing leg (cm toward it at mid stance: L, R) | PASS | 1.2, 1.1 | both > 0 |
| P7 | pelvis | turn: hip line yaw, peak to peak, degrees | PASS | 4.8 | 4 to 14 |
| P8 | pelvis | the hip of the leading leg is forward at its heel strike (degrees: L, R) | PASS | 1.9, 1.9 | both > 0 |
| P9 | pelvis | drop: hip line roll, peak to peak, degrees | PASS | 6.5 | 3 to 12 |
| P10 | pelvis | the hip of the swinging leg drops in early stance (degrees: on L stance, on R stance) | PASS | 1.2, 1.4 | both > 0 |
| P11 | pelvis | forward and back tilt, peak to peak, degrees | PASS | 1.3 | 0 to 6 |
| C1 | shoulders | turn: shoulder line yaw, peak to peak, degrees | PASS | 7.1 | 3 to 14 |
| C2 | shoulders | shoulders turn against the hips: relative phase, degrees (180 = fully opposite) | PASS | 169 (correlation -0.89) | >= 60 |
| C3 | shoulders | the shoulder on the leading leg side is back at its heel strike (degrees back: L, R). Craft rule; real gait is looser | PASS | 3.3, 3.6 | both > 0 |
| C4 | shoulders | shoulders stay level: shoulder line roll, peak to peak, degrees | PASS | 2.7 | <= 6 |
| C5 | chest | chest pitch (nodding forward and back), peak to peak, degrees | PASS | 1.6 | <= 4 |
| H1 | head | bob rides the body: head bob / pelvis bob | PASS | 1.00 (head 4.6 cm, 2.67% of height) | 0.7 to 1.3 |
| H2 | head | no shake: yaw / pitch / roll in space, peak to peak, degrees | PASS | 1.8 / 1.1 / 1.3 | each <= 6 |
| H3 | head | side sway, peak to peak, % of height | PASS | 1.45% (2.5 cm) | <= 6 |
| H4 | neck | neck takes the turn out: head yaw is no bigger than chest yaw, degrees | PASS | head 1.8, chest 7.0 | head <= chest + 1 |
| A1 | arms | opposite arm and leg: hand lead against foot lead, correlation (-1 = opposite, +1 = same side) | PASS | -0.99 | <= -0.7 |
| A2 | arms | arm and leg swing half a cycle apart: relative phase, degrees | PASS | 173 | >= 150 |
| A3 | upper arm | swing front to back, degrees (L, R) | **FAIL** | 15.5, 13.4 | 15 to 45 |
| A4 | upper arm | left and right swing alike: difference as a share | PASS | 0.13 | <= 0.35 |
| A5 | forearm | elbow never locked and never a marching forearm: bend min to max, degrees (L; R) | PASS | 26.0 to 35.7; 18.8 to 33.2 | 3 to 60 |
| A6 | forearm | elbow bends more at the front of the swing than at the back, degrees front / back (L; R) | PASS | 35.7 / 26.1; 32.7 / 19.8 | front > back |
| A7 | hand | hand drags: wrist reaches its front after the upper arm does, % of cycle late (L, R) | PASS | 0, 0 | 0 to 15 |
| A8 | hand | hand never crosses the body centre line: closest, cm outside the centre (L, R) | PASS | 22.7, 22.3 | > 0 |
| A9 | hand | wrist travel front to back, % of height (L, R) | INFO | 10.7, 10.1 | real about 20 to 35 |
| L1 | legs | front knee nearly straight at heel strike, degrees (L, R) | **FAIL** | 19.8, 22.3 | 0 to 10 |
| L2 | legs | knee gives under the weight after the strike (the down pose), peak in early stance, degrees (L, R) | PASS | 24.2, 24.0 | 10 to 25 |
| L3 | legs | knee folds in swing, peak, degrees (L, R) | PASS | 66.4, 69.6 | 55 to 70 |
| L4 | legs | foot on the ground this share of the cycle, % (L, R) | PASS | 61, 61 | 58 to 64 |
| L5 | legs | left and right steps take the same time: L to R step, % of cycle | PASS | 50 | 50 +/- 4 |
| L6 | legs | no limp: early-stance knee, L against R, degrees apart | PASS | 0.3 | <= 8 |
| L7 | legs | no limp: lowest pelvis after L strike against after R strike, cm apart | **FAIL** | 0.59 | <= 0.5 |
| F1 | feet | heel first: toes up at heel strike, degrees (L, R) | PASS | 15.1, 14.0 | 10 to 30 |
| F2 | feet | pushes off the ball: heel raised on the last planted sample, degrees (L, R) | PASS | 40.8, 38.7 | >= 25 |
| F3 | feet | toes point slightly out when flat, degrees (L, R) | PASS | 8.0, 8.0 | 0 to 15 |
| F4 | feet | step width: heel to heel across, % of height | PASS | 7.4% (12.8 cm) | 3 to 9 |
| F5 | feet | planted foot does not slide, cm (L, R) | PASS | 0.00, 0.00 | <= 0.5 |
| F6 | feet | never under the floor: lowest planted point, cm | PASS | -0.00 | >= -0.3 |
| V1 | pelvis, chest, head, shoulders | shake in position: what is left above the 4th harmonic (3.4 Hz), RMS cm | PASS | pelvis 0.08, chest 0.08, head 0.08, shoulderL 0.08, shoulderR 0.08 | each <= 0.15 |
| V2 | pelvis, chest, head, shoulders | shake in rotation: same residue, RMS degrees | PASS | hipYaw 0.04, hipRoll 0.07, shoulderYaw 0.02, shoulderRoll 0.03, headYaw 0.00, headPitch 0.02, headRoll 0.01, chestPitch 0.03 | each <= 0.5 |
| V3 | head, pelvis, shoulders | direction changes per cycle (a bob has 4, a sway or a turn has 2; more is wobble) | PASS | headUp 4, pelvisUp 4, headSide 2, headYaw 2, headPitch 2, headRoll 2, shoulderYaw 2 | up 4, side and shoulder turn 2, head rotation 4 |
| V4 | whole body | only a few things move: head travel per cycle against the quieter hand | **FAIL** | 0.55 (travel per cycle, % of height: head 13, chest 13, pelvis 14, shoulderL 13, handL 24, handR 23, footL 73, footR 75) | <= 0.4 |
| T1 | timing | held on 2s: drawings per step (L step, R step), frames per step | INFO | 7, 7 drawings; 14, 14 frames; 1.17 s a cycle | anime ref 308866: on threes, about 8 a step |
| T2 | timing | the contact drawing shows a straight front leg: knee on the first planted drawing, degrees (L, R) | **FAIL** | 24.2, 20.7 | 0 to 10 |
| T3 | timing | even spacing: biggest / smallest forward gap between drawings | PASS | 1.00 (8.5 to 8.5 cm) | <= 1.6 |
| V5 | whole body | held drawing stays on its ground spot while the camera moves on ones: slip inside a hold, px | PASS | 0.02 | <= 0.5 |
| V6 | whole body | a held drawing is held on screen (camera on ones): move of the figure in the frame inside a hold, px a frame; and the saw it makes, px peak to peak | **FAIL** | 7.8 px a frame; saw 26.1 (RMS 8.28) | <= 1 px a frame |
| R-fringe | hair fringe | clump swing against the head, peak to peak, degrees (smallest to biggest of 9) | **FAIL** | 2.5 to 4.5 | 0.5 to 4 |
| R-top | hair top | clump swing against the head, peak to peak, degrees (smallest to biggest of 5) | **FAIL** | 15.4 to 18.3 | 1 to 6 |
| R-side | hair side | clump swing against the head, peak to peak, degrees (smallest to biggest of 10) | **FAIL** | 7.7 to 18.4 | 1.5 to 8 |
| R-back | hair back | clump swing against the head, peak to peak, degrees (smallest to biggest of 6) | **FAIL** | 5.2 to 17.3 | 1.5 to 8 |
| R5 | hair | fringe moves less than side and back clumps (mean degrees) | PASS | fringe 3.2, side and back 13.8 | fringe < side and back |
| R6 | hair | hair answers the head late: drawings behind the head bob (mean over moving clumps) | PASS | 1.0 | 1 to 2 |
| K1 | tee hem | hem lags the hips: lift of the hem bone, cm peak to peak (approximate: bone scale times hem distance) | **FAIL** | 4.6 (scale 0.840 to 1.160, side shift 1.3 cm) | 0.5 to 3 |
| K2 | tee hem | hem is late: drawings behind the hip move | PASS | 1 (correlation -1.00) | 1 to 2 |
| K3 | tee sleeves | sleeve lags the arm: sleeve bone against the shoulder, degrees peak to peak (L, R) | **FAIL** | 0.0, 0.0 | 2 to 12 |
| K4 | shorts hem | shorts leg against the thigh, degrees peak to peak (L, R). Bone only: the cloth mesh is not read | INFO | 0.3, 0.3 | rulebook: hem trails the thigh a little |
| K5 | tee body, folds | cloth surface buzz and fold flicker | NOT MEASURED | needs pixels, not bones (see tools/cloth-buzz.py) |  |
| S1 | flip-flops | sole hangs off the heel after push off, is back on the foot at the strike and when flat: lag asked for by the walk table, 0 to 1: widest / at strike / flat (L; R) | PASS | 1.00 / 0.00 / 0.04; 1.00 / 0.00 / 0.03 | widest >= 0.5, others <= 0.15 |
| S2 | flip-flops | widest gap, % of cycle after toe off (L, R) | INFO | 4, 4 | rulebook: at or just after toe off, shut by mid swing |
| S3 | flip-flops | how the sole mesh shows that lag on screen | NOT MEASURED | mesh bend, needs pixels |  |

## clean, camera on the drawings (?cam=held, the compare page)

Page: `?shot=anime-walk&walk=clean&cam=held`. Page says walk "clean", 14 drawings a cycle held 2, camera on the drawings. Dense read: 28 samples a cycle, 1.17 s as performed. Height 1.72 m, leg 0.821 m, his left is +x; L strike at sample 27, R at 13.

**47 pass, 12 fail, 2 not measured, 4 info.**

| Id | Part | Rule | Result | Measured | Limit |
|---|---|---|---|---|---|
| P1 | pelvis | bob: up and down, peak to peak, % of height | PASS | 2.67% (4.6 cm) | 1 to 3 |
| P2 | pelvis | lowest just after each heel strike, % of cycle after the strike (L, R) | PASS | 0, 0 | 0 to 15 |
| P3 | pelvis | highest at passing, % of cycle after the strike (L, R) | PASS | 25, 25 | 20 to 40 |
| P4 | pelvis | bob is two even beats a cycle (2nd harmonic bigger than the 1st) | PASS | 2nd 2.15 cm, 1st 0.22 cm | 2nd > 1st |
| P5 | pelvis | sway: side to side, peak to peak, % of height | **FAIL** | 1.45% (2.5 cm) | 1.5 to 6 |
| P6 | pelvis | sways over the standing leg (cm toward it at mid stance: L, R) | PASS | 1.2, 1.1 | both > 0 |
| P7 | pelvis | turn: hip line yaw, peak to peak, degrees | PASS | 4.8 | 4 to 14 |
| P8 | pelvis | the hip of the leading leg is forward at its heel strike (degrees: L, R) | PASS | 1.9, 1.9 | both > 0 |
| P9 | pelvis | drop: hip line roll, peak to peak, degrees | PASS | 6.5 | 3 to 12 |
| P10 | pelvis | the hip of the swinging leg drops in early stance (degrees: on L stance, on R stance) | PASS | 1.2, 1.4 | both > 0 |
| P11 | pelvis | forward and back tilt, peak to peak, degrees | PASS | 1.3 | 0 to 6 |
| C1 | shoulders | turn: shoulder line yaw, peak to peak, degrees | PASS | 7.1 | 3 to 14 |
| C2 | shoulders | shoulders turn against the hips: relative phase, degrees (180 = fully opposite) | PASS | 169 (correlation -0.89) | >= 60 |
| C3 | shoulders | the shoulder on the leading leg side is back at its heel strike (degrees back: L, R). Craft rule; real gait is looser | PASS | 3.3, 3.6 | both > 0 |
| C4 | shoulders | shoulders stay level: shoulder line roll, peak to peak, degrees | PASS | 2.7 | <= 6 |
| C5 | chest | chest pitch (nodding forward and back), peak to peak, degrees | PASS | 1.6 | <= 4 |
| H1 | head | bob rides the body: head bob / pelvis bob | PASS | 1.00 (head 4.6 cm, 2.67% of height) | 0.7 to 1.3 |
| H2 | head | no shake: yaw / pitch / roll in space, peak to peak, degrees | PASS | 1.8 / 1.1 / 1.3 | each <= 6 |
| H3 | head | side sway, peak to peak, % of height | PASS | 1.45% (2.5 cm) | <= 6 |
| H4 | neck | neck takes the turn out: head yaw is no bigger than chest yaw, degrees | PASS | head 1.8, chest 7.0 | head <= chest + 1 |
| A1 | arms | opposite arm and leg: hand lead against foot lead, correlation (-1 = opposite, +1 = same side) | PASS | -0.99 | <= -0.7 |
| A2 | arms | arm and leg swing half a cycle apart: relative phase, degrees | PASS | 173 | >= 150 |
| A3 | upper arm | swing front to back, degrees (L, R) | **FAIL** | 15.5, 13.4 | 15 to 45 |
| A4 | upper arm | left and right swing alike: difference as a share | PASS | 0.13 | <= 0.35 |
| A5 | forearm | elbow never locked and never a marching forearm: bend min to max, degrees (L; R) | PASS | 26.0 to 35.7; 18.8 to 33.2 | 3 to 60 |
| A6 | forearm | elbow bends more at the front of the swing than at the back, degrees front / back (L; R) | PASS | 35.7 / 26.1; 32.7 / 19.8 | front > back |
| A7 | hand | hand drags: wrist reaches its front after the upper arm does, % of cycle late (L, R) | PASS | 0, 0 | 0 to 15 |
| A8 | hand | hand never crosses the body centre line: closest, cm outside the centre (L, R) | PASS | 22.7, 22.3 | > 0 |
| A9 | hand | wrist travel front to back, % of height (L, R) | INFO | 10.7, 10.1 | real about 20 to 35 |
| L1 | legs | front knee nearly straight at heel strike, degrees (L, R) | **FAIL** | 19.8, 22.3 | 0 to 10 |
| L2 | legs | knee gives under the weight after the strike (the down pose), peak in early stance, degrees (L, R) | PASS | 24.2, 24.0 | 10 to 25 |
| L3 | legs | knee folds in swing, peak, degrees (L, R) | PASS | 66.4, 69.6 | 55 to 70 |
| L4 | legs | foot on the ground this share of the cycle, % (L, R) | PASS | 61, 61 | 58 to 64 |
| L5 | legs | left and right steps take the same time: L to R step, % of cycle | PASS | 50 | 50 +/- 4 |
| L6 | legs | no limp: early-stance knee, L against R, degrees apart | PASS | 0.3 | <= 8 |
| L7 | legs | no limp: lowest pelvis after L strike against after R strike, cm apart | **FAIL** | 0.59 | <= 0.5 |
| F1 | feet | heel first: toes up at heel strike, degrees (L, R) | PASS | 15.1, 14.0 | 10 to 30 |
| F2 | feet | pushes off the ball: heel raised on the last planted sample, degrees (L, R) | PASS | 40.8, 38.7 | >= 25 |
| F3 | feet | toes point slightly out when flat, degrees (L, R) | PASS | 8.0, 8.0 | 0 to 15 |
| F4 | feet | step width: heel to heel across, % of height | PASS | 7.4% (12.8 cm) | 3 to 9 |
| F5 | feet | planted foot does not slide, cm (L, R) | PASS | 0.00, 0.00 | <= 0.5 |
| F6 | feet | never under the floor: lowest planted point, cm | PASS | -0.00 | >= -0.3 |
| V1 | pelvis, chest, head, shoulders | shake in position: what is left above the 4th harmonic (3.4 Hz), RMS cm | PASS | pelvis 0.08, chest 0.08, head 0.08, shoulderL 0.08, shoulderR 0.08 | each <= 0.15 |
| V2 | pelvis, chest, head, shoulders | shake in rotation: same residue, RMS degrees | PASS | hipYaw 0.04, hipRoll 0.07, shoulderYaw 0.02, shoulderRoll 0.03, headYaw 0.00, headPitch 0.02, headRoll 0.01, chestPitch 0.03 | each <= 0.5 |
| V3 | head, pelvis, shoulders | direction changes per cycle (a bob has 4, a sway or a turn has 2; more is wobble) | PASS | headUp 4, pelvisUp 4, headSide 2, headYaw 2, headPitch 2, headRoll 2, shoulderYaw 2 | up 4, side and shoulder turn 2, head rotation 4 |
| V4 | whole body | only a few things move: head travel per cycle against the quieter hand | **FAIL** | 0.55 (travel per cycle, % of height: head 13, chest 13, pelvis 14, shoulderL 13, handL 24, handR 23, footL 73, footR 75) | <= 0.4 |
| T1 | timing | held on 2s: drawings per step (L step, R step), frames per step | INFO | 7, 7 drawings; 14, 14 frames; 1.17 s a cycle | anime ref 308866: on threes, about 8 a step |
| T2 | timing | the contact drawing shows a straight front leg: knee on the first planted drawing, degrees (L, R) | **FAIL** | 24.2, 20.7 | 0 to 10 |
| T3 | timing | even spacing: biggest / smallest forward gap between drawings | PASS | 1.00 (8.5 to 8.5 cm) | <= 1.6 |
| V5 | whole body | held drawing stays on its ground spot while the camera moves on ones: slip inside a hold, px | PASS | 0.00 | <= 0.5 |
| V6 | whole body | a held drawing is held on screen (camera on the drawings): move of the figure in the frame inside a hold, px a frame; and the saw it makes, px peak to peak | PASS | 0.0 px a frame; saw 9.2 (RMS 1.94) | <= 1 px a frame |
| R-fringe | hair fringe | clump swing against the head, peak to peak, degrees (smallest to biggest of 9) | **FAIL** | 2.5 to 4.5 | 0.5 to 4 |
| R-top | hair top | clump swing against the head, peak to peak, degrees (smallest to biggest of 5) | **FAIL** | 15.4 to 18.3 | 1 to 6 |
| R-side | hair side | clump swing against the head, peak to peak, degrees (smallest to biggest of 10) | **FAIL** | 7.7 to 18.4 | 1.5 to 8 |
| R-back | hair back | clump swing against the head, peak to peak, degrees (smallest to biggest of 6) | **FAIL** | 5.2 to 17.3 | 1.5 to 8 |
| R5 | hair | fringe moves less than side and back clumps (mean degrees) | PASS | fringe 3.2, side and back 13.8 | fringe < side and back |
| R6 | hair | hair answers the head late: drawings behind the head bob (mean over moving clumps) | PASS | 1.0 | 1 to 2 |
| K1 | tee hem | hem lags the hips: lift of the hem bone, cm peak to peak (approximate: bone scale times hem distance) | **FAIL** | 4.6 (scale 0.840 to 1.160, side shift 1.3 cm) | 0.5 to 3 |
| K2 | tee hem | hem is late: drawings behind the hip move | PASS | 1 (correlation -1.00) | 1 to 2 |
| K3 | tee sleeves | sleeve lags the arm: sleeve bone against the shoulder, degrees peak to peak (L, R) | **FAIL** | 0.0, 0.0 | 2 to 12 |
| K4 | shorts hem | shorts leg against the thigh, degrees peak to peak (L, R). Bone only: the cloth mesh is not read | INFO | 0.3, 0.3 | rulebook: hem trails the thigh a little |
| K5 | tee body, folds | cloth surface buzz and fold flicker | NOT MEASURED | needs pixels, not bones (see tools/cloth-buzz.py) |  |
| S1 | flip-flops | sole hangs off the heel after push off, is back on the foot at the strike and when flat: lag asked for by the walk table, 0 to 1: widest / at strike / flat (L; R) | PASS | 1.00 / 0.00 / 0.04; 1.00 / 0.00 / 0.03 | widest >= 0.5, others <= 0.15 |
| S2 | flip-flops | widest gap, % of cycle after toe off (L, R) | INFO | 4, 4 | rulebook: at or just after toe off, shut by mid swing |
| S3 | flip-flops | how the sole mesh shows that lag on screen | NOT MEASURED | mesh bend, needs pixels |  |

## Summary

| Walk | Pass | Fail | Not measured | Failed rules |
|---|---|---|---|---|
| proud | 43 | 16 | 2 | P5 P10 C2 C3 A4 A7 L2 V3 V4 V6 R-fringe R-top R-side R-back K1 K3 |
| proudheld | 44 | 15 | 2 | P5 P10 C2 C3 A4 A7 L2 V3 V4 R-fringe R-top R-side R-back K1 K3 |
| old | 46 | 13 | 2 | P5 A3 L1 L7 V4 T2 V6 R-fringe R-top R-side R-back K1 K3 |
| clean | 46 | 13 | 2 | P5 A3 L1 L7 V4 T2 V6 R-fringe R-top R-side R-back K1 K3 |
| cleanheld | 47 | 12 | 2 | P5 A3 L1 L7 V4 T2 R-fringe R-top R-side R-back K1 K3 |
