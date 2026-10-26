# QA: hook-test-v6.mp4 (2026-10-26)

Independent QA (reel-qa skill). Render `out/hook-test-v6.mp4`, spec `hook-test/HOOK-TEST.md`, sound rules
`hook-test/SOUND-PLAN.md`, clock `hook-test/cues.json` (9.30 s, 279 frames). Frame N = N/30 s, 0-based. All 279 frames
were dumped and measured; every strike, every dark hold (also at 8x gain), every cut, the burst, the rush, the black,
the rewind and the card were looked at. Audio: mono mix of the MP4's AAC, phone band 250 Hz to 8 kHz (4th-order
Butterworth), 200 ms RMS windows with a 25 ms hop, plus per-frame and 20 ms envelopes; ebur128 for loudness.

## 1. Verdict: FAIL (0 critical, 1 continuity break, 1 major, 5 minor)

The creator's lightning rule now holds everywhere: every dark frame is that position's own dark plate with her faintly
in it, the place changes only on a flash, and it never cuts to an empty room (the G2 dark frame is fixed). All seven
v5 issues are fixed or reduced. It fails on one new thing: at the head burst (f117 to f118) her HANDS jump back up and
shrink, then grow again over 3 frames: a visible pump on the scariest beat, exactly the "bounce" the brief rules out.

## 2. v5 issues, re-checked

| v5 # | what | v6 | evidence |
|---|---|---|---|
| 1 critical | G2 dark frame was an empty field | **FIXED** | f92 to f100 at 8x: her spread pose on the ceiling, same place as the lit f83; image std 1.7 (was 0.09) |
| 2 major | E3 dark cut to empty G1 dark with no flash | **FIXED** | `g1 = push_end`: f66 is E3 dark (her at the bed, in the post), f67 is the G1 strike. The change of place is on the flash frame |
| 3 minor | thunder crack in the dark before strike 3 | **reduced, still there (see issue 3)** | nothing loud just before s3 now; but s2's thunder keeps cracking 0.2 s into the dark |
| 4 minor | `np.roll` shake wrapped edge pixels | **FIXED** | edge columns/rows 0 to 4 on f19 to f21, f40/41, f83/84, f101/102, f177/178 are smooth (no strip) |
| 5 minor | doc values stale | **mostly fixed (see issue 5)** | timeline and measured line match; one stale sentence left |
| 6 minor | frame 0 near-black | **FIXED** | f0 is strike 1 lit: her in the doorway (mean luma 52), a real preview frame |
| 7 minor | F4 nostrils "sculpted" | unchanged (optional) | f177 to f182 |

## 3. Lightning rule, strike by strike (8x gain on every dark frame)

| strike | lit (flicker) | dark hold | the dark hold at 8x | verdict |
|---|---|---|---|---|
| s1 far, E1 | f0 to f6 (2 pulses) | f7 to f18 | her in the doorway, same position as f0 | PASS |
| s2 mid, E2 + shake | f19 to f27 (3 pulses) | f28 to f39 | her halfway, bent, same as f19 | PASS |
| s3 close, E3, blinding | f40 to f49 (1 + 2 aftershocks) | f50 to f66 (through the push) | her at the bed, faint face and bangles, riding into the post image | PASS |
| g1 empty ceiling | f67 to f73 | f74 to f82 | empty ceiling, window light (the designed false scare) | PASS (see note) |
| g2 her spread | f83 to f91 | f92 to f100 | **her spread on the ceiling, faint; no hole** | PASS (fixed) |
| g3 above camera, blinding | f101 to f110 | f111 to f113 | her inverted above the lens, faint | PASS |
| F2 | f114 on | | image drops to 15% (she has left it) | PASS |

Note on g1: it is the one place the viewer sees an empty place (lit, then dark). It happens ON a flash and is the
spec's written false scare, so it does not break the rule as built; flagging only so Sourabh knows that is the one
"empty" beat. F2 to F4 show her lit with no flash: she is out of the picture by then, outside the lightning rule.

Shake frames f19, f40, f83, f101 (+ F2 at f114 to f116): overscan crop, no wrapped edges.

## 4. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 3.90 to 4.03 s (f117 to f121) | **major + continuity break** | burst / hands | At the head cut the hands RETRACT, then grow again. Measured fingertip bottom (right hand): f114 1319, f115 1436, f116 1505, f117 **1510**, f118 **1365**, f119 1576, f120 1673, f121 1686. The hands jump up 145 px and shrink by about 40% on f118, then shoot down 320 px over 3 frames. Cause: `render_hook.py` restarts the burst scale `m = 0.45 + 0.55*ease_out(...)` for the F3 drawing, and F3 contains the hands too, so the hands re-burst from small. It reads as the whole figure pumping (a bounce), not "the head comes out after the hands". Frames: scratch `handcut.png` (f116, f117, f118, f119, f121 side by side). | Never let the hands go backward. In `compose_hook`, for F3 start the scale at the value where F3's hands sit at (or beyond) F2's final hands, not at 0.45: compute `m0` so F3's fingertip y at `m0` equals F2's at m=1 (about 0.9 by these numbers), and ease from `m0` to 1 over the 4 frames. If that leaves the head burst too small, re-anchor F2 so its full-scale hands match F3's full-scale hands (same size and spread) and burst F3 only from that match. Check: fingertip y never decreases from f114 to f125. |
| 2 | 1.43 s vs 5.88 s | major | sound level | The close thunder (s3) is only **3.9 dB** under the hit in the phone band (thunder -10.6, hit -6.7; laugh 1 -11.2 is 4.5 under). SOUND-PLAN rule: loudest thunder at least 6 dB under the hit. Momentary loudness: s3 region -9.9 LUFS, hit -7.1. The opening thunder nearly matches the scare, so the hit lands less hard than designed. "Beta" -14.7 gives the hit **+8.0 dB**, right on the 8 dB floor (builder measured +8.4). | In `mix_hook.py` bring s3's thunder4 down 2.5 to 3 dB (keep the AMB_LIFT on rain and room), or limit only the thunder bus, so s3 sits 6 dB or more under the hit; re-measure Beta margin (keep 8 dB or more). Do not raise the hit further into the limiter. |
| 3 | 0.93 to 1.14 s (f28 to f34) | minor | sound sync | s2's thunder keeps cracking after its flash pattern has ended: 20 ms peaks at 0.97, 0.99, 1.07 and 1.13 s, as loud as the strike's own crack (RMS -10 to -13 dB phone band) while the picture is the dark hold. Physically plausible (crackle), but HOOK-TEST says its second crack is faded "before it can play with no flash"; it is not. | Fade thunder3's tail from about 0.90 s to 1.00 s (dB-linear to -20 dB), or extend MID by two aftershock frames at 0.97 and 1.13 s. |
| 4 | 4.0 to 5.77 s (f121 to f172) | minor | safe zone | During the 6% push the header avatar reaches x 19 and the three dots x 1076: both inside the 60 px side margin by the end of the push. Icons only, nothing to read. | Optional: anchor the push slightly lower or end it at 5%. |
| 5 | doc | minor | doc | HOOK-TEST "Sound" paragraph still says "the hit is about 10 dB over the loudest whisper word and about 10 dB over the loudest thunder"; measured (also in its own line above) it is +8.0 to +8.4 and +3.9 to +4.3. | Replace that sentence with the measured values, or fix the mix (issue 2) and then state them. |
| 6 | 5.90 to 6.07 s (f177 to f182) | minor | taste | F4 unchanged: the notched, rim-lit nostrils and the bright catchlights lean "sculpted cartoon" at full size. 6 frames. | Optional, only if F4 is touched. |
| 7 | 8.07 s (f242) | minor | picture | The rewind ends on strike 1's lit frame (flicker_scan flash at 8.067 s, luma 33 to 59), then hard-cuts to the card. A bright pop right before "3 din pehle..." | Optional: end the rewind source at `src_t` 1/30 s (the 0.2 pulse) or dim the last rewind frame. |

## 5. Cuts, holds, motion

- E3 to post push f49 to f66: the room recedes into the post in its dark plate with her faint; the header and rows ride in
  on the image's edges. Clean.
- G1 lands lit at f67 (the bright landing frame the taste review asked for). Clean.
- F2 f114: hands burst in a 4-frame ease-out (fingertips 1319, 1436, 1505, 1510: no overshoot). The image drops to
  near-black on the same frame. Good.
- F3 f118: the head bursts in 4 frames (monotonic, no overshoot) but the hands reset (issue 1).
- F3 hold f121 to f172 (1.7 s): 6% push on her eyes, motion every frame. "Beta..." over it, mouth still (spec).
- Rush f173 to f176, accelerating zoom on F3; F4 cuts in at f177 with no panel edge in frame, 2 frames of shake, held to
  f182, black at f183 (RGB 3 to 4 with grain). Clean.
- Black f183 to f212 (1.0 s). Rewind f213 to f242 (VHS bars, chroma split, reversed strikes at f234/235, f238, f242).
  Card f243 to f278 (1.2 s).

## 6. Hands, mattes, safe zones (full size)

- Hands f116 (F2) and f125 (F3): five digits each, palms out, thumbs toward the centre (body face-down above the
  lens, as in G3). Bangles solid. Fingers break over the action row and caption; layering right.
- Mattes: no hard edge at the attached sleeves (clipped by the image top), hair strands show the dark through them, no
  ghost of the old pose at F2 or F3.
- Safe zones: header y 294 to 354 (below 230) through the push; caption ends y 1455 at the end of the push (above 1500);
  bookmark x 881 to 912 at rest. F3 hands under y 1500: spec exception. Side margin: issue 4.
- Card "3 din pehle...": white bold sans, centred, Latin, no em-dash, 1.2 s, readable.

## 7. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 4.20 to 5.07 s | "Beta..." (whisper) | F3 her inverted face, held, still mouth (spec choice) | MATCH |

## 8. Sound

SFX on picture (phone band, per frame):

| cue | picture frame | audio | verdict |
|---|---|---|---|
| thunder s1 | f0 lit | rises f1, crack f2 to f3 | within 2 frames, PASS |
| thunder s2 | f19 | onset f20, crack 0.69 s (f20/21) | PASS |
| thunder s3 | f40 | onset 1.35 s (f40), crack f41 | PASS |
| post g1 | f67 | f68 | PASS |
| post g2 | f83 | f84 to f85 | PASS |
| post g3 | f101 | f102 | PASS |
| F2 / F3 | f114 / f118 | nothing new (spec) | PASS |
| rain + bed hard cut | 5.07 s (f152) | -49.5 phone from f152 | PASS |
| **hit_rush** | **f177, first F4 frame** | f176 -44.4, **f177 -5.1** | **on the frame, PASS** |
| hit tail | black f183 | laugh carries from f182; no hit tail into the black | PASS |

Levels (200 ms RMS max, phone band):

| event | level | under the hit |
|---|---|---|
| hit | -6.7 | |
| s3 thunder (loudest before the hit) | -10.6 | 3.9 dB (issue 2) |
| laugh 1 (black) | -11.2 | 4.5 |
| s2 thunder | -13.7 | 7.0 |
| "Beta" | -14.7 | 8.0 |
| laugh 2 (rewind) | -16.4 | 9.7 |
| s1 thunder | -18.6 | |
| post thunders g1 / g2 / g3 | -23.2 / -21.5 / -19.0 | |
| laugh 3 (card) | -24.6 | 17.9 |
| gap before the hit (5.10 to 5.85 s) | -49.1 phone, -44.6 full | about 43 dB jump |

- The hit is the loudest event in the phone band and lands on F4. Laughs step down 5.2 dB then 8.2 dB; the last fades to
  the floor (-47.6 at f278), never digital silence.
- "Beta" clear and dry, no echo. No sweeps, tones, whoosh or loops heard or measured. One hit only. No music.
- ebur128: -14.9 LUFS integrated, LRA 7.1 LU, true peak -1.4 dBTP. silencedetect (-45 dB, 1 s): nothing.

## 9. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 9.300 s, 279 frames = cues.json. PASS.
- blackdetect (pix_th 0.10): 0.23 to 0.63, 0.93 to 1.33, 1.67 to 2.23, 2.47 to 2.77, 3.07 to 3.37 (the designed dark
  holds, her in them), 6.1 to 7.1 (the black), 8.1 to 9.27 (the card ground). All designed.
- freezedetect: none.
- flicker_scan: 5 flash frames (0.033, 0.667, 0.70, 3.367, 8.067 s): lightning pulses and the rewind's last frame
  (issue 7).
- dropout_scan: 18 suspects (1 to 3, 21, 44, 45, 47, 67, 68, 83 to 85, 101, 104, 105, 234, 235, 238): all lightning
  flicker or rewind strike frames, checked.
- safe_zone_sheet: clean except the spec's F3 hand exception and issue 4.

## 10. Good, keep it

- The lightning rule is right in every dark frame: same place, same pose, faint at 1x, clearly her at 8x. Frame 0 is now
  the lit doorway: a real preview and an instant hook.
- The change of place always rides a flash (E3 into the post, then the G1 strike).
- The hit lands on the very first F4 frame out of a dead gap, and its tail never reaches the black.
- F2 and F3 bursts are clean ease-outs with no overshoot; only the F2 to F3 hand reset is wrong.
- Loudness now -14.9 LUFS without crushing the gap; laughs step down cleanly.
