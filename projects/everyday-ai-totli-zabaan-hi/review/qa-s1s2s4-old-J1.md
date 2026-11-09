# QA: render/s1s2s4-old-J1.mp4 (Scenes 1+2 0 to 42.1, old Scene 4 polished 42.1 to 91.63)

Reviewer: independent QA (reel-qa skill), 2026-11-09. Build read: `build/s4redo/make_s4old.py`, notes
`render/S4-OLD-POLISH-NOTES.md`, `audio-s4-old/timing.json`. Frames: scratchpad `qa-oj1/` (all 2749 frames at 540 px in
`all/`, sheets `sheets/a.jpg b.jpg c.jpg` (S4 at 2 fps), strips `x42.jpg` (join), `x44.jpg`, `x47.jpg`, `press.jpg`,
`fist.jpg`, `feet.jpg`, `call.jpg`, `pick.jpg`, `lips.jpg`, `lips2.jpg`, `pkm.jpg` (peak mouths), `pk.png`, `end.jpg`,
`sheets/s2e.jpg d1-d3.jpg` (S2 re-check)).

## 1. Verdict: PASS (with 1 major to fix before Sourabh's final)

No critical, 1 major, 8 minor. No continuity break, no MISMATCH. Every J1 (new Scene 4) blocker type is gone here:
no ghost doubles in Scene 4 (all shot changes are clean cuts or dips through dark), no clamped-crop bumps (camera speed
is smooth in every shot), the join is clean, the tablet reaches her lips, no smile at the end.

## 2. Issues (film time; S4 local u = film - 42.1)

| # | Film time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 47.77-48.27 | major | abrupt cut, micro-shot | Between the bowl insert and the glass insert a 14-frame MED glimpse (`shot(U(5.43), U(5.93), f_med)`) shows the MED camera mid-push at full speed (frame diff about 11/frame, the fastest move in the scene). Three hard cuts in 1.5 s plus a whip: reads as a jolt in a quiet beat. `sheets/x47.jpg`, f1435-f1448. | Either drop the glimpse (bowl to U(5.68), glass from U(5.68)), or keep her look but freeze the camera in it: split MED_CAM[0] to `(U(4.40),455,830,860), (U(5.43),cx,cy,w), (U(5.93),same), (U(7.40),255,770,460)` with cx,cy,w = the current value at U(5.43), so the glimpse is still and the push runs only under the inserts. |
| 2 | 44.0-44.9 | minor | camera | Night wide push from the whole room to her is about 1.8x in 0.9 s (eased, but a fast zoom in a silent night beat). | Spread it: map `s01_te` non-linearly so the push part of `E.wide_in` starts at about 43.3 (once the dip has lifted) and ends at 45.0. |
| 3 | 42.1-43.8 | minor | time-pass (judged) | Day wide 0.4 s, tint toward night, 0.23 s near-black (blackdetect 42.77-43.00), night wide rises. It reads as "fade out, later that night": acceptable. Props change across it: day tray sits on the bed with no bowl; night is an over-bed table on legs with the bowl and dal (also noted in J1 QA). Reads as time passed. | None needed. If the audio ever allows, let the day frame hold 0.3 s longer before it darkens. |
| 4 | 64.50-64.80 | minor | ghost | I10-feet-a to feet-b 8-frame crossfade shows two foot bumps under the blanket for a few frames. | `FEET_B` fade 8 frames to 2 (or a straight swap). |
| 5 | 74.0-79.3 | minor | framing | Peak cries open with her face about 30 % of the frame width (head with hair about 46 %); reaches about 37 to 41 % only by 87-89. The brief asks 40 to 50 % on emotional beats. | `PK_CAM` first key w 420 to 360 (keeps headboard and pillow; end key 320 unchanged). |
| 6 | 69.40-70.90 | minor | life (known) | After the pinch lands the pick holds still about 1.2 s (no lift drawing, Codex refused). | Accept, or cut to S13 at 70.4 if the audio allows. |
| 7 | 73.8 and 89.2 | minor | continuity (accepted old) | Peak plate is a different room look from MED/S13 (lilac bedding, curtain wall, nightstand with remote; end wide is a third look). Dips through dark hide it; it is the approved old Scene 4. | None; note for Sourabh. |
| 8 | 19.00, 30.00, 33.00 | minor | ghost (S2 re-check) | 3-4 frame dissolves between different shots leave 2-3 frames of double image (phone POV over the room wide; button close over the door wide; door wide over the tray). Earbud swaps 19.77/20.40 are clean now. | Hard cuts (XF 0) at these three, as in Scene 4. |
| 9 | whole | minor | loudness | Integrated -16.7 LUFS, sample peak -1.2 dBFS, LRA 7.7. | Normalise to -14 at the final master. |

## 3. Say-see (Scene 4)

| Film time | Sound | On screen | Verdict |
|---|---|---|---|
| 45.43 | her breath | MED, face | MATCH |
| 50.33 | dry breath | MED hurt, face about 41 % | MATCH |
| 66.13-66.47 | "Be.." | call shot, mouth open 66.13-66.40, closed after | MATCH |
| 67.40-67.73 | "be.." | open 67.40-67.53, closes 0.1 s before the sound ends | MATCH |
| 71.70 / 72.38 / 72.62 | swallow, click, swallow | hand leaves lips 71.57-71.63 (two drawings), eyes shut, head moves | MATCH |
| 74.0-74.6 | small sobs | peak, tears start | MATCH |
| 75.9-78.4 | cries 1-4 | peak cry mouths | MATCH |
| 79.3-80.4 | 1.13 s hold (bed only), stutter 1 at 79.67 | poses held, camera moves, slight mouth part 79.67 | MATCH |
| 80.2, 80.8 | stutters 2, 3 | short parts | MATCH |
| 81.47 | "Be" | open 81.53-81.87 | MATCH |
| 82.47-83.8 | held cry | open | MATCH |
| 84.54 | "...ta" | ta mouth 84.54-84.74 | MATCH |
| 85.1-89 | take ends, exhausted breath out 87.58 | wet blink, stopped face: lids heavy, mouth closed, tear line, NO smile (`pk.png`) | MATCH |
| 89.3-91.6 | room | end wide: awake, alone, looking at the door | MATCH |

## SFX

| Cue | Audio | Visual | Offset |
|---|---|---|---|
| press 1 | 52.33 | finger on button 52.3-52.4 | ok |
| release 1 | 52.73 | hand lifts by 52.8 | ok |
| press 2 | 54.63 | on button 54.6 | ok |
| release 2 | 55.38 | lifting 55.4 | ok |
| heel push | 64.23 | feet b swap 64.5 | ok (inside 0.3 s) |
| hand to bowl | 69.40 | open hand in, pinch at 69.4 | ok |
| swallow | 71.70 | hand down, swallow | ok |

## Scripted results

- ffprobe: h264 1080x1920 30 fps, AAC 48 kHz stereo, 91.633 s. PASS.
- blackdetect d=0.2: only 42.77-43.00 (the designed time-pass dip). freezedetect 1.5 s: none.
- flicker_scan 0 flash frames; dropout_scan 0 suspects (2749 frames). PASS.
- ebur128 -16.7 LUFS, peak -1.2. silencedetect -45 dB/1 s: none.
- check_framing.py fails only on the old HyperFrames html (s1s3.html), which this python-built render does not use: n/a.
- No text, no em-dashes, nothing private.

## 4. Good (keep it)

- Continuity holds in every S4 shot: glass empty (top-down insert reads clearly), tablet in the bowl until the pick,
  bowl empty and strip with one popped blister in the end wide, pill box never on the tray, plug out on the floor,
  right arm curled at the chest throughout, only the left hand acts (presses, fist, pick, lips), one hand at every press
  and lips frame at full size.
- Join at 42.1: no fade, same frame and crop, then a clean day-to-night dip.
- Every former dissolve is now a cut or a dip; no frame holds two shots.
- Call lip flap and peak mouths are tight; tears only from the peak; the stopped face has no smile.
