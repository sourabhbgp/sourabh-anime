# QA: s1-v3-draft-4.mp4 (scene 1 v3, 16.10 s)

Reviewer: independent QA (reel-qa skill), 2026-10-22, full pass. Frame n = (n-1)/30 s. Working frames:
/private/tmp/claude-501/qa6/ (dis.png = frames 113 to 136, sheet1.png, sheet2.png).

## 1. Verdict: PASS

0 critical, 0 major, 4 minor.

## 2. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 5.43 to 5.90 (frames 164 to 178) | minor | Motion | Frame-to-frame difference 0.0 for about 0.5 s between the pull-back and the push: nothing moves (the planned neem leaf is not visible here) | Optional: let the 1.00 to 1.02 micro drift run through the hold, or bring the leaf in at 5.45 |
| 2 | 4.13 to 4.20 | minor | Transition | The dive steps luma 69 to 43 to 21 over two frames before the dark frame (4.20); smooth enough, flicker_scan 0, reads as a fast dive | Accept |
| 3 | whole | minor | Loudness | -18.1 LUFS I, TP -3.1 (target about -14 / -1); audio identical to drafts 1 to 3 | Raise on the reel bus |
| 4 | 0.00 to 1.50 | minor | Safe zone | Phone edge near the 60 px margin; 1x parcel bottom under y 1500 (meant to read only in the zoom) | Accept |

## The transition (3.85 to 4.45), frame by frame

Image and screen dive together as one wrapper (the phone body grows with its screen, no detached card), ease in, no
jump at 4.07 or anywhere (per-frame motion rises and falls smoothly 3.85 to 4.17). "Amma" stays whole until the text
is already fading; the edges clip only in the last 2 frames of the dive, when the text is dim: reads as going into the
screen, accepted. One plain dark frame at 4.20, then dark into Nani 4.20 to 4.45 with even luma steps (about +15 per
frame). No UI on Nani, no halo, no double exposure.

## 3. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 10.10 to 11.28 | "Kaam mein hogi..." | Nani p4, flap on speech | MATCH |
| 11.28 to 11.79 | (pause) | mouth closed, blink | MATCH |
| 11.79 to 13.50 | "diye toh mil gaye honge." | flap on speech, closed after | MATCH |

## SFX

Audio identical to drafts 2 and 3: buzzes 0.00 / 1.20 / 2.45 on the glow, ringback 3.95 (J-cut under the dive) and
6.95, click 8.00, bed-only quiet 8.05 to 10.10, wet clay press 14.25 on the pose cut (14.27, 1 frame), hard stop 16.10.

## Scripted results

- 1080x1920, 30 fps, 483 frames, H.264, AAC 48 kHz, 16.10 s.
- blackdetect none; freezedetect none; silencedetect none.
- flicker_scan 0 flash frames; dropout_scan 0.
- ebur128 -18.1 LUFS I, TP -3.1.
- Moves: pan/zoom 1.5 to 3.6, pull-back 4.47 to 5.43, push 5.93 to 9.80: all eased, no stutter frames.

## What is good (keep)

- The hook lands in 3 s: ring, irritated face from frame 0, glance, huff, back to work, the camera leaves her for
  "Amma calling". No happy face on Mummy; the phone is a normal size; the parcel is clean and constant.
- The dive into the screen and the dark into Nani are clean now.
- Nani's hopeful smile fades to worry and sadness on the push; no tears; the 2.1 s quiet after the click.
- Lip flap in sync; the p5 press is a clean pose cut on the sound; "2025" readable 1.25 s.
- Pace sits near the part 1 benchmark.
