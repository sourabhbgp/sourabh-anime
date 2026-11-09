# Scene 4 old, polished: O1 and J1 (2026-11-09)

**Files**
- `render/s4-old-polish-O1.mp4`: Scene 4 only, 1486 frames (49.53 s), 1080x1920, 30 fps, H.264 crf 16, audio `audio-s4-old/scene4-mix.wav` (AAC 256k).
- `render/s1s2s4-old-J1.mp4`: `render/s1s2-polish-P6.mp4` (1263 frames) + O1 picture, audio `audio-s4-old/joined-S1S2S4.wav`. Scene 4 starts at film 42.1.
- Encoded like P6 (rgb24 to yuv420p, untagged), so the P6 to S4 join does not shift colour. Join frame: 31.8 dB against P6's last frame (same drawing, same crop).

**Scripts** (`build/s4redo/`, run with `.venv-parler/bin/python`)
- `e6port.py`: make_hf_e6.py's Scene 4 as a numpy/PIL compositor, in e6 time te. Checked against film-FINAL3 at 12 frames across every shot: 29 to 33 dB (encode and resampling), same drawings, states and crops.
- `up4.py`: Real-ESRGAN animevideov3 x2 of M-medium, S13a and N4-PEAK-dry and of their patches. A patch is upscaled laid on its plate (crop of the composite, 24 px margin), then cut back with its alpha x2, so the room does not shimmer when a patch toggles. Also the two K-05bF plates.
- `cx_prep.py`, `cx/jobs.json`, `cx_patch.py`, `cx_pick_fix.py`: the Codex in-place edits (inputs in `cx/in-*.png`, outputs `cx/out-*.png`, masks `cx/mask-*.png`). Each is Real-ESRGAN x2, registered on the old state outside the moving region, colour-matched on the mask ring and pasted with ONE fixed feathered mask per move.
- `make_s4old.py`: the renderer. Poses run on te(u) from `audio-s4-old/timing.json`; cameras and cuts run on u (new Scene 4 seconds, film = 42.1 + u).

## Shot table (old = film-FINAL3, new = film J1)

| Shot | Old film | New film | What changed |
|---|---|---|---|
| Pre-roll | none | 42.10 to 42.83 | timing.json's 22 frames: P6's last frame (K-05bF z 1.04, .45/.50) pushes on slightly and starts to go to night (same drawing, to 35 %), then goes dark (to 95 %). Native-to-x2 plate handover inside it. |
| S01 night wide | 45.67 to 47.94 | 42.83 to 45.10 | Kept (timing.json: pre-roll + S01 = the 3.0 s time-pass, MED at u 3.0). Rises from 95 % dark as before; FINAL3's 0.5 s jump cut (e6 24..39) is now one even 1.22x clock, no pop. Ends on the old close where her head sits on MED's; short dip (to 75 %) into MED instead of the 8 frame dissolve. The brief's 2.2 s K-05bF dissolve did not fit the 0.73 s the audio gave it. |
| MED to bowl | 47.94 to 49.57 | 45.10 to 46.73 | Same opening medium (whole room), eased push. |
| S03a bowl, S03b glass | 49.57 to 52.57 | 46.73 to 49.73 | Clean cuts in and out (were 2 and 8 frame dissolves). Old eased pushes. |
| MED hurt | 52.57 to 54.47 | 49.73 to 51.63 | Camera moved to her face under the glass insert: face about 41 % of width, lamp and pillow in frame. |
| MED presses | 54.47 to 59.17 | 51.63 to 56.33 | Cut to a medium that holds face and button. head4 to head5 now changes on that cut (was a 6 frame crossfade of two faces). Each press and release has a Codex in-between (3 frames), no more 2-frame double hands. Clicks unmoved. |
| S07 socket | 59.17 to 61.97 | 56.33 to 59.13 | Clean cuts (were 2 and 12 frame dissolves; the out showed the socket over her face). Old tilt. |
| MED understands, strain | 61.97 to 66.57 | 59.13 to 63.73 | Back on her face (41 %) under the socket insert. Cut on the fist move (turn89 start) to a medium with face and fist, push in to face about 37 %. Codex half-fist in-between (4 frames) replaces the 6 frame fade. |
| S10 feet | 66.57 to 68.37 | 63.73 to 65.53 | Unchanged but eased. |
| S11 call | 68.37 to 72.04 | 65.53 to 69.20 | Clean cut in (was 8 frame dissolve). Closer: face about 37 to 40 %, dark door kept at right. Mouth flap unchanged. |
| S12 pick | 72.04 to 73.74 | 69.20 to 70.90 | Clean cut in (was 12 frames). New: the hand comes in open (Codex drawing) and lands on the pick at the foley (u 27.60). The lift drawing was refused by Codex's safety filter (pill, "self-harm"), so the pick then holds as before. |
| S13 swallow | 73.74 to 76.64 | 70.90 to 73.80 | Cut in. Hand leaves the lips in two Codex drawings (was a 3-frame fade, the hand vanished). Camera closes to face 40 %. Swallow head moves unchanged. |
| S14 peak | 76.64 to 90.89 | 73.80 to 89.18 | Dip with the swap at the bottom (was a 3-frame face-over-face dissolve). Plate and patches x2. Push 1.31 to 1.46 of the plate (face 31 to 41 %, room: headboard, curtain, pillow). Holds 1.13 s at timing.json's insertion (poses frozen, camera keeps moving). New take's mouths keyed to its own frames (below). The smile is gone: at old 88.74 (new 87.03) a wet blink, then the Codex stopped face (heavy lids, mouth closed, tear line kept) to the end. |
| S15 end | 90.89 to 93.33 | 89.18 to 91.63 | Dip with the swap at the bottom (was a 24-frame dissolve inside the dip). Old push. |

## Peak mouths (new take, `media/voice/s4/v3-fix2/peak-slower.wav`, starts u 33.685)
- The four cries are the old spans (the take is identical there).
- Stutters b.. b.. b.. at take 3.87, 4.43, 5.00 s: press 1 frame, half 2 to 4 frames, then closed.
- "Be" at take 5.70: press, ee 9 frames, half. The held cry 6.67 to 8.10: press, ee, half at its dip.
- "..ta" at take 8.70: ta 8 frames, half 4. Closed in every pause.
- The blink-wet that sat at the insertion point was moved 0.2 s earlier, so the hold never freezes on shut eyes.

## Codex (7 images used, 1 refused twice; weekly limit 94 %)
press5-mid, press6-mid, fist-mid, pick-a, lips-1, lips-2, peak-stop. pick-b refused by the safety filter.

## Checks done
- Every press, release, fist, pick and lips frame looked at in strips at about half size: one hand at every frame.
- pick-a: first mask left the old pinching fingers (two hands); fixed with a skin-aware mask (`cx_pick_fix.py`).
- Stop face: wet blink at u 44.93, then the stopped face. Reads exhausted, no smile.
- Every camera key is asserted inside its plate at every frame (no clamp).

## Media and method notes
- Heavy media, keep out of git: `build/s4redo/up4/`, `build/s4redo/cx/` (in, out, esr, masks), `build/s4redo/O1-video.mp4`.
- The 1.13 s hold freezes the poses only; the camera push and the new take's mouths (stutter 1 falls inside it) keep moving.

## Open
- Nobody has watched it in real time. QA (reel-qa) not run.
- The pick holds still for about 1.2 s after landing (no lift drawing: Codex refused).
- Peak framing is closer than E5 (lamp no longer in frame): the brief's 40 % face rule. Easy to widen in `PK_CAM`.

# O2 and J2 (QA fixes, review/qa-s1s2s4-old-J1.md)
- `render/s4-old-polish-O2.mp4` (1486 frames, same audio) and `render/s1s2s4-old-J2.mp4` = P7 (1263 frames) + O2, 91.63 s, audio `joined-S1S2S4.wav`. P7 to O2 join checked frame by frame: same frame, no jump.
- QA 1: the 14 frame MED glimpse between bowl and glass is dropped (bowl to te 5.68, glass from te 5.68; one cut instead of three). Chosen over a frozen glimpse: fewer cuts in a quiet beat.
- QA 2: the night wide's close on her now runs u 1.2 to 3.0 (film 43.3 to 45.1), smootherstep in log zoom, same start and end crops (`s01_cam`).
- QA 4: feet a to b swap 2 frames in and out (was 5 and 8).
- QA 5: peak opens at w 360 (face about 36 %), push to 320 unchanged.
- Not done: QA 8 is Scene 2 (P7, not this script); QA 6 and 9 are not one-line changes.

# T1 (taste review, review/taste-s1s2s4-old-J1.md; J2 and O2 untouched)
- `render/s1s2s4-T1.mp4`: 2557 frames, 85.23 s video / 85.25 s audio (`audio-t1/T1-audio.wav`). Edit list `build/s4redo/T1-EDL.md`.
- Scripts: `build/s1redo/make_s1p_t1.py` (copy of make_s1p.py, P7 untouched: plug insert J2 30.40 to 31.40, K-plug-a then K-plug-b at 30.90, x2 plates in s1-polish/up2, hard cuts) -> `build/s1redo/T1-s12-video.mp4`; `build/s4redo/up4_t1.py` (cry plate); `build/s4redo/make_s4t1.py` (cold open, Scene 4 on the T1 clock, the join).
- Cold open 0 to 2.5: old press 1 (MED, head5, Codex in-betweens), click at 0.80 and release at 1.20 on T1-timing.json's sounds, then the camera moves to her face (about 40 %) while she holds; 2.5 to 2.7 black.
- Scene 4: EDL cuts a to f removed from the pose clock; every camera re-keyed on the T1 clock (no jumps at d1 and e, which have no picture cut). The time-pass goes dark and the old wide rises out of black, mid-push, into MED. Socket 1.5 s with the tilt re-timed. Wet blink into the stopped face right after the take ends (before cut e).
- The cry: N4-PEAK-room (head pixels identical to N4-PEAK-dry: 0 difference on the head). No PK_GAIN on this plate, so the k- patches and the stop face are divided back by it, and every patch is limited to the head (the old patches and the Codex face carried the old pillow at their edges). Tear tiers get a warm specular line on the lamp side and a soft glow. Push from face 35 % to 50 % (w 371 to 260 scene px).
- Audio seams sit up to 0.3 s off the picture cuts (T1-timing.json `used`); same lengths, so everything else maps exactly.
- Checked frame by frame: the cold-open press (one hand), the black, the plug insert in and out, every T1 cut, the cry start (dip), cut e (blink into the stopped face), the end. Not watched in real time; not QA'd.
