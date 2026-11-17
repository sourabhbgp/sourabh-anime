# Scene 4 v1 report (build4, 2026-11-17)

Brief: `../../ANIM-BRIEF-S4.md` + its UPDATE (the corner camera, push to 1.20). Plan: `../../board/S4-PLAN.md` (camera
and text position updated for the push).

## What was made

| File | What |
|---|---|
| `../../audio/S4/S4-FINAL-music.wav/.mp3` | 6.7 s (S4 t -0.35 to 6.35): Simple Duet continued, the room bed, the 5 outside sounds, the stall lead |
| `../../audio/S4/mix_s4.py`, `stems/`, `timing.json`, `SOUND.md`, `CREDITS.md` | the mix, its stems, the scene clock (states, text, events, Scene 5 hand-off), the sound sheet, CC0 credits |
| `build_s4.py`, `timing-s4-v1.json` | the builder (`--fps 30`, `--still T`, `--join`), the camera samples |
| `S4-v1.mp4`, `S4-v1-30fps.mp4` | 1080x1920, 24 fps (161 frames) / 30 fps, t -0.35 to 6.35 (both dissolve handles in) |
| `S3S4-join.mp4` | Scene 3 v4's last 3 s dissolving into S4 v1 (picture and sound), 9.4 s |
| `work/night2.png` | NIGHT 2 = the NIGHT base with only the glass changed (BLOOM recoloured to night, dark rose, NIGHT's streetlight) |
| `fonts/Baloo2-wght.ttf` | Baloo 2 (Google Fonts, OFL), variable, set to 700 |

## Picture

- Plates: NIGHT (`S0-window-night`), DAY (`work/day.png`), DUSK (`work/dusk.png`), MORNING (`S0-window-bloom`), NIGHT 2
  (built). Registration re-checked against the NIGHT base: worst edge 0.94 px (DAY), 0.87 (DUSK), 0.35 (BLOOM): pass.
- Camera: exact S3-09 frame at -0.35, one push 1.00 > 1.20, centre (50, 50) > (55, 41.7), trapezoid speed (eased only
  under the two 0.7 s dissolves): 1.01 at 0.35, 1.11 at the bloom (3.45), 1.19 at 5.65. Sharp at 1.20 (end-frame crop
  checked): no upscale.
- Desk foreground 15% darker in DAY and MORNING (soft polygon grade).
- Code motion: the DAY sky drifts right to left 14 px/s inside the real-sky mask (sky texture filled behind leaves and
  grille, so nothing smears); the afternoon warm grade (1.05 to 1.45); the sun patch = the grille pattern NIGHT draws on
  the right wall, gold to orange, climbing about 330 px and stretching 1.35x, 1.10 to 1.65 (screen, soft): it reads as
  light, not a graphic; the streetlight on at 2.20 (on, off, on, steady); the night and night-2 glass deepen; the
  morning warms. No tree sway, no cloth, no part warps.
- Title "Kuch mahine baad": Baloo 2 700, 64 px, #F4EFE6 92%, soft shadow, centred, centre y 1300 (box x 278 to 803,
  y 1277 to 1323: inside the safe zone), in 3.50 to 3.80 with a 10 px rise, full 3.80 to 5.65 (1.85 s), out 5.65 to
  6.05. Moved from 60% to 68% down because the 1.20 push brings the sill to about 63 to 66% of the screen.

## Sound

- Simple Duet continues Scene 3's M3 sample-exact (source = t + 35.44), -18.2 dB vs speech at -0.35, up to -16 by
  0.35; its phrase ends at 3.56 and its own quiet dip sits under the morning, the title and the last night. At t 6.0
  the source is 41.44 s, level -16 (for Scene 5).
- Scene 3's dusk street, kettle and scooter tail are rebuilt with mix_s3.py's own calls and fade out over the
  in-dissolve; the audio join is S3 to 45.25, then S4's file, a 0.2 s equal-gain crossfade. Residual vs S3's own end
  over the overlap: 23 to 33 dB under the signal (no audible change; join RMS steady -23 to -25 dBFS across it).
- Five sounds through the window (centre-left, far): day birds + far traffic (thin out by 2.4), one temple bell strike
  at 2.0 ringing into the night, crickets from 2.5, one koel at 3.58 on the bloom, the stall (dusk street + kettle) 3
  frames ahead of the out-dissolve. Room air under all. No dog, no car, no ElevenLabs.

## Checks (reel-qa, technical)

| Check | Result |
|---|---|
| ffprobe | h264 1080x1920 24 fps 161 frames 6.708 s; AAC 48 kHz stereo 6.70 s. 30 fps copy 202 frames |
| blackdetect / freezedetect (1.0 s) | none / none |
| flicker_scan | 0 flash frames |
| dropout_scan | 1 suspect: frame 62 (t 2.23) = the designed streetlight flicker (on, off, on) |
| Loudness (MP4 after AAC) | -25.0 LUFS integrated, true peak -12.6 dBFS. No speech in this scene; Scene 3's last 3 s run -23 to -24 short-term and Scene 4's first 3 s -22 to -24, so the level carries across; the music's own dip takes the end to about -30 short-term. Join file -24.6 LUFS |
| Silence (-45 dB, 0.5 s) | none |
| Text at phone size | readable on every state (contact sheet at 216 px width still legible); 1.85 s fully on |
| State changes | eased sRGB crossfades on one registered plate, nothing doubles; mean frame change in the push alone about 4/255, in the four light crossfades up to 15/255 a frame (bright to dark in 0.30 to 0.35 s, as the plan's glimpses) |
| Crawling | none seen: the sky drift is masked to real sky, the push is constant, no warps |
| Join (`S3S4-join.mp4`) | no frame-change spike through the dissolve (max 7.4/255), no audio step |

## Notes for Sourabh / the orchestrator

1. The light crossfades are fast by design (0.30 to 0.35 s, day > dusk, night > morning, morning > night 2): the
   biggest picture change per frame in the scene. If they feel like blinks, lengthen them to about 0.5 s (needs no
   new art; only the clean holds get shorter).
2. Into Scene 4, S3-12 cannot keep pulling back for 0.35 s past Scene 3's end: its camera already reaches the full
   plate at 45.6. In the join it rests for those 0.35 s (fading out, its layers still moving). To fix it fully, end
   Scene 3's pull-back at 1.01 instead of 1.00.
3. The sun patch is on the right wall only (it uses the grille pattern the NIGHT drawing puts there, so the perspective
   is right). The sheet and pillow part of the plan was left out; it reads fine without.
4. `board/DETAILS.md` "Scene 4" still says push 1.06 and text 60% (lines 444, 488, 495); `S4-PLAN.md` is updated.
5. The DAY and MORNING plates (`day.png`, `S0-window-bloom`) were used before Sourabh's approval, as the brief says; a
   rejected plate is swapped and only re-rendered (about 30 s).
