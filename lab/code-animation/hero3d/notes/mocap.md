# Motion capture (mocap agent, 2026-11-04)

Two parts. Part A is done and rendered: ready-made CMU motion on the hero (Sourabh's priority change, natural motion from any
licensed source). Part B is the phone video pipeline: parked half built, see the end.

Results: `shots/mocap-smooth.mp4`, `shots/mocap-twos.mp4` (1080x1920, 24 fps, 18.5 s). Live: `http://127.0.0.1:5181/?view=mocap`
(play, pause, scrubber, beat buttons wave point thumb chin talk shrug, on twos link). Review strips: `shots/mocap-final-all.png`,
`shots/mocap-final-hands.png`.

## Sources and licences
All motion is from the CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu, in the BVH conversion by Bruce Hahne, downloaded
from the mirror github.com/sfd158/cmu-mocap (`tools/mocap/fetch-cmu.mjs`, files in `data/cmu/`, gitignored by `data/.gitignore`).
- Licence, CMU's home page as read 2026-11-04 (http://mocap.cs.cmu.edu/, its https certificate failed from here): "This dataset of motions is free
  for all uses." and "This data is free for use in research projects. You may include this data in commercially-sold products, but you may not
  resell this data directly, even in converted form. If you publish results obtained using this data, we would appreciate it if you would send the
  citation to your published paper to jkh+mocap@cs.cmu.edu, and also would add this text to your acknowledgments section: The data used in this
  project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217."
- What that means here: rendered videos and reels are fine, also monetized. The motion data must never be sold or given out as a pack, and
  `assembled.json` counts as converted form: keep it in the private repo. Hahne's conversion README adds no restrictions of its own. Keep the credit line in this file; a
  credit in a video description is a courtesy, not a condition for a reel.
- Quaternius Universal Animation Library (CC0): looked at, not used. Hand-keyed rather than captured, and the free Standard zip goes
  through itch.io. Worth a look only if CMU lacks a move. Excluded sets (Bandai Namco, LAFAN1, BEAT, Mixamo, SMPL data) not touched.

| Beat | Clip | Source time | Index text | Notes |
|---|---|---|---|---|
| idle | 18_08 | 1 to 9.5 s, there and back over the clip | conversation, subject A | a man listening; the base layer |
| wave | 111_37 | 0 to 2.35 s, right arm | Wave | subject 111 is listed as a pregnant woman; arm only used |
| point | 80_14 | 12.15 to 14.2 s, mirrored to left arm | teaching | finger pose is ours |
| thumb | 80_14 | 6.85 to 8.6 s, right arm | teaching | thumb roll is solved, elbow opened 0.4 rad: see below |
| chin | 74_12 | 0.85 to 2.9 s, then drifts inside 2.2 to 2.9 s | thinker | elbow opened 0.3 rad to fit our head |
| talk | 19_08 | 3.6 to 5.7 s and 9.5 to 11.9 s | conversation, explain with hand gestures | subject B |
| shrug | 18_08 | 16.3 to 17.3 s | same conversation | the clips named Shrug (111_25, 113_16) barely move the arms |

The baked table `src/mocap/clips/assembled.json` holds joint numbers only. No third-party footage is in it.

## Files
- `tools/mocap/bvh.mjs`: BVH reader and FK. `retarget.mjs`: bone directions in chest space to `solvePose`. `timeline.mjs`: the performance
  (edit this to change beats). `assemble.mjs`: bakes it. `check-clip.mjs`, `check-step.mjs`, `check-view.mjs`: numbers and contract.
  `preview-sheet.mjs 0.5 19_08:3:8`: any clip or stretch on the real hero as a sheet. `survey.mjs/.py`: stick figures.
- `src/mocap/mocapClip.js`: table to pose, pure function of time. `?take=<name>` another table, `?anime=1&twos=1` the key pose option.
- `main.js`: one import, one VIEWS line, the isAnim test, the clip choice. Render: `CLIP=mocap node tools/render.mjs` (no change needed there).
- Rebuild: `node tools/mocap/fetch-cmu.mjs`, `node tools/mocap/assemble.mjs`, `node tools/mocap/check-clip.mjs`.
- Depends on the hands agent's code: `armRig.apply` input `{Fu, theta, twist, wrist, hand, swing}`, `solvePose`, `handsClip.BEAT_T` and
  `HANDS_CLIP.poseAt` (mouths, blinks: its talk stretch is laid over ours). If those change, rebake and recheck.

## How the retarget works
- Direction based, not rotation copying: bone directions in the performer's chest frame, our bone lengths. CMU axes match ours (x left, y up,
  z forward), so no rest pose mapping is needed. The right arm is mirrored into own-arm space, as armRig expects. Drives shoulder rotation only.
- Arms down: a per clip rotation takes the performer's lowest 1 s onto our rest upper arm. Forearm: the sideways part of the hanging forearm
  is taken off, fading out from 45 to 95 degrees of elbow. Without this the human carrying angle made a penguin stance.
- Elbow swivel: measured angle about the shoulder-wrist line against a fixed field (elbow down and back), trusted only with a bent arm. No
  history, so nothing drifts. Fails only for an arm straight behind him.
- Wrist: forearm roll from the hand bone's rotation (thumb bones have no length in this skeleton). Flex from the finger direction read in the forearm's frame, with its
  rest offset taken off (48 degrees on a hanging arm: marker placement, not motion), then gain 0.7, limit 28 degrees.
- Torso and head: elliptic cylinder and sphere, elbow, forearm, palm and fingertip points pushed out per source clip, then smoothed. Not re-solved after the blends (see Measured). Chest 0.55, head 0.6 strength, limits keep the
  head inside the fringe and nose range (yaw -23 to 28). Hips and legs not driven.
- Assembly: idle is the base layer, centred on its own average head and chest so he faces camera (the performer faced a partner); one there and back over the clip, so the loop closes; each move blends in per arm with a smootherstep. Timing inside moves is the performer's. Fingers are keyed per beat, 4 frames to change.

## Measured
- Before polish: fastest upper arm step 19.2 degrees per frame (about 460 per second), biggest step change 7.9. After: 17.7 and 6.4. The first cut had 43 per frame at f173: not a
  flip, a real arm whip in 80_14 at 6.6 s, so that segment now starts after it.
- Inside the torso volume (under 97% radius, volume has margin), after polish: 23 of 4440 samples, deepest 9%, frames 226 to 231, 288 to 292, 353, 354, 364, 365, 390 to 393, all in blends or at the
  palm. Before polish, looked at f228, 290, 339, 352, 364, 392 from the front and from a 3/4 camera: hands and arms stay on the tee surface, nothing visibly enters it. Inside the head volume: 0, fingertips included.
- Arm against arm is not checked: at f338 both hands meet high on the chest and the fingers overlap closely.
- Loop seam after polish: upper arm 0.2 degrees, elbow 0.2 degrees.
- `check-view.mjs`: 0 mismatches out of order in smooth, twos and anime; live controls, pause, beat buttons fine; hands view still loads; no page errors.

## Polish round (Sourabh 5/10: more fluid, vibrates too much)
`tools/mocap/check-jitter.mjs` measures each joint as the rig sees it. d2 = RMS second difference of the rotation vector (degrees per frame squared), hf = RMS above 5 Hz (degrees). Before / after:

| Bone | d2 | d2 worst | hf | hf on still frames | peak speed, deg per frame |
|---|---|---|---|---|---|
| spine and chest | 0.665 / 0.127 | 3.20 / 0.46 | 0.189 / 0.006 | 0.181 / 0.006 | 4.8 / 1.9 |
| neck | 0.303 / 0.137 | 1.78 / 0.71 | 0.080 / 0.014 | 0.077 / 0.014 | 1.9 / 1.8 |
| head | 0.915 / 0.417 | 4.04 / 1.78 | 0.241 / 0.042 | 0.208 / 0.033 | 6.1 / 4.5 |
| shoulder and upper arm L | 2.644 / 1.482 | 28.56 / 8.29 | 0.573 / 0.244 | 0.112 / 0.032 | 19.2 / 17.7 |
| shoulder and upper arm R | 2.761 / 1.566 | 34.19 / 7.86 | 0.671 / 0.273 | 0.183 / 0.098 | 17.6 / 16.5 |
| forearm L | 2.399 / 1.690 | 16.02 / 7.98 | 0.436 / 0.237 | 0.168 / 0.045 | 16.9 / 15.6 |
| forearm R | 3.687 / 2.561 | 17.05 / 12.06 | 0.836 / 0.548 | 0.377 / 0.285 | 19.2 / 18.9 |
| hand L | 0.999 / 0.565 | 5.05 / 4.48 | 0.175 / 0.075 | 0.102 / 0.028 | 9.0 / 8.2 |
| hand R | 1.983 / 1.100 | 9.92 / 7.38 | 0.451 / 0.225 | 0.183 / 0.085 | 11.6 / 8.1 |

Forearm R's remaining figures are the wave itself: the forearm rolls -9 to -36 degrees about 3.7 times a second (f38 to f58). Kept on purpose.

Causes found, in order of size:
1. My bug: the idle's turnaround at 10.25 s (the loop fix) sat where 18_08 starts lifting its arms, a palindrome flick at f222 (d2 34). Idle is back to 1 to 9.5 s, one there-and-back stretched over the clip.
2. CMU spine and head: velocity flipped nearly every frame (d2 about equal to the step), the buzz that drives the tee.
3. My bug: nearest-frame sampling repeated and skipped frames; the chin hold stepped at about 8 fps. Samples now interpolate.

Fix: zero-phase Butterworth (forward and backward, wrapped for the loop) on the final tables after all blends, quaternions filtered in hemisphere-aligned components. Spine 2 Hz, head 3.5 Hz. Shoulder, forearm and hand are speed aware (`adaptive`): low cutoff while still, high while moving, 2.2/6, 3/8, 2.5/6 Hz, crossing between 1.5 and 6 degrees per frame. Constants at the top of `assemble.mjs`.
Point now starts at 12.15 s of 80_14, after the wide swing. Chin fade 0.55 s, it arrived in 6 frames. Chest peak speed fell 4.8 to 1.9: he turns his chest less sharply, watch for a stiff chest.

## What came out natural, what did not
Natural: idle, shrug (the best one), talk, the thinker's supporting arm, chest and head follow.
OK: point (the swing before it was removed in the polish round), chin (hand under the chin; fit by hand, 0.3 rad).
Weakest:
1. Wave reads as a raised hand with small movement, not a clear wave, even with the calibrated wrist. Close to the frame edge too.
2. Thumbs-up is the least captured beat: no such clip exists. Start skips the whip, so the arm arrives by blend, and the roll and elbow are solved, not performed.
3. Talk at f336 to 340: hands come together high on the chest. It is the performer's gesture, but busy.
4. Fades into arms that are already moving (wave start) are blends, not capture.
5. Reviewed as strips and numbers, not by a person watching at speed. Feel of the timing is still Sourabh's to judge. The twos render was not viewed frame by frame; `anime=1` was only contract checked, never viewed.
6. Frame half width at this camera is about 0.41 m: any sideways arm extension leaves frame. Clips were picked for it.

## Part B: phone video pipeline (parked by the priority change)
Works: `sh tools/mocap/setup.sh` once, then `node tools/mocap/capture.mjs in.mov --work tools/mocap/work/take1 --debug 30`. ffmpeg makes a constant rate copy, one headless
Chrome runs PoseLandmarker heavy on the frame and HandLandmarker on a crop around each wrist, writes `raw.json`. Package `@mediapipe/tasks-vision` 1.1.1 (Apache-2.0, own
package.json, gitignored with models). BlazePose GHUM model card lists Apache 2.0 (seen in search results, the PDF was not opened); the card for the current hand landmarker file was not found, only the 2021 hand tracking card (also Apache 2.0).
Tested on 15 s of "Alphabets - Ghanaian Sign Language.webm" (Wikimedia Commons, Uprising Man, CC0), test input only, kept in the session scratchpad: GPU, 72 ms per frame with a 12 s
model warm-up included, pose in 450 of 450 frames, active hand 447, folded belly hand 143.
Not built: cleaning (gating, Butterworth, depth smoothing, jitter numbers), landmark to bone direction adapter, `--calib`, `--mirror`, the one command, recording advice from real results. `retarget.mjs` is the second half: it needs `tracks` of `{dU, dF, a, f}`, so the adapter is small.
Already known for later: read MediaPipe left and right from anatomy, never use its hand label (assignment here is by wrist); a chest-up frame hides the hips, so film chest to mid-thigh.
