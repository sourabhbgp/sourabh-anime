# Scene 4 v2 sound sheet (the window time-lapse, months, 7.25 s, no voices)

Built by `mix_s4_v2.py` (plan: `../../board/S4-PLAN.md` v2 "Sound"; clock `../../anim/S4/s4v2_clock.py`). File = S4 t
-0.35 to 7.60 (`timing.json`).

- **Place and mode:** his empty bedroom from the desk corner, four seasons outside; sad-quiet (no pops, whooshes or
  ticks). Outside heard through the window (centre-left, roadside IR).
- **Layers** (dB vs speech; music -16): room air -46 (+ cool thin air -50 in winter) | day bed: birds -25 (35% in the
  monsoon) + traffic -30, gated by the picture's day light | night bed: crickets -35, gated by the night | rain -24
  following the monsoon glass (off 1.6 to 1.8) | thunder roll -28 at 1.08 (code) | dry wind + leaves -31 at 2.25
  (code) | swell -60 > -30, 0.75 > 4.95, stops in 0.25 s | koel -27 at 5.10 | stall street -23 + kettle -31 from 6.775.
- **Pulses:** the day and night beds cross-fade with the same day phase as the picture (80 ms smoothing): at 9-frame
  days they pulse 2.7 times a second under the swell; on the landing they settle into the bloom morning (birds, koel).
- **Music:** Simple Duet continues S3's M3 (source = t + 35.44), -16 from 0.35; phrase end at 3.56, its own near-silent
  dip from about 5.3 to 7.1 sits under the title (the outside carries it); next phrase starts 7.34. At 7.25 the
  source is 42.69 s (for Scene 5).
- **Joins:** in as v1 (S3's tail rebuilt and faded over the dissolve); out: the stall leads 3 frames.
- **QA:** -25.2 LUFS integrated (v1 -25.0; no dialogue), true peak -12.6 dBFS, no silence under -45 dB for 0.5 s; join
  file -24.9 LUFS, steady -22 to -25 dBFS RMS across the dissolve.
