# QA: s1-v3-draft-2.mp4 (scene 1 v3, 16.10 s)

Reviewer: independent QA (reel-qa skill), 2026-10-22, full pass again. Frame n = (n-1)/30 s. Working frames:
/private/tmp/claude-501/qa4/ (dis.png, d3.png, nani.png, p5.png, safe.png, sheet1.png, sheet2.png).

## 1. Verdict: FAIL (one blocking item)

0 critical, 1 major, 4 minor. The only blocker is the screen dissolve (a double exposure at a transition, which the
cut rule fails). Everything else from draft 1 is fixed and holds up on a fresh look.

## 2. Issues

| # | Time | Sev | Category | What is wrong | Exact fix |
|---|---|---|---|---|---|
| 1 | 4.00 to 4.07 (frames 121 to 123), and 4.17 to 4.27 (frames 126 to 129) | MAJOR | Dissolve | We never push into the screen. A second, full-frame call UI (giant "Amma", "A" disc with gold ring, buttons) crossfades in over the small drawn phone, which still shows its own "Amma" screen: two call screens at once, at two scales (d3.png left and middle). Then the full UI's "Amma calling...", the buttons and the brown "A" disc sit over Nani's face and lap for about 4 frames (d3.png right): the disc is a circle on her head again, softer than draft 1's halo | One UI only: scale the pinned screen overlay WITH the camera (3.90 to 4.10, ease in) until it fills the frame, so the small screen becomes the full screen with no second layer. Then fade the text, buttons and disc to plain dark screen 4.10 to 4.17, and dissolve only that dark into Nani 4.17 to 4.37. Nothing of the UI on her |
| 2 | 14.23 to 14.27 (frames 428 to 429) | minor | Pose swap | The 2-frame dissolve shows a ghost index finger and two thumbs for 2 frames (p5.png). Barely visible at speed | Hard cut on the press frame (14.25) with the SFX, or 1 frame only |
| 3 | 4.37 to 6.10 | minor | Rhythm | Pull back to the wide, hold 0.7 s, then push in: out, hold, in. Smooth, no jump, but the out-in is a little busy | Optional: start the push at 5.90 so the hold is 0.5 s |
| 4 | whole | minor | Loudness | -18.1 LUFS I, TP -3.1 dBTP (target about -14 / -1). Audio is identical to draft 1 | Raise on the reel bus |
| 5 | 0.00 to 1.50 | minor | Safe zone | Phone edge near the 60 px side margin; parcel bottom under y 1500 at 1x (meant to read only in the zoom) | Accept, or shift 10 px right |

## 3. Say-see

| Time | Words | On screen | Verdict |
|---|---|---|---|
| 10.10 to 11.28 | "Kaam mein hogi..." | Nani p4, flap opens on speech | MATCH |
| 11.28 to 11.79 | (pause) | mouth closed, blink | MATCH |
| 11.79 to 13.50 | "diye toh mil gaye honge." | flap on speech, closed 13.70 | MATCH |

Hook: drift and glow move from frame 0 (no freeze now); irritated face frame 0, glance 0.45, huff 1.00, back to work
1.30, "Amma calling" readable from about 2.5 s. Lands in 3 s. No happy face on Mummy.

## SFX (audio stream identical to draft 1, all offsets as before)

buzz 0.00 / 1.20 / 2.45 on the glow pulses; ringback 3.95 and 6.95 (0.4/0.2/0.4 clean); click 8.00 as the ring dies;
bed-only quiet 8.05 to 10.10 (about -36 dB, no digital zero); wet clay press 14.25 on the press (within 1 frame);
hard stop 16.10.

## Scripted results

- 1080x1920, 30 fps, 483 frames, H.264, AAC 48 kHz stereo, 16.10 s.
- blackdetect none; freezedetect none (draft 1's 0 to 1.53 freeze is gone); silencedetect none.
- flicker_scan 0; dropout_scan 0.
- ebur128 -18.1 LUFS I, LRA 7.4, TP -3.1.
- Safe-zone sheet: faces, phone screen and "2025" in band.

## What is good (keep)

- Nani's turn now reads: hopeful smile in the wide, corners level by about 7.5, worried and sad by 8.0, sadder at the
  push end (9.3 to 9.7), no tears. This is the beat the scene needed.
- The 5.40 jump cut is gone; the pull-back is eased and the background is stable.
- Mummy's irritation, the phone size, the parcel (clean, same place), the ring rhythm, the 2.1 s quiet, the lip flap
  and "2025" are all right. Pace sits near the part 1 benchmark.
