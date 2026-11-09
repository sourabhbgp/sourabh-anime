# Scene 6 picture G1

**Files**
- `render/s6-G1.mp4`: Scene 6 alone (720 frames, 24.00 s, with `audio-s6/scene6-mix.wav`).
- `render/s1-s6-G1.mp4`: F2 then Scene 6. Total 136.90 s, 4107 frames.
  - Picture: stream copy of F2 joined to the S6 encode with the concat demuxer, so Scenes 1 to 5 were not re-encoded. The S6 encode uses F2's settings: x264 medium, crf 14, bt709, timescale 15360.
  - Sound: F2's `mix-film-F2-final.wav` and the S6 mix joined sample to sample, then one AAC encode at 256k.

**Build** (`lab/draw-test/.venv/bin/python`, run in this order):
1. Plates: Real-ESRGAN animevideov3, x2 for the plates (`build/up-s6/`) and x4 for the mouth-sheet cells.
2. `build/s6_align.py 180` then `build/s6_align_t5.py`: sheet cells aligned to the plates (template match plus ECC affine, mouth excluded).
3. `build/s6_mouths.py`: writes the state plates `build/s6/state-*.png`. Each uses a soft mask limited to the mouth and chin, colour-matched on a ring around it.
4. `build/make_s6.py`: renders the frames. `--strip a-b-step,...` writes test PNGs instead.
5. `build/s6_mouthstrip.py`: mouth check strips.

**Shots and cuts**
- Shots follow the brief.
- Crossfades:
  - 12 frames between most shots.
  - 15-frame glow dissolve from F2 into the tape (75 to 90).
  - 18-frame dissolve from the tape back to F8b (549 to 567).
- Fades:
  - Scene 6 fades up from black over 15 frames, because F2 ends on black.
  - Fade to dark from 23.4 to 24.0 s.

**Mouths**
- Driven by the loudness of the voices stem (`stems-A/voices.wav`), stepped on twos. Closed below -30 dB and outside each line's window.
- The lips also close before each toddler try.
- T3, T4 and T7 use their own sheets. T7's closed mouth is the plate's own.
- T5 (mummy2a) uses T4's sheet scaled onto the small face. It is a simple 3-shape flap that looked clean in the strips.

**Tape look**
- Settings: sat .08, lift .14, plus gamma 1.25 on the luma so the mid greys match the `-bw` test strip.
- Effects: blur and horizontal smear, a faint ghost, 4 px scan lines, grain that changes every frame, two tracking bands rolling up, and darker edges. No date stamp, no text.

**Join check**
- Picture at the join: luma 16.3 (F2 last frame) to 16.0 (S6 frame 0), then rising. No flash.
- Sound at the join: the S6 mix itself starts with 32 zero samples (0.67 ms) and then a quick ramp. The step is about 0.004 (-48 dBFS) at a room level of -45 dB. I did not change it. It should be inaudible, but nobody has listened.

**Known weak spots**
- F8b's face fills more than half the frame. That is the plate itself; the push there is only 1.00 to 1.04.
- The glow before the tape is a broad wash rather than light coming from the screen.
- T3 and T4 mouths come from sheets whose faces were drawn slightly differently. The masks stay inside the jaw, but the blush and skin near the mouth can differ a little; the tape hides most of it.
- T7's "oo" shape is only used as a passing shape after an open mouth.

# Scene 6 picture G2

**Change:** the tape now plays inside the camcorder's flip screen and is no longer full frame. Audio is unchanged (`audio-s6/scene6-mix.wav`).

**Files**
- `render/s6-G2.mp4`: 720 frames, 24.00 s.
- `render/s1-s6-G2.mp4`: 136.90 s, 4107 frames, joined exactly as G1 (F2 stream copy plus concat, WAVs joined, one AAC 256k encode). Join luma goes 16.3 to 16.0, then rises.
- Script: `build/make_s6_g2.py` (copy of `make_s6.py`). Working files are in `build/s6g2/`. F3 was upscaled to `build/up-s6/F3-screen-blank.png` (animevideov3 x2).

**Shots**
- F1 runs 0 to 64, with a dissolve from 54 to 64.
- F2 runs 54 to 90. It pushes from 1.0 to 1.85 with ease-in, and slides the lit screen to where F3's screen sits.
- F3 runs 78 to 567, with a dissolve from 78 to 90.
  - During the dissolve, F3's glass shows a lit blank grey, so the light carries on from F2.
  - Tape power-on at frame 90 (3.0 s): bright, then dip, then a lift that settles.
- F8b: dissolve from 549 to 567, as in G1.
- Tape shots change inside the glass at G1's frames.

**Glass**
- Quad in F3 native px: (159.5, 587.5) to (807.5, 1021.5). It is axis-aligned, measured where the black inner line ends and checked on a 4x overlay.
- The tape raster is 1008x675, the same shape as the glass. It goes onto the quad with a perspective warp, has a 2 px soft inner edge and corners of radius 6, and gets a bezel inner shadow that is stronger under the top lip.
- Glare: a soft diagonal band sliding across the glass, peak 5 %.

**Tape**
- Each T plate is cropped to 1.493:1 with a slow push or pan:
  - T3: head and hand, legs out.
  - T4: her face, plus the top of the child's head.
  - T5: both.
  - T6: hands.
  - T7: face.
- The lip-flap state plates and mouth tracks are G1's. The crops are blended in tape space, then the G1 tape look is applied, sized for the raster: scan lines every 5 tape px, plus the rolling bands and grain.

**Light**
- Spill on the bezel and fingers: soft multiplicative light plus a faint additive glow, falling off with distance from the glass. Its strength follows the tape's mean luma, smoothed with a 0.25 s lag. The room keeps its own colours.

**Camera**
- One transform covers the whole camcorder, smoothed with a Gaussian of sigma 12 frames.
- Zoom path:

| Time | Zoom |
|---|---|
| Start | 1.008 |
| 9.1 s | 1.13 |
| 13.1 s (end of "Bye nahi Amma...") | 1.34 |
| 15.7 s (fist) | 1.24 |
| 19 s | 1.10 |

- At the closest zoom the glass spans x 42 to 1037, so bezel and hands stay in frame.
- Hand drift is two slow sines per axis, at most 2.8 px.

**Weak spots**
- F2's lit screen is still smaller than F3's at the dissolve, so the screens line up in position only, not in size.
- The spill and glare are deliberately faint and easy to miss on a phone.
- T4 can't hold her whole face and the child's whole head at the glass shape, so only the top of his head shows.
- The tracking bands still zigzag outlines briefly, as in G1.

# Scene 6 picture G3

**Change:** the camera pushes right into the flip screen. Audio is unchanged.

**Files**
- `render/s6-G3.mp4`: 720 frames, 24.00 s.
- `render/s1-s6-G3.mp4`: 136.90 s, 4107 frames, joined as in G2. Join luma goes 16.3 to 16.0, then rises.
- Script: `build/make_s6_g3.py` (copy of `make_s6_g2.py`). Working files are in `build/s6g3/`.
- F3 upscaled again with Real-ESRGAN animevideov3 x4: `build/up-s6/F3-screen-blank-x4.png` (3760x6688). At the close this is about 0.95 plate px per frame px, so the bezel strips stay sharp.

**Camera**
- F1 and F2 run as in G2. During the dissolve, F2's screen now follows F3's moving glass.
- Push: frames 78 to 120 (2.6 to 4.0 s), one move in log-zoom. It starts at F2's push speed and eases to rest at full close.
- Full close (4.0 s):
  - Zoom 3.27, glass 1632 px tall.
  - Bezel strips are 144 px (7.5 %) at top and bottom.
  - The glass is 2436 px wide, so the side bezels, screws and fingers are out of frame.
- 4.0 to 17.9 s: a very slow creep (+2 % zoom, 7 px up). Strips stay 121 to 144 px (6.3 to 7.5 %).
- 17.9 to 19.0 s: a 5 % ease back while dissolving to F8b (549 to 567, as before). Strips reach 161 and 175 px by the end of the dissolve.
- No hand-drift sines (no shake).

**Tape**
- The tape picture sits in the middle of the glass:
  - Size: 306x434 native px (0.705:1), rendered at 1184x1680, about 1:1 with the output.
  - Source: the x2 T plates, prefiltered.
- LCD black (about 0.055) fills the glass either side of the picture. It is only visible during the push and leaves the frame by about 3.8 s. After 4.0 s the picture overlaps each frame edge by at least 18 px.
- Crops use the near-full plate height (crop width w shows w x 1.42 of the plate's height):

| Shot | Crop width, start to end | What is in frame |
|---|---|---|
| T3 | 940 to 880 | the whole child |
| T4 | 940 to 900 | her face, plus the child's head fully in |
| T5 | 940 to 900 | |
| T6 | 940 to 880 | |
| T7 | 900 to 840 | |

- Unchanged: lip flap (G1 state plates and tracks), shot timing and power-on flicker.
- The tape look now uses G1's frame-scale sizes: blur 1.4, smear 11, ghost 8, scan lines 4 px.
- The rolling-band zigzag is halved (shift 2.5 + 1.5 sin, was 5 + 3 sin).
- Vignette is 0.36.
- Glare peak is 6.5 % (was 5 %) with a slightly wider band.
- Bezel inner shadow and spill are as in G2, converted to frame space.

**Weak spots**
- During the push, from about 3.0 to 3.8 s, dark side bars show beside the picture (a vertical picture on a wide screen). That shows it is a screen, but it is not period-accurate.
- F2's lit screen is still smaller than F3's at the dissolve. The screens line up in position only.
- The bezel strips are plain and show no screw or finger.
- At the end of the dissolve the bottom strip is 9 %.
- T3's left knee sits about 20 px inside the left edge late in the shot, which is tight.
