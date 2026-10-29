# QA verify: out/full-v4-less.mp4 + out/full-v4-more.mp4 (rebuild after qa-full-v4-A/B/C), 2026-10-29

Independent check of every item marked Fixed in `qa-full-v4-fixes.md`. Frames are 0-based at 30 fps. Evidence:
`/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime-reel07/40dec059-aa61-42fb-a612-6b5149915ef7/scratchpad/qaV/`
(`a1_sheet.jpg` frames 1196-1235, `a1_contrast.jpg` veil frames at 1x and contrast-stretched, `a3_mouth3x.jpg`,
`c1_mouth3x.jpg`, `c1_face.jpg`, `c3_card.jpg`, `c3_follow.jpg`, `f/NNNN.jpg` = frame NNNN).

## Verdict: PASS, with one Fixed item not fully landed: FOLLOW's pop still dips to y 1510 for 3 frames (minor #2). Every other Fixed item landed. 0 critical, 0 major, 2 minor, 3 nitpick (all new and small, listed below).

## Per item

| Item | Result | Evidence |
|---|---|---|
| A1 S3->S4 through a warm veil (1205-1229) | **PASS** | Veil rises 1205-1210 (mean luma 92 -> 203), holds 1211-1223 (203, std 3), clears 1224-1229 (-> 76). At 1x no face is legible over Beta: under the veil both images sit at about 10% and only show if contrast-stretched (`a1_contrast.jpg`). By 1224, when the portrait reads, Beta is gone (a faint chair ghost only when stretched). flicker_scan: 0 hits in the whole file, none here. S4's tilt is already moving as the veil clears (per-frame motion 11), so no stall. See minor #1 for the ramp shape. |
| A2 pushes ease to rest | **PASS** | S3 push: per-frame motion 1.2 -> 4.6 (1160-1179) -> 1.28 at 1204 (grain floor 0.9). S4 push: 2.7 -> 8.9 (1335) -> 1.4 at 1354. No one-frame stop on either. (1307 = the approved band swap.) |
| A3 S5 held-breath mouth patch (from 1559) | **PASS** | Lip-surround mean R/G/B 80.1/73.4/68.3 (1558) -> 80.9/74.3/68.8 (1559), 81.1-81.7 through 1680 (within 2 levels; it was +11 before). Chin and cheek unchanged. At 3x with brightness x2.2 no lighter oval and no seam (`a3_mouth3x.jpg`). |
| A4 morning flute audible, ducked under voices only | **PASS** | Music stem rebuilt from `audio_music_v4.py` (pre +0.9 dB) and confirmed against the delivered `out/full-audio-v4-less.wav`: base + stem predicts the file to -54 to -74 dB residual (48-sample limiter latency) where the flute is exposed, so the figures are the file's. In S2's pauses the flute sits at or above the room: 23.0-23.5 -31/-29 vs scene -33; 28.0 -35 vs -33; 30.5 -29 vs -28; 32.0 -26 vs -29; 33.5 -24 vs -36; S3 37.0-38.5 -27 to -30 vs -29/-30. Under lines -38/-39 vs speech -13/-14. M5a 128.5-135 and M5b 140-153: same pattern (e.g. 144.5 -27 over the -56 room gap, -46/-61 only under Nani's loud words). |
| B1 no tick at 45.167 | **PASS** | Max sample step 45.15-45.20 = 0.0024 (was a 0.0132 jump); the bridge returns at -41/-44 dB, same as the S4 bed before it (no +12 dB jump). Nitpick #4: a 30 ms hole (-56/-77/-63 dB at 45.15-45.18) between the dying bed and the bridge's fade-in. |
| B2 call music ends on the phone drop | **PASS** | M3 fades out 84.48-84.50 (at -39 dB); the drop thud rises 84.52-84.56 (peak -12 dBFS at 84.56). The stop is 20-40 ms before the thud, under -40 dB room, masked. Nitpick #5. |
| B3 slams / hit vs Mummy's line | **PASS** | Hit 112.0: momentary -7.4 LUFS, loudest in S5-S8, 50 ms peak -1.2 dBFS. Mummy's line now M -10.5 (was -8.4), short-term -15.1, peak -4.1. Slams: short-term -12.8 (above Mummy by 2.3 LU), peak -3.3/-3.8 (above Mummy); momentary -11.0, still 0.5 LU under Mummy's momentary. The phone bell (M -8.2, S -11.2 at 73.1-73.3) is louder than the slams; not in the fix scope, noted for Sourabh. |
| C1 CTA close-up lips (from 4356) | **PASS** | At 2.5x brightness and 3x zoom no lips read in 4356/4400/4450/4500/4560/4591: the area under the nose is a soft dark shadow continuous with the hair shadow, no blob edge, no seam (`c1_mouth3x.jpg`, `c1_face.jpg`). |
| C3/C4 pills | **SHARE PASS, FOLLOW minor FAIL** | Rest: SHARE y 1146-1254 (about 40 px clear of the card's bottom edge, `c3_card.jpg`), COMMENT 1280-1374, FOLLOW 1390-1484. FOLLOW's entry overshoot reaches y **1510 / 1507 / 1504 on 4495-4497** (pill body, fading in), 4-10 px into the caption zone for 0.1 s; 4498 on is above 1500. See minor #2. |
| C3/C4 pops on their words | **PASS** | First frames: SHARE 4396 (146.53, word 146.42, +0.11 s), COMMENT 4433 (147.77, word 147.68, +0.09 s), FOLLOW 4495 (149.83, word 149.74, +0.09 s). All inside 0.25 s. |
| C7 no digital zero except 94.99-97.13 | **PASS** | Exact zero samples only in 95.00-97.10 (101696 samples, the designed beat). 112.80-113.25 now -64 to -70 dB room tone (was about -110). 144.3-145.4: -20 to -29 dB. Nitpick #3: two short sub -80 dB dips (not zero). |

## New issues

| # | Frames (time) | Severity | What | Exact fix |
|---|---|---|---|---|
| 1 | 1205-1210 and 1224-1229 (40.17-40.37, 40.80-41.00) | minor | The veil ramps are linear, 6 frames each: mean luma climbs +20 per frame from a dead start (92 -> 203 in 0.2 s) and drops the same way. Not a flash by the scanner and readable as a light bloom, but the start corner at 1205 is abrupt for a calm morning beat. | In the S3->S4 transition, use a smoothstep (3u^2-2u^3) for the veil opacity and stretch each ramp to 9-10 frames (shorten the 13-frame hold to keep the length). |
| 2 | 4495-4497 (149.83-149.90) | minor | FOLLOW's pop overshoot puts the pill's bottom at y 1510/1507/1504 (rule: above 1500 incl. the pop). | In `render_cta_v4.py` set FOLLOW's PILL_Y 1415 (from 1425), or start its slide 12 px higher; check max yellow y <= 1498 on 4495-4500. |
| 3 | 65.12-65.24 and 113.29-113.38 | nitpick | Two short dips below -80 dBFS (min -95 and -99, no exact zeros), 0.09-0.12 s. 113.30 is the gap between the new -66 dB room tone's 80 ms fade-out and S9's fade-in. Inaudible on a phone. | Optional: extend the 112.75-113.30 room tone to 113.40 so it overlaps S9's fade-in. |
| 4 | 45.15-45.18 | nitpick | 30 ms bed hole (-77 dB) between S4's dying crickets and the bridge's 60 ms fade-in. | Optional: start the bridge fade-in 40 ms earlier (45.13) so it overlaps. |
| 5 | 84.48-84.52 | nitpick | M3 stops 20-40 ms before the thud's onset. | Optional: end M3 at 84.54 so the thud covers the stop. |

## Scripted results (both files)

- Picture scans ran on LESS; MORE's picture is identical (framemd5 equal at 30, 90 and 140 s).
- QA left no files in the project (git status unchanged apart from this report).

- ffprobe: H.264 1080x1920 30/1, 4592 frames, 153.0667 s; AAC 48 kHz stereo 153.067 s. Audio and video match.
- blackdetect (d 0.2, pix_th 0.10): 45.67-46.03, 56.43-59.90, 66.20-67.47, 100.97-101.20, 108.07-109.53,
  110.80-111.63, 112.67-113.23, 126.77-127.50, 142.70-143.00: the same designed dark beats as the previous build.
- freezedetect (n 0.003, d 1.5): none.
- flicker_scan: 4592 frames, 0 flash frames.
- dropout_scan: 15 suspects, the identical list to the previous build (108-111 lightning, 2713-2760 slam shakes,
  3429-3430/3496-3497/3567-3568 S9 flicker): known false hits.
- ebur128: LESS I -14.4 LUFS, true peak -1.1 dBTP; MORE I -14.7 LUFS, true peak -1.1 dBTP. Both within target.
- silencedetect (-45 dB, 1 s): 8.52-10.18, 94.98-97.41, 112.71-113.94 (the last is now low room tone, not zero).

## Do not break

The veil hides the face-over-face completely at 1x; both pushes now settle; the S5 mouth grade matches; the CTA lips
are gone into shadow naturally; the flute finally sits in the gaps.
