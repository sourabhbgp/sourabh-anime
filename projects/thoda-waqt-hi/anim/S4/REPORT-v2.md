# Scene 4 v2 report (build4v2, 2026-11-17)

Brief: `../../ANIM-BRIEF-S4-V2.md`. Plan: `../../board/S4-PLAN.md` (v2). Research:
`../../../../docs/research/timelapse-months-anime-2026-11-17.md`.

## What was made

| File | What |
|---|---|
| `S4-v2.mp4`, `S4-v2-30fps.mp4` | 1080x1920, 24 fps (191 frames) / 30 fps (239), t -0.35 to 7.60 (both dissolve handles in), 7.96 s |
| `S3S4-join-v2.mp4` | Scene 3 v4's last 3 s dissolving into S4 v2 (picture and sound), 10.6 s |
| `build_s4_v2.py` | the builder (`--fps 30`, `--still T ...`, `--sheet t1,t2 --name x.jpg`, `--join`), `timing-s4-v2.json` |
| `s4v2_clock.py` | the shared clock: day phase, phase speed, night cap, season crossfades (picture AND sound use it) |
| `make_title.py`, `title.txt`, `work/title-l1.png`, `work/title-l2.png` | the title, shaped once in headless Chrome |
| `fonts/TiroDevanagariHindi-Regular.ttf`, `fonts/OFL-Tiro.txt` | Tiro Devanagari Hindi (Tiro Typeworks, Google Fonts, SIL OFL 1.1) |
| `../../audio/S4/mix_s4_v2.py`, `S4-v2-FINAL-music.wav/.mp3`, `stems-v2/`, `timing.json` (now v2), `SOUND-v2.md`, `CREDITS.md` (v2 rows) | the sound |
| `work/flashcheck.py` | the flash-rate check (WCAG 2.3.1 general flash, adapted) |
| `work/qa-v2/seasons-noon.png` | **for Sourabh:** one noon frame per season (rain, October, bare + razai, bloom + title) |

v1 files are untouched (`build_s4.py`, `S4-v1*.mp4`, `S4-FINAL-music.wav`, `mix_s4.py`); only `audio/S4/timing.json` now
holds the v2 clock (v1's is in `timing-s4-v1.json` and in `mix_s4.py`, which rebuilds it).

## Picture

- **Seasons:** MONSOON (monsoon.png: rain glass, dark wet green, cool grey room grade; the rain nights are the NIGHT base
  with S3-09's own rain glass) > OCTOBER (day / dusk / night plates) > WINTER (winter.png: bare tree, maroon razai,
  warm low-sun room grade; winter dusk and night are CODE relights: banded colour transfer of the glass to the
  dusk/night plate's glass + the NIGHT streetlight, the razai by the local light ratio of the registered plates; the
  plan's fallback S4-02c was not needed) > BLOOM (S0-window-bloom; its night is night2.png).
- **Pixel lock:** one composite per frame of registered full plates (room / glass / bed regions, season mix x
  day/dusk/night mix); masks are inward-feathered so outside them every pixel is the room plate's own. Nothing doubles,
  no part warps, no cloth motion.
- **The clock** (`s4v2_clock.py`): still to f 18 (the last real rain), an accelerating ramp (first rain night f 31,
  13-frame half-cycle), 9-frame days f 36 to 86, then braking: the last night f 105, the first warm sun f 116, settled
  morning f 120, then a near-real-speed creep. Nights at f 31, 41, 50, 59, 68, 77, 86, 105 = 8 nights, about 9.4 days.
  The 9-frame nights reach 70% of full dark; the slower ones full.
- **Season changes** centred on the darkest frames (the plan's rule "at dawn or in the darkest frames, never at noon";
  three of the plan's frame windows were moved a few frames to land on our nights): rain off f 38.5-43.5; the October
  tree yellows f 51-57 and goes bare f 55-61 (plan 56-66 crossed noon at f 63.5); the razai on f 66.5-69.5; bare >
  bloom and razai > sheet f 102.5-108.5 around the last night (plan 106-112).
- **Code light:** clouds (two procedural layers inside each season's real-sky mask, right to left, far 300 / near 750
  px a second at full speed, 0.6x in winter, about 10 px a second at real speed, motion-blurred by their per-frame
  travel: streaks; grey in the monsoon, white cumulus in October, thin wisps in winter; lit pink at dusk/dawn, dark
  silhouettes at night); rain streaks behind the grille + glass drips that stretch into trails as time speeds up; winter
  dawn mist; 9 dry leaves past the glass (f 52-68) and 6 slow petals in the bloom hold; the sun patch (grille panes on
  the sheet / razai, then the v1 climb on the right wall; October short, winter bigger, deeper, warmer and onto the
  floor; bloom: low on the wall, rising with the first sun, creeping); the monsoon's grey noon lift; dawn pink and
  gold-hour grades. The time shutter averages 3 sub-frames of the phase.
- **Camera:** v1's push unchanged on the new clock: 1.00 > 1.20, centre (50, 50) > (55, 41.7), constant, eased only
  under the two 0.7 s dissolves. Desk -15% in every day state.
- **Title:** line 1 Devanagari 96 px (ink 525 px wide, x 277-802, y 1232-1347), line 2 "A FEW MONTHS LATER" 28 px caps,
  tracking 0.32 em (x 303-777, y 1372-1392), Tiro Devanagari Hindi Regular, #F4EFE6 at 96% / 72%, shadow 0 2 14 black
  50% + 0 0 30 black 25%, a soft 900 x 320 scrim (18%). Line 2's centre moved from the plan's 1368 to 1382: at 1368 it
  sat 11 px under the u-matra of the first word. Line 1 in 4.95-5.40 (ease-out cubic, blur 10 > 0, rise 14 > 0),
  line 2 5.15-5.60 (blur 6 > 0), both drift up 6 px over the hold, out 7.20-7.55 (blur 0 > 6). Fully readable 1.8 s.
  No `board/ref/title-ref.png` existed, so the plan's look was used as written.
- **Devanagari check:** `work/qa/title-2x.png` (2x): the u-matra under the first letter, the long ii-matra and the
  e-matra of the second word, the aa of the third, the headline unbroken across each word: correct shaping. (The plan
  says "the conjunct in the second word": that word has no conjunct; its ii-matra join is correct.) The words live
  only in `title.txt`; nothing was printed in the terminal.

## Sound

- Simple Duet continues S3's M3 sample-exact (source = t + 35.44), -16 from 0.35; the phrase ends at 3.56, its own
  near-silent dip (about 5.3 to 7.1) sits under the title, the next phrase enters at 7.34 (inside the out-dissolve).
  At 7.25 the source is 42.69 s, level -16 (for Scene 5).
- The swell (code): band-passed noise sweeping 300 Hz > 3 kHz plus air, -60 > -30 vs speech from 0.75 to 4.95 (6 to 8 dB
  under the music as heard), opens and stops in 0.25 s at the landing. Not a whoosh.
- Day bed (birds, far traffic) and night bed (crickets) cross-gated by the picture's own day light (80 ms): they pulse
  with the days. Monsoon: this room's rain (S2/S3's 844678) following the monsoon glass, one far thunder roll (code) at
  1.08 on the first rain night. Dry wind + leaf rustle (code) at 2.25 as the leaves fall. Winter: a thinner, cooler air.
  Landing: the swell stops, one koel at 5.10, the morning birds, the room. The stall leads the out-dissolve by 3 frames
  (from 6.775). No ticks. v1's temple bell is not in v2 (not in the plan).

## Checks (reel-qa, technical)

| Check | Result |
|---|---|
| ffprobe | h264 1080x1920 24 fps 191 frames 7.958 s; AAC 48 kHz stereo 7.95 s. 30 fps copy 239 frames |
| blackdetect (0.2 s) / freezedetect (1.0 s) | none / none (24 and 30 fps) |
| flicker_scan | 0 flash frames (24 and 30 fps) |
| **Flash rate** (`work/flashcheck.py`, whole frame and each half) | worst 1 s window: **3.0 flashes = at the limit, passes** ("no more than 3 a second"); 9-frame days are 2.67 a second, a window can hold 6 transitions. If Sourabh or a reviewer wants margin: 10-frame days (2.4 a second) cost 6 frames of scene |
| dropout_scan | 18 suspects, all the designed night/dawn pulses (frames 44-46, 53-55 ... 89-91, every 9 frames) |
| Loudness (MP4 after AAC) | -25.2 LUFS integrated, true peak -12.6 dBFS (v1 -25.0; no dialogue, Scene 3's scale) |
| Silence (-45 dB, 0.5 s) | none |
| Text at phone size | `work/qa-v2/phone-6.0.png` (390 px wide): line 1 clearly readable; line 2 readable but small and it crosses the sheet's edge (see note 2) |
| Join (`S3S4-join-v2.mp4`) | frame change through the dissolve max 6.6/255, no spike; audio steady -22 to -25 dBFS RMS across it; join file -24.9 LUFS |

## Notes for Sourabh / the orchestrator

1. **Monsoon and winter plates** (`work/monsoon.png`, `work/winter.png` = `board/frames/S0-window-monsoon.png`,
   `S0-window-winter.png`) are used before his Studio OK, as the brief says. A rejected plate is swapped and the scene
   re-rendered (`build_s4_v2.py`, about 1 min).
2. Line 2 ("A FEW MONTHS LATER") at 28 px / 72% is small on a phone and crosses the bed edge. If he wants it stronger:
   32 px and 85%, a one-line change in `make_title.py` / `build_s4_v2.py`.
3. **Join tail:** S3's builder (`anim/S3/build_slideshow_v5.py`) was changed at 14:13 by another job, so a re-render of
   S3-12 past v4's end no longer matched `S3-slideshow-v4.mp4` (a 13.8/255 pop in the dissolve). The join now holds v4's
   last frame under the fading half (S3-12 rests there anyway, v1 note 2): clean. When Scene 3's final file exists,
   re-run `--join` against it.
4. `board/DETAILS.md` "Scene 4" still describes v1 (the plan asks to update it once v2 is built); not edited here
   because that file has other uncommitted changes in progress.
5. The music's own dip is nearly silent under the title (5.3 to 7.1): the outside (birds, koel, room) carries it. If
   the title should have music under it, the next phrase would have to be moved, which the plan forbids (no re-edit).
