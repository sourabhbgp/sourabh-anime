# Reel nine "Anjaan aadmi": build notes, draft 1 (2026-11-05)

## What it is
`out/draft-1.mp4`: 1080x1920, 30 fps, 813 frames, 27.10 s, H.264 (crf 15, yuv420p, bt709) plus AAC 320k 48 kHz stereo from
`out/audio-v8.wav`, which is not changed. It's a Python render of the 13 still plates. I didn't use the HyperFrames scaffold.

## Rebuild (one script)
```bash
cd projects/everyday-ai-anjaan-aadmi-hi
../../.venv-parler/bin/python video/build_film.py                      # whole film -> out/draft-1.mp4
../../.venv-parler/bin/python video/build_film.py --out out/draft-2.mp4
../../.venv-parler/bin/python video/build_film.py --still 8.06 10.5    # PNG stills -> video/build/stills
../../.venv-parler/bin/python video/build_film.py --frames 240:300 --out /tmp/p.mp4   # quick preview, no audio
```
A full render takes about 1.5 min. Everything you might edit sits in the tables at the top of the script: `SHOTS`
(plate, times, scale from and to, focus point, talking beat), `XF` (the dissolves), the vignette constants and
`STICKERS`. `video/build/` is only a cache (the 2x plates and QA sheets). You can delete it and it gets rebuilt.

## How it works
- **Plates:** each plate gets one 2x upscale with Real-ESRGAN `realesr-animevideov3` (`~/tools/realesrgan`; falls back to
  Lanczos if it is missing). Results are cached by content hash, so a changed plate or mouth is picked up automatically.
- **Camera:** the whole plate is moved by an affine transform. There's no part warp and no shake. Each frame is drawn at
  2x and box-reduced, so line art doesn't shimmer during the slow pushes. 0.3 % overscan, so there are never black edges.
  Easing is 65 % cosine in-out and 35 % linear, so the camera never stops dead. Cover scale 1.00 fills the frame. F07
  and F10 (901x1602) are scaled to cover the same way.
- **Shots:** pushes and pulls stay at or under 1.10x, as in the brief. The "hold" frames F05, F11 and F12 creep 1 to
  1.6 % so no frame is frozen (set s0 = s1 for a true hold). F11, F12 and F13 make one continuous creep, then push:
  F13 starts at F12's last scale (1.016) and goes to 1.09. Image registration found no measurable scale or shift
  between F12 and F13, so the dissolve carries the pose change.
- **F06, the big move:** 1.00 to 1.45 over 7.84 to 10.83 s. The push is aimed at the son's body (face box from
  `mouths/F06-v4/box.json`, face at plate 0.52, 0.33). Mapped geometry: his height goes from about 36 % to about 51 %
  of the frame, the face stays at about y 560 to 620, and the feet reach about y 1430. The parents' heads stay at the
  bottom edge.
- **Dissolves:** 0.25 s, centred on each cut, with smoothstep. Two exceptions:
  - F04 to F05 runs 7.30 to 7.52, so the feet are in by the step sound at 7.48.
  - F05 to F06 runs 7.84 to 8.08, so F06 is fully in on the yawn at 8.06.
- **Vignette:** frames 1 to 5 get a soft radial edge darkening (corners about 40 % darker). It lifts along a cos²
  curve from 8.06 to 10.66 s, the same window as the mix's suspense-to-comic music crossfade, so picture and music
  break together.
- **Stickers:** Baloo 2 800, house style from the mummy-birthday reel (white card, brown ink, 6 px border, hard
  shadow). Pop-in is 0.86, then 1.05, then 1.00 over 0.3 s; fade-out is 0.25 s.
  - "9 PM": 0.50 to 2.80 s, box x 382 to 698, y 330 to 470.
  - "Good morning": 8.30 to 9.80 s, box x 78 to 582, y 270 to 390. His hair top never comes above y 480 in that window.
  - The script refuses to build if a sticker leaves x 60 to 940, y 230 to 1500.
- **Lip flap hook:** a frame's mouths are used if `media/art/final/mouths/<frame or plate stem>/` holds `box.json` and
  `mouth0..3.png` (the `scripts/align_mouths.py cut` output). Each mouth is pasted on the plate at `box` before the
  upscale and the camera, so it moves with the plate and never warps. The open/closed states come from
  `scripts/lipflap.py` on `media/voice/v4/beats/<beat>.wav`, placed at the beat's `start` in `media/voice/v8/timing.json`.
  The closed state is mouth0, so each shot uses one mouth source. Talking beats: F03 01-suniye, F06 03-main-hoon,
  F07 04-maaf, F09 05-rukenge, F10 06-kya-papa, F13 08-follow.
- **Lip flap in this draft:** only `mouths/F03` was complete when I rendered, so **F03 already has lip flap**: 113
  states, closed after 6.6 s. The other five folders had only `box.json` and face crops, so those frames are still
  closed-mouth plates. Re-run the script when the mouths land; no code change is needed.

## Checks on out/draft-1.mp4
| Check | Result |
|---|---|
| ffprobe | 1080x1920, 30/1, 813 frames, 27.100 s, h264 yuv420p, aac 48 kHz 2 ch |
| Loudness after mux (ebur128) | I -14.0 LUFS, true peak -2.0 dBFS, LRA 4.2 LU |
| blackdetect (d 0.05, pix_th 0.10) | none |
| freezedetect (n 0.003, d 0.5; also n 0.001, d 0.3) | none. Smallest frame-to-frame change is 0.58 luma, so every frame moves |
| flicker_scan.py / dropout_scan.py | 0 flash frames / 0 suspect frames |
| Frame 0 | F01, mean luma 72, no black lead-in. No text on frame 0 (see weak points) |
| Black edges | none. Darkest border row mean is 29 luma (vignette on F05), never black |
| Stickers | present at 1.5 s and 9.0 s, absent outside their windows, inside the safe box (asserted) |
| Vignette | on at 5.0 s (corner luma 75 against centre 108), off at 12 s (123 against 121) |
| Safe-zone sheet | `video/build/qa/safe-zones.png`; contact sheet at 2 fps `video/build/qa/contact-2fps.png` |

`scripts/check_framing.py` is written for the HyperFrames scaffold and doesn't apply to this build.

## Weak points (not fixed in draft 1)
1. **Nobody has looked at the frames yet.** I couldn't view images in this session. All framing comes from
   geometry, pixel analysis and the face boxes. Before anyone else sees it, someone needs to look at the contact sheet,
   the safe-zone sheet and full-size frames, and an independent reel-qa pass is needed.
2. **Frame 0 has no text.** The brief puts "9 PM" at about 0.5 s, but the reel skill says frame 0 should carry text,
   because the feed preview is the paused first frame. Moving it in at 0.0 is a one-number change.
3. **Five talking frames have no lip flap yet** (F06, F07, F09, F10, F13). Closed mouths under speech will fail QA
   until those mouths are dropped in. F03's mouths came from the separate lip-flap job and I haven't checked them at
   full size. Its mouth0, the closed sheet mouth, differs noticeably from the plate's own mouth (mean 30 levels inside
   the mask), so check `mouths/F03/check.png`.
4. **The end of F06 is softer than the rest.** At 1.45x, each pixel of the 941-px source covers about 1.66 output
   pixels even after Real-ESRGAN.
5. **Real-ESRGAN runs on every plate.** It slightly crisps the approved art. Compare against the originals before the
   final.
6. **F05 is clean for only 0.32 s** between two dissolves, and the 0.22 s F04 to F05 dissolve is the biggest
   per-frame change in the film. It reads as a quick blend, not a cut.
7. **Push targets on the non-talking frames are near centre.** F02 drifts toward Mummy at the door, but at 1.08x the
   drift is only about 4 % of the frame.
8. The son's "34 % to half" height assumes his feet at about plate y 0.64. If they sit lower, he ends a little over
   half.
