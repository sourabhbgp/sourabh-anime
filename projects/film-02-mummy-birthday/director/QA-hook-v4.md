# QA: film 02 hook v4 (taste + tech), 2026-11-14

Render `video/cuts/hook-v3/out/hook-v4.mp4` vs the posted hook 0 to 13.9 s, HOOK-PLAN-v3, NEXT-SESSION, STAGE-SHEET.
Shots: K1 0-65, K2 66-119, K3 120-165, K4 166-201, K5 202-261, K6 262-309 (clock 298-309), K7 310-333. Frame N = N/24 s.
Stepped frame by frame: K1 mouth and stir 0-65, K2 66-119, K3 140-165, K4 166-201, K5 201-214, clock 298-309,
rewind every 2 to 4 frames 262-297; every frame measured by frame-difference; contact sheet every 6th frame.

**Verdict: FAIL. 6.0 / 10. Does not beat the posted hook yet** (wins K2, loses the slip, fall and clang).

## 1. Technical

| Check | Result |
|---|---|
| Format | 1920x1080, 24 fps, H.264, AAC 48 kHz stereo. PASS |
| Length | **FAIL**: final has 331 video frames (13.79 s), audio 13.90 s, silent build 334. `-shortest` + `-c:v copy` dropped K7's last 3 frames: the S1 handoff at 13.90 has no picture |
| Black / flash / dropout | 0 / 0 / 0 (`flicker_scan`, `dropout_scan`). PASS |
| Freeze | 202-217 near frozen (212-216 identical). Plan said steam and flame keep moving. Minor |
| Loudness | -12.0 LUFS, -1.8 dBTP (posted -12.4). Fine for YouTube |
| Silence | 4.99 to 7.33 s and 13.1 to 13.4 s digital silence, same in the posted audio (locked) |
| **Lip-flap source** | **FAIL (bug)**: `audio_rms` in `build_hook.py` reads the 24-bit wav (`sampwidth 3`) as int16, so the K1 mouth schedule comes from scrambled numbers, not her voice. Proof: voice is at -11 dB on frame 0 but the mouth is closed at 0; the voice pauses 11-15 (-69 to -75 dB). Read with `sampwidth` (or decode via ffmpeg to float) and rebuild K1 |

Sync to the locked events (per-frame audio measured): call 0.0, voice from frame 0, mouth late (above). Shout 2.51 =
frame 60: stir stops at 60, ladle lifts 62-65 MATCH; face drain from 70 (0.4 s, natural). **Swell 6.21: no sound in
this mix** (digital silence 4.99 to 7.33); the release key at 149 sits in silence. The first sound after the shout is a
faint rise from about 170 (7.08 s, -78 to -42 dB) to the clang. Clang 8.41 = cut to K5 at 202 MATCH in time, impact not
readable (see 4). Rewind 10.91 = 262 MATCH. Ticks (about 13.2 to 13.5) on the calendar, hall clock off screen, as
posted. S1 13.90: no picture (3 frames lost).

## 2. Cuts and joins

1. **K1 to K2 (65/66), on-axis cut-in. Smooth.** Same face angle, open smile, same light.
2. **K2 to K3 (119/120), ARCH close to SIDE hip. Acceptable**; the arm drop is implied.
3. **K3 to K4 (165/166): NOT smooth. Major.** K3 ends with the ladle hanging still in the air below her open hand
   (152-165), a drop frozen mid-air (162-165); K4 then shows only feet and drops for 12 frames (166-177) before the
   ladle enters at 178. The fall pauses, then restarts higher up.
4. **K4 to K5 (201/202), cut on the clang: NOT smooth. Major.** Close (ladle 300 px) to wide (about 90 px): the hit
   cannot be seen; the puddle is already full size on the contact frame 202; grade jumps saturated orange to dim brown.
5. **K5 to K6 (261/262), rewind from the same frame. Smooth.** Shot flashes at 274, 277, 281, 286 (3 to 5 frames
   each) match the posted rewind.
6. **Rewind to clock (297/298): NOT a whip. Major.** 298-300 cross-blend K1 with a non-directional box-blurred
   clock: a double exposure (a soft clock disc over her body at 298).
7. **Clock to calendar (309/310), hard cut. OK**, but the clock lands on **7:00**, not 7:30 (12.5 h + 30 min back
   from 8:00 pm = 7:00).

## 3. Motion and hands

1. **K3 ladle ghosts and floats.** 150-151 two ladles overlaid (release-cell dissolve); 160 a translucent extra
   ladle; 152-158 it hangs detached below the fingertips; 162-165 it hovers frozen. Nothing falls in K3.
2. **K4 ladle looks pasted.** The bowl is see-through at every frame 178-201 (cabinet and tiles show through, a
   ghost of old milk inside: alpha from a difference mask). The drops are part of the same rigid sprite: they rotate
   with it and trail sideways and BELOW the bowl (196-201), leading the fall.
3. **K5 floor ladle** 202-214: same glassy bowl, handle reads detached at 202, the 16 px bounce is invisible.
4. **K2 dissolves = double features.** 71-72 two mouths; 84 doubled brow, two bindis; 93-94 doubled brows, bindi,
   lids, mouth; 102 doubled lids; 112, 115 half-transparent lids. Six dissolves, 2 to 3 ghost frames each.
5. **K2 orphan smile crease** 73-119: a curved mark stays on her cheek where the smile corner was; on the hurt face
   it reads as a mole (his H1 note).
6. **K1 stir on fours, steam pops**: cells change every 4 frames, no in-betweens; the steam is inside the stir
   cells, so it jumps between 6 drawings (0-59). The blink at 39-40 reads right.
7. **K6 clock spin aliases**: 13 h in 12 frames is up to about 1.8 minute-hand turns per frame; hands land at random
   angles (300 about 6:55, 304 12:35), no backward whirl is visible.
8. **Stop-start camera**: every push eases in and out, speed is zero at every cut (65/67, 119/121, 165, 203, 261).
9. K7: the heart covers "19"; "Mummy" overlaps heart and cell line. No part-warps found in any shot.
10. **Hands**: K1 right hand on the ladle at the pot, grip plausible; K3 120-149 right hand hanging, back of the
    hand to camera, four fingers seen, thumb hidden on the far side of the handle (she faces frame right, so thumb
    forward is right), handle between the fingertips: PASS until the release; K4/K5 feet five toes each: PASS.

## 4. Emotion vs the posted hook

| Beat | Posted (5.9M) | v4 | Better |
|---|---|---|---|
| Call 0-2.75 | Wide through the doorway, vertical so she is big, stirring, calling toward camera | Warm ARCH wide, face about 5% of frame; **eyes far off to frame right and UP** (the open floor and ceiling corner), not just past the lens where the arch and he are; closed-lip side smile at frame 0 reads coy | Posted |
| Shout, drain 2.75-5.0 | Quick startled face, small | Medium close, smile freezes, drains, eyes drop away, brows lift, one blink: best beat of the hook | **v4** (once ghost-free) |
| Slip 5.0-7.0 | Close on the hand at the pot, spoon slides out of loosening fingers | Fingers open, ladle floats and hovers | Posted |
| Fall, clang 7.0-8.9 | Feet angle: spoon falls in, hits beside her feet, milk splashes, one angle | Glassy ladle falls, clang lands on a wide where the ladle is tiny, puddle pre-spread | Posted |
| Still hurt 8.9-10.9 | Back view, head bowed | Side wide, push to her bowed head, reads more; frozen first 0.7 s; K5's face and build are older and realistic vs the K1/K2 anime face | Even |
| Rewind, morning | "<<" rewind, white flash, calendar | Rewind fine; ghost whip; unreadable spin, wrong time; calendar heart | Even |

## 5. Score

**6.0 / 10.** Strong: warm night kitchen, set continuity on the locked plan, K2 arc, timing of every cut, rewind look.
Weak: eyeline, the slip and fall (the action the hook points at), ghost dissolves, pasted ladle, lip-flap bug.
Not better than posted today; fixes 1 to 6 should reach about 8 since K2 already beats the posted face.

## 6. Ranked fix list

1. **Slip, fall, impact retime (one plan, replaces K3 to K5 boundaries).** All in slow motion at one speed:
   | New shot | Frames | What |
   |---|---|---|
   | K3 hip | 120-168 | grip loosens 120-145; handle slides through the fingers, last contact at 149; ladle hangs on the fingertips 149-158 swinging slightly, drips falling; from 158 it drops clear and exits the frame bottom by 168, accelerating; last frame empty hand |
   | K4 feet | 169-214 | ladle in frame from 169 (enters the top at K3's exit speed, no empty frames), slow-motion fall riding the faint rise from 170; contact at 202 on the clang, one bounce, milk splash spreading from zero (2 to 3 drawings) 202-214 |
   | K5 wide | 215-261 | settled ladle and the SAME puddle as K4's last frame; steam and flame moving from 215; push from 220 |
   Redraw the K3 release as 8 to 10 whole hand+ladle drawings swapped on ones (no dissolves). K4 ladle: a real alpha
   (cut from a clean drawing on flat colour, opaque bowl and milk), drops as separate particles falling behind it.
2. **Eyeline K1 0-65 and K2 66-89**: per the ledger, "eyes just past the camera": the son's door is behind the ARCH
   camera, slightly to its right (his door is south of the arch on the same hall wall), so a gaze just right of the
   lens, level, not up and not toward the open floor. Fresh session from `mummy-face-D2` + ARCH-clean-a, age 38 to 40,
   open warm calling mouth; no closed-lip side smile on frame 0.
3. **Lip flap**: fix `audio_rms` (24-bit read), rebuild K1 mouths from the real envelope; mouth open on frame 0.
4. **K2 dissolves 70-119**: hard swaps on held drawings (2 frames) or 1 to 2 drawn in-between cells per change; the
   blink as lid cells swapped, never alpha; paint out the orphan smile crease on 73-119.
5. **One face model**: K5 is the approved main frame, so K1/K2 move to K5's face and build (older, less big-eyed),
   features only; grade K5 to K4's warmth or ease it over 12 frames.
6. **Clock 298-309**: real whip (directional blur out of K1, cut, directional blur into the clock, no cross blend);
   minute hand at most about 25 degrees a frame, or 2 to 3 visible backward turns; land on **7:30** (`total = 12.5 * 60`).
7. **Mux**: final with `-t 13.9167`, no `-shortest` on stream copy; verify 334 frames.
8. **Camera flow**: carry speed across cuts (ease-out only where a hold is wanted, as K5 before the rewind).
9. **K1 stir 0-59**: in-betweens to twos (12 drawings a loop); steam on its own loop layer.
10. **K7 310-333**: "Mummy" under the heart inside the cell, heart beside "19", both readable at phone size.
11. **Brief note**: the "swell 6.21" event is not in `film-audio-v5.wav`; confirm with sound whether one is wanted.
