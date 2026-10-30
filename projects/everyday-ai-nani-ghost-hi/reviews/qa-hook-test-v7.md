# QA: hook-test-v7.mp4 (2026-10-26)

Independent QA (reel-qa skill). Render `out/hook-test-v7.mp4`, spec `hook-test/HOOK-TEST.md` (v7), sound rules
`hook-test/SOUND-PLAN.md`, clock `hook-test/cues.json` (8.30 s, 249 frames). Frame N = N/30 s, 0-based. All 249 frames
dumped and measured (luma per frame, consecutive-frame diffs, UI extents, fingertip rows); every strike, every dark hold
at 8x gain, every cut, the burst, the rush, the black, the rewind and the card looked at. Audio: mono mix of the MP4's
AAC, phone band 250 Hz to 8 kHz (4th-order Butterworth), loudest 200 ms RMS window (25 ms hop), plus per-frame and
20 ms envelopes; the voice and the flick thunder were also measured from their source files at the mixer's gains to
confirm what the "Beta" window contains. ebur128 for loudness.

## 1. Verdict: PASS by the rubric, with 1 major to fix before Sourabh sees it (0 critical, 0 continuity breaks, 1 major, 4 minor)

All four v6 issues asked about are fixed as measured: the fingertips never move up from F2 to F3, the close thunder
is 6.7 dB under the hit and "Beta" 8.3 dB under it (phone band), s2's thunder no longer cracks in the dark, and the
header stays inside the 60 px margins at the end of the push. The lightning rule holds, and the push-back now runs on
lit frames. What is left: at the F2 to F3 cut (f102 to f103) the HANDS SHRINK by about 25 to 30% for a frame, then
grow back. The fingertips hold their row, so the builder's "fingertip never decreases" check passes, but the hand
size still pumps (smaller, then bigger) on the scariest beat. This is the v6 "bounce" problem in a smaller form.

## 2. v6 issues, re-checked

| v6 # | what | v7 | evidence |
|---|---|---|---|
| 1 major + continuity | hands retract and re-burst at the F2 to F3 cut | **Partly fixed: position yes, size no (issue 1)** | Right fingertip bottom f99 1325, f100 1442, f101 1511, f102 1517, f103 1519, f104 1622, f105 1675, f106 1695, f107 1699, then +1 px a frame to f142 1736. Left: 1428, 1435, 1503, 1509, 1514, 1616, 1669, 1689, 1693 ... 1730. Never decreases. But the hand drawn at f103 is much smaller than at f102 (see issue 1) |
| 2 major | close thunder only 3.9 dB under the hit | **FIXED** | s3 (1.06 to 1.73 s) -13.0 phone at 1.135 s, hit -6.3 at 4.90 s: **+6.7 dB**. s2 -13.5 (+7.2). "Beta" -14.6: **+8.3 dB**. Both rules met, margins thin (0.7 and 0.3 dB) |
| 3 minor | s2 thunder crackles in the dark | **FIXED** | s2 crack 0.54 s (20 ms RMS -9.5, peak -0.1); in the dark hold f20 to f31 the 20 ms envelope is -25 at 0.70 s, -29 at 0.80 s, -38 from 0.90 s, peaks at least 13 dB under the crack. No new crack. (s1 has a small bump right after its flash, issue 3) |
| 4 minor | header inside the 60 px side margin at the end of the push | **FIXED** | Header UI (luma over 40, y 250 to 390): f60 x 90 to 983, f120 x 81 to 992, **f142 x 68 to 1004** (inside 60 to 1020). The caption stays near y 1360; under y 1500 is only her hands (spec exception) |
| 5 minor | stale doc sentence | **FIXED** | HOOK-TEST "Sound" paragraph now states +8.2 and +6.8; my numbers +8.3 and +6.7 agree within 0.1 dB |
| 6 minor | F4 nostrils "sculpted" | unchanged (optional) | f147 to f152 |
| 7 minor | rewind ends on a lit pop before the card | **FIXED** | rewind lit frames f207 (luma 74) and f211 (55), then f212 is strike 1's dark plate (luma 12.2); flicker_scan no longer flags 8.07 s |

Note on the "Beta" number: the line window (3.33 to 4.20 s) also holds the soft flick thunder at 3.73 s. Measured
from the sources at the mixer's gains, the voice peaks at 3.76 s ("ta") about 15 dB over the flick thunder, so the
-14.6 is the voice, not the thunder. The rule is genuinely met.

## 3. Lightning rule, strike by strike (8x gain on every dark frame)

| strike | lit (flicker) | dark hold | dark hold at 8x | verdict |
|---|---|---|---|---|
| s1 far, E1 | f0 to f6 (2 pulses) | f7 to f10 | her in the doorway, same position | PASS |
| s2 mid, E2 + shake | f11 to f19 (3 pulses) | f20 to f31 | her halfway, bent, same position | PASS |
| s3 close, E3 | f32 (one bright pulse, 3.7% of pixels clipped, not blown), aftershocks f36, f39 | none: the afterglow holds while the room recedes | she stays lit at 16 to 32% through the push f34 to f51 | PASS |
| g1 empty ceiling | f52 to f58 | f59 to f67 | empty ceiling (the designed false scare) | PASS |
| g2 her spread | f68 to f76 | f77 to f85 | her spread on the ceiling, faint | PASS |
| g3 above camera | f86 to f95 | f96 to f98 | her inverted above the lens, faint | PASS |
| F2 / F3 | f99 on | | out of the picture, lit without a flash (spec, accepted in v6) | PASS |

Every change of place lands on a lit frame: f10 to f11, f31 to f32, f51 to f52 (E3 afterglow straight to the G1 strike),
f67 to f68, f85 to f86. No dark frame shows the empty room where she should be.

**Push-back on a lit frame: confirmed.** The close strike lands at f32; the zoom-out is visible from f36/f37 (the
header bar enters at f37) to f51, all in the held afterglow, her face and bangles readable at 1x. The E3 dark plate no
longer carries the push.

## 4. Issues

| # | timecode | severity | category | what is wrong | exact fix |
|---|---|---|---|---|---|
| 1 | 3.40 to 3.57 s (f102 to f107) | **major** | burst / hands | At the F2 to F3 cut the hands pop SMALLER, then grow. Right hand (full-size crop, scratch `handcut-v7.png`, f101 to f107): f102 bangle bottom about y 1010, palm about 330 px wide, wrist to fingertip about 510 px; **f103 bangle about y 1150, palm about 250 px, wrist to tip about 370 px** (about 27% smaller) with the fingertips on the same row (1517 to 1519); then f104 to f107 the hand grows back to about 400 px wrist to tip while sliding down to tip 1699. The bangles jump down 140 px in one frame. Fingertips never go up, so the v6 metric passes, but the eye sees the hands shrink and swell: a pump on the scariest beat. Cause: F3's own drawn hands are smaller than F2's even at F3's full scale (f107 still about 20% smaller than f102), so no start scale for F3 can match. | Match hand SIZE, not just the fingertip row: scale F2's whole layer so its final hands (f102) equal F3's hands at F3's first frame (same wrist-to-tip length, same palm width, same bangle row), or scale F3 up so its hands at f103 equal F2's f102 hands and grow the head from there. Check: at f102 vs f103 the bangle row moves under 20 px and the palm width changes under 5%; wrist-to-tip length never decreases from f99 to f142. |
| 2 | 1.73 to 3.30 s (f52 to f98) | minor | motion / spec | HOOK-TEST says "slow 5% push in the post until F2", but the post does not move: header y 324 to 354 and x 108 to 982 identical at f52, f60 and f98; the dark holds f59 to f67, f77 to f85 and f96 to f98 differ from frame to frame only by grain (blurred diff 0.38, same as the static card). The flashes carry the motion, so it does not read as a frozen frame, but the dark holds are dead still for 0.3 s each. | Either run the 5% push across f52 to f98 (the image and its rows together), or correct the doc. |
| 3 | 0.26 s (f7/f8) and 2.10 s (f63) | minor | sound sync | Two small thunder bumps land in dark frames: s1's second rumble at 0.26 s (20 ms RMS -19.8, 7 dB under its crack, one frame after the light goes) and the g1 thunder at 2.10 s (per frame -27.6 after -35.7, about 6 dB under g1's own peak) in the G1 dark hold. Far quieter than v6's s2 crackle; natural for thunder, but against "nothing cracks in the dark". | Optional: dB-linear fade of thunder1 from 0.22 s to -12 dB by 0.30 s, and of the g1 thunder2 from 1.95 s; or add a dim aftershock frame at 0.26 s and 2.10 s. |
| 4 | 3.43 to 4.77 s (f103 to f142) | minor | safe zone | F3 hands cover the action row and caption and reach y 1736 (spec exception). Also the bookmark is hidden under her right hand at the end of the push. Nothing to read lost but the caption's middle words. | None needed (spec exception); noted for the final reel. |
| 5 | 4.90 to 5.07 s (f147 to f152) | minor | taste | F4 unchanged: notched, rim-lit nostrils, bright catchlights read "sculpted" at full size (6 frames). | Optional, only if F4 is touched. |

Thin margins, not issues: hit over close thunder +6.7 (rule 6), over "Beta" +8.3 (rule 8). Any later change to the
mix (voice up, AMB_LIFT up, MASTER_PUSH up) will break one of them; re-measure after every mix change.

## 5. Cuts, holds, motion

- f0: strike 1 lit, her in the doorway (mean luma 52): a real preview frame.
- f32 to f51: close strike, aftershocks at f36 and f39, room recedes into the post in the afterglow; header and rows
  ride in on the image's edges. Clean.
- f52: hard cut on the G1 strike, the post lands lit. Clean.
- f99 to f102: hands burst in 4 frames (tips 1325, 1442, 1511, 1517: ease-out, no overshoot); image drops to near-black
  on f99. Good.
- f103 to f107: head bursts, hands keep moving down, hand size pops (issue 1).
- f103 to f142 (1.3 s): push on her eyes, header 324 to 299, motion every frame (blurred diff 0.44 over grain). Dim
  flicker f112 to f117 lights her and the empty post. "Beta..." over it, mouth still (spec).
- f143 to f146: accelerating rush, all UI sweeps off; f147 F4 cuts in with no panel edge, shake f147/f148, hold to f152.
- f153 to f182: near-black (luma 2.1) with grain, 1.0 s. f183 to f212: rewind (VHS bars, reversed strikes at f207 and
  f211), ending on strike 1's dark plate. f213 to f248: "3 din pehle..." card, 1.2 s.

## 6. Hands, mattes, safe zones (full size)

- F2 (f102) and F3 (f103, f120): five digits on each hand, palms out, thumbs toward the centre, the same in F2 and F3.
  Bangles solid, red kept. Hair strands show the dark through them; no ghost of the old pose at F2 or F3; sleeves fade
  cleanly at the image top.
- Header y 299 to 354, below 230, all the way. Header x 68 to 1004 at its widest (f142). Caption above y 1500. F3
  hands under y 1500: spec exception.
- Card "3 din pehle...": white bold sans, centred, Latin, no em-dash, 1.2 s, readable.

## 7. Say-see

| time | words | on screen | verdict |
|---|---|---|---|
| 3.48 to 4.10 s | "Beta..." (whisper; "Be" 3.48 to 3.65, "ta" 3.73 to 4.05) | F3 her inverted face, held, mouth still (spec choice) | MATCH |

## 8. Sound

SFX on picture (phone band, per frame):

| cue | picture frame | audio | verdict |
|---|---|---|---|
| thunder s1 | f0 | crack f2 (0.08 s) | within 2 frames, PASS |
| thunder s2 | f11 | crack f13 (0.42 s) | PASS |
| thunder s3 | f32 | crack f33/f34 (1.12 s) | PASS |
| post g1 | f52 | f53 | PASS |
| post g2 | f68 | f69 | PASS |
| post g3 | f86 | f87 | PASS |
| flick thunder | f112 | f112 to f113 (under the "ta") | PASS |
| F2 / F3 | f99 / f103 | nothing new (spec) | PASS |
| rain + bed hard cut | 4.20 s (f126) | -35.7 to -49.8 phone at f126 | PASS |
| **hit_rush** | **f147, first F4 frame** | f146 -49.4, **f147 -5.1** | **on the frame, PASS** |

Levels (loudest 200 ms RMS, phone band):

| event | level | under the hit |
|---|---|---|
| hit | -6.3 | |
| laugh 1 (black) | -11.1 | 4.8 |
| s3 close thunder | -13.0 | **6.7** |
| s2 thunder | -13.5 | 7.2 |
| "Beta" | -14.6 | **8.3** |
| laugh 2 (rewind) | -16.2 | 9.9 |
| s1 thunder | -18.5 | 12.2 |
| post g1 / g2 / g3 | -23.1 / -21.4 / -19.1 | |
| laugh 3 (card) | -24.4 | 18.1 |
| gap before the hit (4.25 to 4.77 s) | -48.5 phone, -44.4 full | about 42 dB jump |

- The hit is the loudest event in the phone band and lands on F4. No sweeps, tones, whoosh or loops heard or measured.
  One hit only, no music. Laughs step down; the end fades to -48 (f248), never digital silence.
- ebur128: **-15.2 LUFS** integrated, LRA 7.5 LU, true peak **-1.4 dBTP**. silencedetect (-45 dB, 1 s): nothing.

## 9. Scripted results

- ffprobe: 1080x1920, 30 fps, H.264, AAC 48 kHz stereo, 8.300 s, 249 frames = cues.json. PASS.
- blackdetect (pix_th 0.10): 0.67 to 1.07 (E2 dark, her in it), 1.97 to 2.27 (G1 dark), 2.57 to 2.87 (G2 dark),
  5.1 to 6.1 (the black), 7.1 to 8.27 (card ground). All designed.
- freezedetect: none.
- flicker_scan: 3 flash frames (0.033, 0.40, 0.433 s): lightning pulses. dropout_scan: 10 suspects (1, 2, 3, 11, 13, 53,
  68, 69, 70, 112): all lightning flicker, checked.

## 10. Good, keep it

- The lightning rule is right in every dark frame, and every change of place rides a flash.
- The push-back in the close strike's afterglow: she stays visible while the room becomes a post. Big improvement.
- The fingertips never retreat; the hit lands on the first F4 frame out of a 42 dB gap; the rewind no longer pops.
- Sound margins are now inside the plan's rules, with -15.2 LUFS and no crushed gap.
