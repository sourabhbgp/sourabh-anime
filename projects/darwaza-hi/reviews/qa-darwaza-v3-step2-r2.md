# QA: darwaza-v3-step2.mp4, polish round 2 (joined 23 Nov 19:1x)

Joined by `anim/V3/join_step2.py` from seg-H, seg-S3 (builder, round 2), seg-S1, seg-S2 (round 1), seg-E1, seg-E2,
seg-E3 (builder3, round 2, 19:07 to 19:11); no step 1 fallback. The round 1 film is kept as
`darwaza-v3-step2-r1.mp4`. Sheets: `anim/V3/step2/_qa3/` (cuts_*, sheet_*, lip_*, r2_items.jpg, seam*.png).

## 1. Verdict: PASS (0 critical, 0 major, 2 minor)

## 2. Round 2 items (from qa-darwaza-final.md)

| QA # | Time | Result |
|---|---|---|
| 1, 2 | 113.0 to 113.7 | Fixed. E3-02 is pushed down onto her hands on the sweater (no face in frame), then dissolves into E3-03, whose face now has the cracked lens, the crooked frame and the black eye. No face-over-face frame. The shawl is off her in E3-03 (intended: it is on the sweater). |
| 3, 4 | 69.29 to 72.69 | Fixed. Door ajar (nobody visible) to shut: the box slides in during the scrape 69.69 to 70.59, the door shuts on the latch 70.89, the streetlight strip narrows with it, then a slow push on the box into S3-B1. freezedetect no longer reports this shot. |
| 5 | 100.33 | Fixed. A clean hard time cut of the whole picture (she is never faded or popped inside a dissolve). |
| 7 | 117.9 to 118.4 | Improved, not gone: see issue 1. |
| 8 | 2.93 to 3.15 | Fixed. The glasses keep falling (8, 20, 36 px on the last three frames) into the cut. |
| 9 | 95.6 to 97.6 | E1-04 push to about 1.04 (builder3): reads as a slow move. |

## 3. Issues

| # | Time | Severity | What is wrong | Fix |
|---|---|---|---|---|
| 1 | 118.2 to 118.6 | minor | E3 zoom, b to c handover: a hard rectangular step under the table (the b layer's lower edge, y about 1860 to 1900, x about 430 to 940) for about 0.4 s; inside the caption band | builder3: feather the b layer's bottom edge further (or extend its matte's fade into the table shadow) |
| 2 | 100.33 to 102.10 | minor | E2-02 after the hard time cut is a still 1.8 s picture (freezedetect) | optional: the motes or a 1.02 push (builder3) |

Also still reported by freezedetect and designed (konte holds): the floor 83.03 to 86.87 and 88.57 to 91.03.

## 4. Scripted
1080x1920, 30 fps, 3760 frames; -14.1 LUFS; the v3b mix sample-aligned (0 offset at 0.5, 70.0, 119.8 s); black only
123.83 to 125.30 (bell 8); flicker_scan 0 flash frames; dropout_scan 0 suspect frames; every cut clean (cuts_0..4).
