# film-FINAL and film-UNCUT (2026-11-06)

**Files**
- `render/film-FINAL.mp4` + `render/film-FINAL.wav`: **176.10 s (2:56.1)**, 5283 frames.
- `render/film-UNCUT.mp4` + `render/film-UNCUT.wav`: **183.90 s (3:03.9)**, 5517 frames.
- Both: 1080x1920, 30 fps, H.264 crf 14, AAC 256k.
- Audio: every scene mix joined sample to sample, then **+1.3 dB** (QA fault 5). No limiter was needed.
  - FINAL wav: I -15.2 LUFS, TP -1.2 dBTP. FINAL MP4: I -15.3, TP -1.0.
  - UNCUT wav: I -15.4 LUFS, TP -1.2 dBTP. UNCUT MP4: I -15.4, TP -1.0.
- Both MP4s decode with no errors.
- Scripts in `build/final/`:
  - `edl.py`: the edit list.
  - `final_audio.py FINAL|UNCUT`: the audio.
  - `assemble.py FINAL|UNCUT`: the picture and the mux.
  - `s1s2_uncut_breath.py`: the UNCUT Scene 1 and 2 audio.
- Other new files:
  - `build/make_s78n.py`, which renders `render/s78n-F.mp4`.
  - `build/make_s6_f.py`, which renders `render/s6-F.mp4`.
  - Real-ESRGAN x2 plates: `build/up-s78/S9-window.png` and `S9-house.png`.
- Files not touched: H1, E5, G3, J1, J2, e6-pic.

**Scene times, FINAL (UNCUT)**

| Scene | FINAL | UNCUT |
|---|---|---|
| S1-2 | 0.00 to 45.67 (J2) | 0.00 to 49.90 (C17) |
| S4 | 45.67 to 92.03 | 49.90 to 99.00 |
| S5 | 92.03 to 105.10 | 99.00 to 112.90 |
| S6 | 105.10 to 129.10 | 112.90 to 136.90 |
| S7-8 + narrator | 129.10 to 176.10 | 136.90 to 183.90 |

## Cuts and joins
Old times are UNCUT film times. New times are FINAL film times.

**S1-2 (from J2): FAST 2 at three joins**
- Son past her bed to her hand: frame 98 (3.27).
- "Bai.. bai.." to him: frame 282 (9.40).
- Box knocked to box on the floor: frame 468 (15.60).
- Each join is a 2-frame dissolve; the outgoing and incoming frames are held for it.
- Shot lengths and audio are unchanged. The same three joins are in UNCUT (C17 frames).

**S4-5 (e6-pic): frame check of the changed joins**
- One fault, fixed: frame 960 (S13 to S14, old 81.90) was 82 % black, from E6's 3-frame dip.
  - Frames 959 to 961 are now a plain 3-frame dissolve. New time 75.07. The fix is in both films.
- Kept: the FAST 4 into N5-05 dips to 60 % on the torch click. This is the designed low point, not black.
- Every other changed join has no black frame. A FAST join shows one blended frame, as a FAST join should.

**S4-5: section 4 trims**
Each trim is removed from picture and audio at the same time, with equal-power crossfades. Every cut is at a point where the voice and foley stems are silent. The removed lengths add up to 3.57 s.

| Trim | Old | Removed | New join | How |
|---|---|---|---|---|
| S01 night wide | 50.70 to 51.20 | 0.50 s | 46.47 | Cut in the still part, before the push. 4-frame picture blend; 80 ms audio crossfade ending before the Wounded entry (51.28). |
| MED button press 1 | 59.57 to 61.07 | 1.50 s | 54.83 | Press 1 removed with its hand patch, fingers sound, click and release. 4-frame blend, same head drawing on both sides. 120 ms crossfade inside one held piano chord. |
| S11 silence tail | 76.03 to 76.57 | **0.53 s** | 69.80 | Not 0.6 s: 0.53 s is the beat, so both sides sit just before a music onset. 3-frame blend, 60 ms crossfade. |
| N5-03 settle on her door | 103.43 to 104.07 | **0.63 s** | 96.27 | Not 0.8 s: this removes exactly one of his off-screen footsteps, so the step rhythm stays even (0.65 s, was 0.64). Static door, 3-frame blend, 80 ms crossfade. |
| N5-01 hall | 98.57 to 99.33 | 0.40 s | 91.80 to 92.17 | The hall's 0.3 s before the door opens carries the key and latch sounds, so it can't be cut. Instead the dark dip S15 to N5-01 runs at double speed (23 frames become 11). 0.40 s of audio is removed inside the dip (old 98.58 to 98.98, 150 ms crossfade, music tail only). |

- No clicks: the high-frequency level at each cut is within 2 to 7 dB of the bed, at -69 to -79 dBFS.

**S6 (G3 with two joins changed)**
- T5 young mother to T6 fist: NORMAL 8 (was 12). Scene frames 461 to 468; new 120.47 to 120.70.
- In G3 the fist is followed by T7, the young mother's last line. Removing T7 would drop that line, so I applied **SLOW 16 to the tape-to-his-face dissolve** (T7/F3 to F8, was 18). Scene frames 550 to 565; new 123.43 to 123.93.
- The fist to T7 join is unchanged (12 frames).

**S7-8 (make_s78n.py, audio scene78n-mix.wav unchanged)**
Old is scene frames in H1. New FINAL time = 129.10 + scene seconds.

| Join | Old frames | New frames | Notes |
|---|---|---|---|
| Crouch to plug | 291 to 303 | 296 to 298 | FAST 3 |
| Wake to rise | 678 to 693 | 682 to 684 | FAST 3, on the rise sound. Removes QA fault 3. |
| Rise to freeze | 772 to 788 | 779 to 781 | FAST 3, on his stop |
| Freeze to back | 810 to 826 | 814 to 816 | FAST 3, on the sink-back sound. Removes QA fault 2. |
| Open hand to hold | 1025 to 1039 | 1027 to 1032 | 6 frames |
| Hold to wide | 1074 to 1092 | 1087 to 1092 | 6 frames. Removes QA fault 4. |

The SLOW joins are unchanged.

**New end (one pull-back clock, timing file times)**
- One eased log-zoom clock from frame 1080 runs over all three plates. It never stops and its speed reaches 0 only on the last, black frame.
  - Wide: 1.45 to 1.05.
  - Wide to S9-window: soft dissolve 38.5 to 39.5 (167.6 to 168.6).
  - S9-window: down to 1.0.
  - S9-window to S9-house: soft dissolve 41.5 to 42.5 (170.6 to 171.6).
  - S9-house: 1.27 to 1.0.
  - Fade to black: 45.8 to 47.0 (the last 1.2 s).
- Window match: S9-window is placed so the room seen through its window lies over the wide (bindi, his nose, the stamp and the watch, least squares). Both people stay in place through the dissolve, within about 20 to 60 px, because the angle differs.
- The house window is set where S9-window's window was on screen at the second dissolve (it is smaller there).

## Not done or open
- Total trims are 3.57 s, not 3.8: S11 is 0.53 and N5-03 is 0.63, for the reasons above.
- The MED had only two presses, so one press now remains.
- QA faults 1 (watch and stamp hands) and 6 (phone insert safe zone) are not addressed; they were not asked for.
- Nobody has listened to either film. Ear checks:
  - the five S4-5 audio cuts, the MED one most of all;
  - J2's crossfade at 33.4 s;
  - the UNCUT breath level.
- I have checked stills only and have not watched the films in real time.
- In UNCUT, S1-2 is the C17 picture with J1's breath fix rebuilt from the C17 stems: four breath layers at -7 dB, nothing shifted, joins 5 and 20 LSB. Its S4-5 is e6 with the frame 960 fix and no trims.

# film-FINAL2 and film-UNCUT2 (2026-11-06, last fixes)
FINAL and UNCUT files are untouched.
- `render/film-FINAL2.mp4` + `.wav`: **177.60 s, 5328 frames**.
  - MP4: I -15.31 LUFS, TP -1.06 dBTP.
  - WAV: I -15.30 LUFS, TP -1.19 dBTP.
- `render/film-UNCUT2.mp4`: **183.90 s, 5517 frames**. I -15.42 LUFS, TP -1.08 dBTP.
- Gain is unchanged. The AAC read -0.99 dBTP at 12.11 s in both films, the only spot above -1.05. To fix it, the wav gets a 0.3 dB dip from 12.05 to 12.18 s (`build/f2/tpdip.py`). Everything else in the audio is bit for bit.
- The FINAL2 wav is -0.05 LU under FINAL's because the restored 1.5 s is quiet.
- Scripts:
  - `build/final/assemble2.py FINAL2|UNCUT2`
  - `build/final/final_audio2.py FINAL`
  - `build/make_s78n2.py --frames ...`, which writes `build/s78n2/`
  - `build/f2/s2d.py`
  - All other frames are the old scene renders, as before.

**Changes**
1. **MED press 1 restored (FINAL2 only).** Picture and audio. Its frames match UNCUT, and the audio is sample-identical to UNCUT from 47 to 63 s. Both presses now play. The restored span is FINAL2 54.83 to 56.33 (old 59.57 to 61.07). Every other trim is unchanged.
2. **QA fault 1 (both films).** FINAL2 155.07 to 158.10; UNCUT2 162.87 to 166.17.
   - The new plates are S8-08a2-freeze and S8-08b2-back (Real-ESRGAN x2 in `build/up-s78/`). They are drawn on the rise plate: SIFT similarity is within 0.7 px.
   - They take the rise plate's warp, so the room holds through both FAST 3 joins.
   - P8 starts at P7's framing at the join (z 1.079). It then makes a slow eased push to z 1.12, tilting up toward his face. Her whole head stays in frame (left edge 20 px).
3. **QA fault 4 (both films).** FINAL2 169.10 to 170.10; UNCUT2 175.40 to 176.40.
   - Outside the window glass (native 163,504 to 768,1088, 3 px feather), the wide fades out over the first 9 frames.
   - Inside the glass, the dissolve runs the full 1 s as before.
   - From 0.3 s on, no legs or bed show through the wall.
4. **QA fault 2 (FINAL2 only, 37.87 to 43.07).** The plate had room. S2d is re-rendered from its C17 HyperFrames plates (J2 frames 1136 to 1291), with the same zoom and timing and the y offset moved up (249.6 to -140 at the start, 428.5 to 178.5 at the end).
   - On the first frame, her hand ends at y 1290 and the box at y 1496.
   - The push into her face still takes them down through the bottom: the box crosses y 1500 at 38.4 s and the hand at 40.1 s. Keeping them above 1500 for the whole shot would push her face off the top.
   - UNCUT2's copy of this shot (C17 42.10 to 47.30) is unchanged.
   - Colour is matched to J2 by a per-channel fit (PSNR 34.6 to 42.7 dB against the old camera).
- **Checks.**
  - A frame diff against FINAL and UNCUT shows changes only in the ranges above.
  - Contact sheets of every changed frame and its joins were viewed, plus full-size frames at 1136, 1280 and 860, and at 1164 and 1168 of the window dissolve.
  - Not yet heard or watched in real time.

# film-FINAL3 (2026-11-06, three owner notes)
FINAL2 and UNCUT2 are untouched.
- `render/film-FINAL3.mp4` + `.wav`: **175.10 s (2:55.1), 5253 frames**, 1080x1920, 30 fps, H.264 crf 14, AAC 256k. The MP4 decodes with 5253 frames and 175.100 s of audio.
  - WAV: I -15.3 LUFS, TP -1.2 dBTP. MP4: I -15.3 LUFS, TP -1.1 (4x oversampled on the decoded AAC: -1.06 at 79 s, in S4, which is unchanged). FINAL2 measures the same.
- Scripts:
  - `build/final/final_audio3.py`: the audio, with FINAL2's tpdip inside.
  - `build/final/assemble3.py FINAL3`: assemble2 FINAL2 plus the S7 cut.
  - `build/f3/qa3.py` writes `qa3.json`; `build/f3/qa-audio.json`; sheets `build/f3/cut-sheet.jpg` and `pre-cut.jpg`.
- Scene times: S1-2 0 to 45.67 | S4 45.67 to 93.33 | S5 93.33 to 106.60 (F2 cue 99.0 = 93.33) | S6 106.60 to 130.60 | S7-8 130.60 to 175.10.

**1. Wounded runs on from Scene 6 into Scene 7**
- Scene 6 is unchanged up to its fade start at 21.4 (film 128.00). Before that it is bit-identical to `scene6-mix.wav` (rebuild diff -138 dB).
- From there the same decode keeps playing: the track is at 31.75 at the fade start and 34.35 at the S6 end. There is no jump and no loop, and the bridge ends at track about 47.9, which no other scene uses. S7 uses 0 to 9.8 and 140.8+; S4 uses 54+.
- Level: a slow ride (3 s window, 75 % toward a target of -16 LUFS short-term, gain smoothed). It rises gently from the S6 face level (-23) to about -18 by the S7 door.
- Handover: an equal-power fade-out at S7 new t 8.5 to 13.5 (film 139.10 to 144.10). It starts at the point where the existing S7/8 music enters (old 11.0, now 8.5) and runs under that music's own rise. The S7/8 music is unchanged.
- The S7 chain gets a 48-sample music pre-roll, so the music has no gap at the S6/S7 sample join. The step there is 0.021, against a natural p99.9 of 0.031.
- **Music level, film level, music alone:**
  - Join window 127.6 to 133.6: **-19.2 LUFS**, short-term -19.6 to -18.2.
  - S7 night 130.6 to 139.1: -17.6 LUFS.
  - F2 dim room (96.0 to 98.5 in F2): -16.9 LUFS, same measure.
  - Phone band (500 Hz to 8 kHz) RMS: join -29.0 dB, dim room -29.6 dB.
  - Short-term per second from 125.6 to 144.6: -25.5, -24.0, -22.8, -22.1, -19.3, -19.0, -18.5, -18.5, -16.5, -15.3, -15.6, -17.2, -19.7, -16.7, -16.0, -15.8, -18.5, -17.7, -17.3, -16.5.
- The voices and the click are unchanged in the pre-mix. Over the night, the bridge was the only thing added; the limiter is idle there.
  - The click's peak is -20.8 dBFS. Above 2 kHz it is 21 dB over the music, but full-band the music's 10 ms RMS is about 6 dB above the click.

**2. Plug (S7 frame 3): 75 frames / 2.50 s out**
- Picture: s78n frames 0 to 223 as before. New frames 224 to 226 (film 138.07 to 138.13) are a FAST 3 from crouch (s78n 224 to 226) to plug (s78n 299 to 301), with make_s78n's weights. From then on, frame n+75.
  - Crouch now runs about 1.0 s (dip midpoint to the cut).
  - The plug runs about 1.03 s, to the sits crossfade.
  - The click (prongs at 138.22, click at 138.40) stays on the plug, shifted exactly 2.50 s with the picture.
- Audio: S7 old t 7.30 to 9.80 removed (film 137.90), with a 120 ms equal-power crossfade. That span has only room in it; every other stem peaks at -240 dBFS there.
  - HF at the cut is 0.4 dB over the median, so there is no click.
  - The music has no cut, because the bridge is laid on the new timeline.
  - After the bridge, S7-8 equals the old mix shifted by 2.5 s (-116 dB).
- Frame check against FINAL2:
  - Bit-identical up to frame 4141 and from about 4800 on (at n+75).
  - Encoder noise of 42 to 45 dB PSNR in the GOPs around the cut.
  - Frames 4108 to 4173 viewed on a sheet: the dip into the crouch, the FAST cut, the plug and the crossfade into sits.

**3. Scene 5: the sad music is gone**
- F2's music stem fades out with a smoothstep from F2 99.0 to 102.0 (film 93.33 to 96.33), starting at the top of Scene 5. From then on it is exactly zero, through the fall to the end of the scene.
- The club stem is +1.5 dB; otherwise it is E5's party sound.
- Club over everything else on the phone:
  - 99.6 to 101: 12.5 dB (F2 9.4).
  - 101 to 102: 9.7 dB (F2 2.9).
  - 102 to 103.3: 11.4 dB (F2 4.3).
- The scene goes back through the same bus limiter and final chain from the stems (F2 itself reproduces to -138 dB). Before F2 98.9 it is F2 sample for sample, so FINAL3 first differs from FINAL2 at 93.36.
- S5 integrated: -24.7 LUFS (FINAL2 -22.2).
- Scene 6's Wounded entry (15.25) is unchanged.

**Open**
- Nobody has listened. For the ear:
  - the 5 s handover at 139.1 to 144.1;
  - whether the bridge's 25 % swell (around 134 to 136) is too present under the night;
  - the click under the music.
- The bridge's first seconds (track 34) share harmony with the S7 opening (chroma 0.88; a literal repeat in this track scores 0.94). They are about 10 s apart.
