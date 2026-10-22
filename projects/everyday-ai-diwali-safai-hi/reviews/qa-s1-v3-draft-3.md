# QA: s1-v3-draft-3.mp4 (scene 1 v3, 16.10 s)

Reviewer: independent QA (reel-qa skill), 2026-10-22, full pass. Frame n = (n-1)/30 s. Working frames:
/private/tmp/claude-501/qa5/ (dis.png = frames 115 to 138, pop.png = frames 122 to 125, sheet1.png, sheet2.png).

## 1. Verdict: FAIL (the screen transition only)

0 critical, 1 major (with a scripted flash fail inside it), 3 minor. Everything outside 3.93 to 4.20 passes.

## 2. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 3.93 to 4.20 (frames 119 to 127) | MAJOR | Transition | Three steps in the last few frames instead of one smooth move. (a) 3.93 to 4.07: the screen grows as a flat card OFF the drawn phone, which stays small; the red phone edge and the parcel peek out at its left (pop.png 1 and 2). (b) 4.07 to 4.10 (frame 123 to 124): a jump of about 1.6x scale in one frame, no easing; "Amma" clips at both edges for 2 frames (the builder's flag: yes, it reads as a pop, not a push). (c) 4.13 to 4.17 (frame 125 to 126): mean luma 50.6 to 20.6 in one frame; **flicker_scan reports 1 flash frame at 4.167 s** (gate is 0) | One continuous eased scale 3.85 to 4.17 with the drawn image AND the screen scaling together (camera scale, not a card), so the phone body leaves the frame by itself. Cap the end so "Amma" stays inside x 60 to 1020 (the name about 900 px wide at most). Fade the text, ring and buttons over 4 frames (4.13 to 4.27) so no frame-to-frame luma step exceeds about 12, hold plain dark 1 frame, dissolve dark into Nani 4.27 to 4.47. Rerun flicker_scan: 0 |
| 2 | 4.37 to 5.90 | minor | Rhythm | Pull-back then push now with only a short hold; smooth, background stable | Accept |
| 3 | whole | minor | Loudness | -18.1 LUFS I, TP -3.1 (target about -14 / -1); audio identical to drafts 1 and 2 | Raise on the reel bus |
| 4 | 0.00 to 1.50 | minor | Safe zone | Phone edge near the 60 px margin; 1x parcel bottom under y 1500 | Accept |

## 3. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 10.10 to 11.28 | "Kaam mein hogi..." | Nani p4, flap on speech | MATCH |
| 11.28 to 11.79 | (pause) | mouth closed, blink | MATCH |
| 11.79 to 13.50 | "diye toh mil gaye honge." | flap on speech, closed after | MATCH |

## SFX

Audio identical to draft 2: buzzes 0.00 / 1.20 / 2.45 on the glow, ringback 3.95 and 6.95, click 8.00, bed-only quiet
8.05 to 10.10, wet clay press 14.25 on the hard pose cut (frame 429, 14.27: 1 frame), hard stop 16.10.

## Scripted results

- 1080x1920, 30 fps, 483 frames, H.264, AAC 48 kHz, 16.10 s.
- blackdetect none; freezedetect none; silencedetect none.
- **flicker_scan: 1 flash frame (4.167 s, 61 to 35)**; dropout_scan 0.
- ebur128 -18.1 LUFS I, TP -3.1.

## What is good (keep)

- Only one call screen now, and nothing of the UI lies over Nani: the dark-into-Nani dissolve 4.20 to 4.37 is clean.
- The p5 press is a clean single-frame pose cut on the sound; no ghost fingers.
- The hook, Mummy's irritation, the phone size, the parcel, Nani's smile fading to sadness, the lip flap, the 2.1 s
  quiet and "2025" all hold.
