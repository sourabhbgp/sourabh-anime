# Scene 4 v3 report (build4v2, 2026-11-17)

Brief: `../../ANIM-BRIEF-S4-V3-TITLE.md` + Sourabh's corrections (keep v2's timing and length exactly; only the title's
look changes) + his pick: the director's toned-down B (`../../board/S4-TITLE-OPINION.md`).

## What changed from v2

- **Title, design B2** (`make_title_v3.py` "B2", layers `work/title-v3-B2-*.png`, still `work/title-B2.png`): Eczar
  (OFL, `fonts/Eczar-wght.ttf`) SemiBold 125 px line 1 (725 px wide, 67% of the frame), English "A FEW MONTHS LATER"
  Eczar SemiBold 60 px caps, tracking 0.16 em, opacity 0.97 (837 px wide; v2 was 28 px), a 220 px rule between;
  the block centred across, centre y 1010 (y 860 to 1127), so the top two thirds of the window stay clean. Look: a band
  of shade (30%, half height 260) + the frame 4% dimmer, shadow (0.55, 10), warm white glow (255, 225, 190; r 16;
  0.15), colour #FFF7EA. Shaped once in headless Chrome; the joins checked at 2x (`work/qa-v2/title-v3-2x-all.jpg`
  shows Eczar's shaping, same face). At phone size the bloom reads first, then the title (`work/qa-v3/phone-6.0.png`).
- **Title timing = v2 exactly:** line 1 in 4.95-5.40 (ease-out cubic, blur 10 > 0, rise 14 > 0, plus a slow scale
  1.04 > 1.00), line 2 and the rule 5.15-5.60 (blur 6 > 0; the rule draws out from the centre), both drift up 6 px over
  the hold, out 7.20-7.55. Fully readable 5.40 (line 2 5.60) to 7.20. Shade, dim and glow come and go with it.
- **Flash-safety margin, same length:** the fast days are 10 frames (2.4 a second) instead of 9, in the same frame
  span (`s4v3_clock.py`): nights at f 35, 46, 56, 66, 76, 86, 106 (7 nights, v2 8), first warm sun f 117, the landing
  and everything after f 89 unchanged. Season changes moved onto the new nights: rain off f 43.5-48.5, yellow 58-64,
  bare 63-69, leaves 60-76, razai 74.5-77.5, bloom and sheet 102.5-108.5 (as v2). Seasons still read (monsoon, October,
  bare, razai, bloom: `work/qa-v3/mp4-strip.jpg`).
- **Sound** (`../../audio/S4/mix_s4_v3.py`, `S4-v3-FINAL-music.wav`, `stems-v3/`, `timing.json` now v3): v2's mix
  unchanged (same 7.95 s file, music, levels, swell, koel, stall lead, the music's dip under the title); only what is
  tied to the picture's days moved with them: the day/night bed gates, the rain-off (now 1.81 to 2.02) and the leaf
  wind (2.25 > 2.55).
- Scene length 7.25 s, camera, plates, joins: as v2. v2 files untouched (`build_s4_v2.py`, `s4v2_clock.py`,
  `mix_s4_v2.py` rebuild them).

## Outputs

`S4-v3.mp4` (24 fps, 191 frames), `S4-v3-30fps.mp4` (239), `S3S4-join-v3.mp4` (10.6 s), `timing-s4-v3.json`.

## Checks

| Check | Result |
|---|---|
| ffprobe | h264 1080x1920, 24 fps 191 frames 7.958 s / 30 fps 239 frames; AAC 48 kHz stereo 7.95 s |
| black (0.2 s) / freeze (1.0 s) / silence (-45 dB, 0.5 s) | none (both fps) |
| flicker_scan | 0 flash frames (both) |
| Flash rate (`work/flashcheck.py`) | worst 1 s window **2.5** flashes (v2 3.0, the limit): passes with margin, 24 and 30 fps |
| dropout_scan | 0 suspects (v2: 18 designed pulses) |
| Loudness | -25.2 LUFS integrated, true peak -12.6 dBFS (as v2) |
| Join (`S3S4-join-v3.mp4`) | dissolve max frame change 6.5/255; audio -22 to -26 dBFS RMS across it; -24.9 LUFS. S3 v4's last frame is held under the fading half (as v2, note 3 of REPORT-v2) |

## Open

- `board/DETAILS.md` "Scene 4" still describes v1 (other uncommitted edits in that file; not touched).
- Re-run `--join` once Scene 3's final file exists.
