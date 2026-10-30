# Hook v11.0 build notes (2026-10-28)

Output: `out/hook-test-v11.0.mp4` (1080x1920, 30 fps, 12.00 s, H.264 crf 16 + AAC 256k 48 kHz stereo), contact sheet
`out/hook-test-v11.0-contact.png`. Build: `hook-test/v11/build_v11.sh` (register, cues, picture, mix, mux, measure,
contact). One clock: `cues_v11.py`. Sound design: `hook-test/SOUND-v11.md`; files `media/sfx/hook-v11/SOURCES.md`.

## Timeline as built (picture; every drawing change is a hard cut)

| Time | Panel | Picture | Sound |
|---|---|---|---|
| 0.00 | N1 dark | the door ajar, push already moving (ease-out, 1.0 -> 1.075 over 0 to 1.6 s, one push across N1/N1b/N2) | room tone, rain, wind at full from frame 0; door_creak_a 0 to 1.85 s from frame 0, fades 0.35 s as the door stops |
| 0.50 | N1b dark | wider gap | creak runs on |
| 1.00 | N2 dark | half open, black corridor | |
| 1.60 | N4 dark | the curtain lifting, him asleep far away; slow drift 1.0 -> 1.03 | wind gust (file 4.25 s) peaks at 1.90, rain +2 dB |
| 2.50 | N4 flash | 2 pulses (1.1, 0.2, 0.9, then decay over 10 frames) to N4 dark | storm lull before it; thunder3 + bite at 2.52, roll -24 dB within 0.4 s of dark |
| 3.00 | N2 dark | the open door, black corridor; slow push 1.08 -> 1.10 | wind/rain lull from 3.5 |
| 3.80 | N3 flash | the long shadow on the corridor wall, 2 pulses then a 12-frame decay | thunder4 + bite at 3.82 (stronger), roll dies by about 5.1 |
| 4.20 | N4 dark | held still (the shadow gone with the light). Deviation: the brief said back to N2; that made the door close itself from wide (N3) to half open in the dark, a continuity break | |
| 4.60 | N4 dark | no cut: the creep starts from rest, ease-in toward his head, 1.03 -> 1.45 | wind glides out, rain to -44 dB by 7.0 |
| 7.00 | S1 night | his sleeping face, dark phone; creep 1.0 -> 1.035 continuing into S2 | the silence: room tone + a whisper of rain |
| 8.50 | S2 | the phone lit (screen kept white, soft cold glow) | ring_marimba from sample 0 on this frame, dry |
| 8.80 | S3 day | morning, he jerked upright; tiny breathing push 1.0 -> 1.025 | ring carries across the cut (+ short room reverb, dry trimmed); night beds out / morning in over 2 frames: colony_morning (from 20 s), far bhajan as a neighbour's speaker |
| 9.60 | S3 | | ring stops mid-cycle, 5 ms fade (a missed call) |
| 10.50 | S3 | | one cooker whistle (file 1.5 to 3.5 s) through the wall |
| 12.00 | end | | 40 ms fade |

Grades: dark frames = the panel at a low cold exposure on matte.py's floor and tint (mean luma: door shots 26,
N4 24, S1 30); lifted from matte's 13 so the door swing and his face read on a phone. Flash peak = the drawn panel at
1.1x cold blue, never toward white. Grain 3.2 (night), 2.2 (morning).

Registration (`register_v11.py`, whole-frame scale + shift only, door masked): N1 1.032 (-8,-16), N1b 1.028 (-4,-28),
N3 1.028 (-4,-20) onto N2; S2 0.996 (0,0) onto S1. Frame-to-frame mean change at the door cuts 1.6 and 4.1 (of 255), so the room holds.

## Levels measured (`measure_v11.py`, MP4, mono, phone band 250 Hz to 8 kHz, loudest 200 ms RMS)

- ebur128: **-14.7 LUFS integrated**, LRA 15.1 LU, **true peak -1.4 dBTP**. The limiter takes 3 dB off the ring's peaks
  (PUSH_MAX); no quiet layer was raised to chase -14.
- creak -25.1 | wind gust -29.6 | thunder1 -23.3 | thunder2 -19.3 | **ring -6.9** | morning after the ring -24.8 dBFS.
- ring over thunder2 +12.4 dB (gate 8), over thunder1 +16.4.
- silence 7.0 to 8.5: loudest 100 ms -48.7 dBFS (gate -45); room tone runs under it (max sample 0.02), never digital zero.
- dip before thunder1 +15.9 dB, before thunder2 +21.3 dB (gate 15): a wind/rain lull before each strike.
- ring attack 2.1 ms from the light-up frame (gate 10).
- ring level 250 ms before the cut -7.1 vs after -7.9 (-0.8 dB, the notes differ too).
- Ring for phones: -3 dB above 7 kHz, oversampled true-peak limiter.

## Frame check

Per-frame luma and frame difference over all 360 frames: changes only at the designed cuts and the two flashes; no
black frame, no stray flash frame; every cut pair viewed (0/14/15, 29/30, 47/48, 89/90, 113/114, 125/126, 137/138/145,
209/210, 254/255, 263/264), each the right panel. The creep end was moved off the panel-edge clamp (a velocity hitch at 6.8 s in the first render).

## Open / not done

- Not heard on a phone speaker (needs a person): the ring's harshness and the mono fold-down by ear.
- S1/S2: the phone's right edge reaches about x 1000, a little into the right icon column (the panel has no more room
  on the right without cropping his face).
- If the literal N2 return at 4.2 is wanted: `cues_v11.py` SHOTS `n2c` -> N2 (one line) and the `cam()` n2c branch.
- No cracker in the hook (12 s ends before its slot in SOUND-v11).

# v11.1 (2026-10-28): QA v11.0 fixes, the morning, N4c, phone crop, music bed

Output `out/hook-test-v11.1.mp4` (+ `-contact.png`, `-earshot.png`); v11.0 kept. Same scripts (VERSION in cues_v11.py).
Sourabh's notes on v11.0 (door opens too much, ring longer, a new ringtone, "no horror feeling") wait for v11.2:
the door/shadow part was NOT polished here.

Picture changes:
- Morning: hard cuts M1 (8.8, mid-jerk, ring still going) -> M2 (9.6, on the ring stop) -> M3 (10.6, the breath out,
  hand on face) with one push 1.0 -> 1.035 across them (M2 registered (0,+4) onto M1). Morning grade lifted
  (gamma 0.86, slight warm): mean luma about 119 (S3 was 73).
- 4.2 to 5.8 N4 (curtain billowing) under a last wind gust; hard cut at 5.8 to N4c (a step closer, curtain hanging, wind
  gone), creeping on to 7.0. The creep's left crop edge stays past panel x 110: the door leaf and handle never grow in.
- S1/S2: the phone's right edge held at frame x 912 (clear of the icon column). The drawings had no room on the right,
  so each gets a 100 px extension made of its last 24 columns stretched and softened (headboard, pillow edge, blanket).
- All drawings: the 7 px light/dark border line from the grid crop is replaced by the 9th px row/column (v11.0
  showed it at the frame's top and right edges).
- S2: a wider cold spill from the screen onto his cheek and ear. Frame 0 slightly lighter (door shots luma 28).

Sound changes: music bed `music/bed_a_tension_amb.wav` from 9 s, -18 under the creak at 0.5 s swelling to -8 by
6.5 (calibrated on its top: -28 dB re the ring), 6 dB dips on each crack, -30 dB in 80 ms at 7.0, gone by 7.6; no
music in the morning. Second wind gust (file 24.75 s) peaks at 4.75 under the billowing curtain, all wind gone at
5.8. Thunder 1 30 ms earlier. Ring reverb return 3 dB lower and no dry trim (QA #9). Cooker at 11.0, ends before the end.

Measured (measure_v11.py): -14.7 LUFS integrated, true peak -1.4 dBTP. Ring -6.9 dBFS phone band, +12.4 over thunder 2,
+27.3 over the bed's top; silence 7.0 to 8.5 -48.6 dBFS (room tone + faint rain, not zero); dip before thunder 1
+14.9 dB (0.1 under the 15 gate: the bed now sits under it; left for v11.2, which redoes this part), before thunder 2 +19.3;
ring attack 2.1 ms; ring across the cut -0.6 dB.
Earshot: the 7.0 to 8.5 window reads as a 1.6 s drop to about -48 LUFS momentary; the spectrogram shows the room tone and
rain still there (mostly under 1 kHz, faint to 5 kHz), so it is quiet air, not dead air; on a phone speaker it will be
very quiet (by ear check still needed). Earshot also flags 3 cuts without a hit (1.6, 4.2, 5.8): by design (no hits in
the night but the ring).
Frame check: frame differences above 2 only at the designed cuts and flashes; cut pairs 137/138, 173/174, 209/210,
263/264, 287/288, 317/318 viewed, right panel each, no black or stray frames.

# v11.2 (2026-10-28): the dream, build / drop / hit, the call log

Outputs: `out/hook-test-v11.2.mp4` (no bangles) and `out/hook-test-v11.2b.mp4` (one bangle clink at 8.1 s), same
picture, 14.4 s; `out/hook-test-v11.2-contact.png`, `out/hook-test-v11.2-earshot.png`. Older versions kept. New
scripts (v11.0/11.1 scripts untouched): `cues_v112.py`, `panels_v112.py`, `register_v112.py`, `render_v112.py`,
`ui_v112.py`, `mix_v112.py`, `measure_v112.py`, `build_v112.sh`.

Brief: the critic's clock (reviews/taste-hook-test-v11.0.md) as changed by Sourabh: the night is his dream (never him
asleep, never the phone at night; P1-P3, N4, S1/S2 and the buzz dropped); the old bell rings inside the dream over the
dark slit; he does not get up; the morning call was Mummy's, the scare is in the call log.

| t | picture | sound |
|---|---|---|
| 0.0 | D0 door shut, push on the slit (one slow push across all door shots) | room -52, far rain -42, bed from -40 |
| 1.4 | D1 hand's-width slit | one creak 0.7 s, stops dead |
| 2.6 | W1 curtain billowing (gust 2.2 to 3.4, peak 2.75) | the one gust |
| 3.6 | flash 1 on W1 (peak 1.36x, on 2 / off 2 / on 4 / decay 6) | thunder3 + bite |
| 4.2 | D1 dark, the bed rising | dips before each flash, -6 under each crack |
| 5.0 | D2 flash (peak 1.6x): the hem and feet shadow in the light bar; D2 registered onto D1 (1.056, +16, +56) | thunder4 + bite, the loudest before the ring |
| 5.47 | D1 dark | |
| 6.5 | D3 small flash, the bar empty; D3's own dark held to 7.3 | distant roll (thunder1 past its crack, lowpass 500) 0.4 s later |
| 7.3 | cut to D1 dark (exposure 0.8), creeping push on the slit | HARD cut of every layer in 2 frames: room tone only |
| 8.1 | | v11.2b only: bangle clink -44 |
| 8.7 | same; the frame jolts 2 px / 1 px on the first two frames | the bell (bell_a_room) + the first 50 ms of the WE500 strike under ring 1 |
| 10.6 | MA, he snaps awake (0.1 s into ring 3) | the ring carries (+ room reverb), morning beds in |
| 11.2 | | the ring stops mid-burst |
| 11.5 | ML1 lying, phone above his face (ML2 is a face-filling close-up) | cooker whistle 11.7 |
| 12.3 | PV his POV: our recents list (Mummy 8:04 AM; Nani 3:12 AM in red, both "Missed call") | |
| 12.9 | push 1.3 -> 1.72 onto the Nani row + a soft highlight band, held creeping to 14.4 | |

Picture: night grade per critic section 4 (floor luma about 6.5, median about 20, saturation 0.6 teal-grey, toe crushes
the decor, vignette corners about 0.64, grain 4.0, 0.5 s darker after each flash). D2/D3 dark plates have the drawn
light bar clamped (no ghost door from blending two drawings). Morning: gamma 0.86, warm, light vignette. MD's lens
bump is blurred in `panels_v112.py` (MD itself is no longer used). The D0/D1/D3 drawings are 2057 px tall: scaled 5% to
2160 and centre-cropped. The 7 px grid border is cleaned on every drawing. UI: our own layout, DejaVu Sans (free),
faces cropped from mummy-beta-sheet.png and nani/nani-sheet.png, perspective-mapped onto PV-hd's drawn blank screen.

Measured (measure_v112.py on the MP4, phone band 200 ms unless noted): -14.0 LUFS integrated, true peak -1.5 dBTP,
LRA 15.8. Ring -7.3, thunder2 -16.4, thunder1 -18.5: ring +9.1 over thunder 2 (gate 8) and over everything in the night.
Cracks over the bed before them +14.6 / +17.2 (gate 12). Silence 7.4 to 8.7: -58.6 phone band, -53.6 full band (gate
-50), room tone, never zero. Ring first strike 3.6 ms. Night build, full-band 0.5 s RMS: -37 at 0 s rising to about -19 by 7 s.
The ring measures +2.0 dB in the 100 ms after the cut against the 100 ms before; the bell is still ringing up
(the cut is 0.1 s into ring 3), so this is not a jump caused by the cut.
Earshot: quiet lead-in 1.4 s, the 1.4 s drop at 7.30, bell tagged by AST; 4 cuts without a hit (4.2, 5.47, 7.3, 11.5) by design.
Frames: the per-frame difference is above 6 only at the designed cuts and flash pulses (2.6, 3.6 to 3.9, 4.2, 5.0 to 5.47, 6.5 to
6.6, 10.6, 11.5, 12.3); min luma 13.4, no black frames; all cut pairs viewed.

Open: by-ear checks (bed_c strings for any tune; the bell on a phone speaker; the bangle version). The D2 drawing's
door leaf reads a little more open than D1 during the flash (registered on the room; the leaf itself differs).

# v11.3 (2026-10-28): the shadow comes in, steps, the whisper, a younger Beta, a slower morning

Output `out/hook-test-v11.3.mp4` (17.8 s) + `-contact.png`, `-earshot.png`; older versions kept. New scripts:
`cues_v113.py`, `panels_v113.py` (every panel scaled to 2160 tall; the 9:16 Y panels come out exactly frame-wide),
`register_v113.py` (SH1/SH2/SH4 onto SH3: within 4 px), `render_v113.py`, `mix_v113.py`, `measure_v113.py`,
`build_v113.sh`; `ui_v112.py` reused.

| t | picture | sound |
|---|---|---|
| 0.0 | D0, slow push | room tone, far rain, bed from -40 (to -22 at 7.3) |
| 1.4 | D1 | creak |
| 2.4 | W1 curtain | the one gust (2.1, peak 2.75) |
| 3.0 | SH3 dark (the door turned further: it reads as still opening) | |
| 3.6 | SH1 flash: the tall long-haired shadow inside the room | thunder 1 |
| 4.1 | SH3 dark | steps far 4.15, 4.70 (lowpass 3 kHz, room) |
| 5.0 | SH2 flash: closer, over the bed, the clawed arm | thunder 2 |
| 5.5 | SH3 dark | steps closer 5.55, 6.15; one far bangle tick 5.85 |
| 6.3 | SH3 weak flash, empty | no thunder (the absence) |
| 6.8 | SH4 dark: hair strands at the gap | steps close and dry 6.55, 7.05 |
| 7.3 | SH4, creeping push to the gap | HARD cut to room tone |
| 7.95 | | whisper "Beta..." dry, 70% left (voice 8.10 to 8.80) |
| 9.4 | SH4 jolts 2 px / 1 px | the bell (cut 0.1 s into ring 3 at 11.3, stops 11.9) |
| 11.3 | Y1 startled awake | morning beds in on the cut (colony, far bhajan); no music |
| 12.4 | Y2 reaching for the phone | cooker whistle 12.9 through the wall |
| 13.6 | Y3 reading (right hand) | |
| 14.8 | PV recents (right hand): Mummy 8:04 AM; 15.4 push 1.40 -> 1.85 + highlight onto Nani 3:12 AM (red), held to 16.8 | |
| 16.8 | Y4 the frown tightening, to 17.8 | |

Timing changes from the brief: the bell's double-ring cadence puts ring 3 at 11.2, so the cut is 11.3 (0.1 s into
it) and everything after moves +0.2 s; whisper file at 7.95 (voice 8.10) so 0.6 s of pure quiet sits before the
bell (QA v11.2 (4)); that rule also left no room for the design's close bangle clink 2 at 7.70 in the silence: dropped
(the design's own first fallback). The far clink is one tick.

Picture: v11.2's night grade. SH dark plates: the drawn light (slit, floor bar, moon patch) knee'd down to the room's
level and desaturated to teal-grey (QA (2): no warm/orange bar between flashes); SH4 keeps its hair strands, only its
floor is held down. SH flashes at a lower lit median (28) than v11.2 so the shadow's surround does not burn to white;
SH framed right (cx 850) so SH1's shadow sits left of the icon column (SH2's reaching hand still crosses x 940).
Y panels: a gentle lift only (they are drawn light and natural). PV: right hand (matches Y3/Y4); the UI grown 19 px
across and 6 px along past the detected screen (QA (3): no white strip at either edge, bezel still visible).
No sweat drop near an eye in Y1..Y4 (QA (5), checked at full size).

Sound measured (MP4, phone band 200 ms): -14.2 LUFS (earshot -14.1), true peak -1.5 dBTP. Bell -6.5, thunder 2 -16.5,
thunder 1 -18.5: the bell +10.0 over the loudest thunder and over everything in the night. Cracks +14.4 / +21.9 over the
bed. Quiet before the whisper -57.6, before the bell -57.9 (gate -50). Whisper -17.2 (bell +10.6 over it). Bell's
first strike 3.6 ms. Steps over the rest of the mix (phone band, 200 ms): 10.8, 6.8, 9.6, 7.0, 6.6, 13.4 dB (gate 6).
Deviation: SOUND-v11's step peaks (-34 / -30 / -26) measured 18 to 32 dB under the rain and the bed (these barefoot
steps have almost nothing in 1 to 4 kHz), so they are -20/-16, -13/-11, -8/-8 peak, the rain dips 10 dB and the bed
16 dB under each step, the rolls end before the steps, and the gate is checked in the phone band, not 1 to 4 kHz.
Frames: changes only at the designed cuts, flash pulses and the PV push; min luma 14.9; every cut pair viewed.

Open: by ear (are the steps read as steps on a phone; the whisper/bangle may give Nani away early; the bed_c strings
for any tune).

# v11.4 (2026-10-28): QA v11.3 fixes (reviews/qa-hook-test-v11.3.md)

Output `out/hook-test-v11.4.mp4` (18.6 s) + `-contact.png`, `-earshot.png`; v11.3 and older kept. Scripts:
`cues_v114.py`, `panels_v114.py`, `render_v114.py`, `mix_v114.py`, `measure_v114.py`, `build_v114.sh`
(register_v114.json = v11.3's SH registration). Same clock as v11.3 except Y4 held 1.8 s (16.8 to 18.6).

1. Door continuity (#1): D1's leaf detail (its luminance over a 20 px blur, as a ratio; the handle and leaf edges left
   out) mapped in perspective from D1's leaf quad onto the SH leaf quad and multiplied into all four SH drawings (lit
   and dark): the SH door now shows D1's two panels.
2. SH2's claw (#2): the SH set gets a 220 px right extension (the edge colour per row, smoothed along the wall, the
   light falling off 55% across it) and is framed at cx 1060: the fingertips end at about x 885 on the flash.
3. Reads in the dark (#5): SH dark plates at a higher median (31: mean luma about 21 to 23, was 15) and the door's own
   local highlights (edges, mouldings, handle, the gap's edge, SH4's hair strands) lifted toward luma 70 to 90 with a
   soft mask inside the door area; the room stays dark. v11.3's 0.8 dimming of SH4 from 7.3 removed (it read as a
   one-frame dimming with no cut there).
4. Y1 (#3): the drip from the inner eye corner painted out with the cheek's own skin (raw x 768 to 800, y 1262 to 1306).
   PV (#4): the UI quad grown 22 px at the bottom and 8 px at the top (and 19 px each side): no grey strip.
5. Y4 (#10) held 1.8 s.
6. Steps (#9): set 1 highpassed at 150 Hz; sets 2 and 3 highpassed at 90 Hz with a tile slap (alt_slap 03/06/04/02,
   SpliceSound CC0) 3 dB under each step's peak on the same instant; step levels set from the step body.
7. Bell (#7): the bell lands on a punch-in (the same SH4 drawing cut to 1.15x on the gap) plus the 2 px jolt.
Not changed (coordinator's call): Nani's alive photo stays in the call list (#6, #8).

Measured: -14.1 LUFS, true peak -1.5 dBTP; bell -7.0, thunder 2 -17.1 (bell +10.1 over it and over the whole night);
cracks +14.3 / +19.5 over the bed; quiet before the whisper -58.2 and before the bell -58.5 dBFS phone band; whisper
-17.8; steps over the rest of the mix (phone band, 200 ms) 13.6, 10.3, 10.4, 7.8, 7.8, 13.3 dB; first strike 3.6 ms.
Frames: changes only at the designed cuts, flashes, the punch-in (9.4) and the PV push; min luma 17.9; cut pairs viewed;
Y1's eye checked at 2x.

# v11.5 (prepared, not rendered: waiting for QA v11.4 notes / go)

Sourabh: "do not add Beta or any other word". `mix_v115.py` = v11.4's mix without the whisper; in the silence ONE soft
close glass-bangle clink (`ring/bangles_clink.wav`, first 0.16 s = two ticks, dry, 60% left) at 8.40, 1.0 s before
the bell, then 0.84 s of room tone only. Peak -24 dBFS (the design's -38 measured at the room tone's own level on a
phone); phone band 100 ms -50.0, about 8 dB over the room. Gates on the prepared mix: -14.1 LUFS, -1.5 dBTP, bell +10.1
over thunder 2, quiet before the clink -58.4 and after it to the bell -58.6 dBFS phone band, steps as v11.4.
Picture = v11.4 (`render_v115.py` is a copy). Build with `build_v115.sh` once QA's notes are folded in.

# v11.5 rendered (2026-10-28): no words + QA v11.4 fixes

Output `out/hook-test-v11.5.mp4` (18.6 s) + `-contact.png`, `-earshot.png`; v11.4 and older kept.
- Sound: as prepared above (no whisper; one close two-tick bangle clink at 8.40, left; quiet to the bell). QA v11.4 #3:
  the far steps (4.15, 4.70) now also carry a tile slap (alt_slap 01/05), 9.5 dB under, through their 3 kHz lowpass.
- QA v11.4 #1 (major), the 6.8 cut: SH1..SH3's knee moved from luma 22 to 34 and its colour is the dark plates' teal
  (0.62, 1.0, 1.22): SH3 no longer greys the whole room. Wall RGB at the cut: SH3 (18, 29, 35), SH4 (12, 32, 41); frame
  mean 25.1 / 24.9 (frame difference 4.1, was a grey-to-blue jump). SH4's floor teal too.
- QA v11.4 #2: the right strip is SH3's real wall and quilt mirrored at the edge, relit per row to each drawing's own
  edge colour (ratio up to 14x for the flashes' white wall), the seam cross-faded over 24 px; in the strip the quilt
  is softened along x and falls off 45% (no smeared grid, no chevron, no row streaks).
- QA v11.4 #4: cues_v114.py / cues_v115.py write cues_v114.json / cues_v115.json (cues_v113.json restored).
Measured: -14.0 LUFS, -1.5 dBTP; bell +10.2 over thunder 2; quiet before the clink -58.4, after it to the bell -58.6
dBFS phone band; clink -50.1 (100 ms, phone band); first strike 3.6 ms. Frames: changes only at designed cuts,
flashes, the 9.4 punch-in and the PV push (largest other frame difference 2.4); min luma 21.1.

# v11.6 (2026-10-28): the night is ONE drawing; the wake; the J-cut ring

Output `out/hook-test-v11.6.mp4` (19.1 s) + `-contact.png`, `-earshot.png`; v11.5 and older kept. Scripts:
`cues_v116.py`, `register_v116.py` (SH3 onto D1: scale 1.000, shift (-4, 0): the SH set's room = D1's),
`render_v116.py`, `mix_v116.py`, `measure_v116.py`, `build_v116.sh`.

Night (0 to 11.3), Sourabh's rule: D0 to 1.4, then D1 only (the slit is the night's one drawing change). One camera
path on D1 (PCHIP through keyframes): slow push; a slight pan/tilt to the curtain (2.2 to 2.9) and back to the door
(3.55); slow drift; creep to the gap from 7.3; punch-in x1.15 on the bell (9.4) + 2 px jolt.
- Curtain: CB1/CB2/CB3 composited onto D1 only where they differ from D1 (feathered, x < 700, graded 0.92), cut
  2.25 CB1, 2.45 CB2, 2.65 CB3, 2.95 CB2, 3.2 CB1, 3.45 back to D1. W1 dropped.
- Shadows: from SH1/SH2, darkness against the flash glow's local maximum (300 px), right of x 985, above the quilt,
  holes filled, biggest piece + its hair/fingers, 2 px soft edge; laid on D1's flash-lit version only (they exist only
  in the light). SH1: scale 0.95 about the foot (1050, 1600), -60 px; SH2: 0.88, -115 px, so the claw sits left of
  the icon column. The empty flash (6.3): D1 lit, no shadow.
- SH4's hair strands (SH4 minus SH3 in the slit, x 668 to 734) moved +110 px into D1's slit, from 6.8.
- Grade: D1 night grade at median 24 + the door's reads lifted (as v11.4/5).
Diff check of consecutive frames 0 to 11.3: above 6 only at the flashes, the curtain cuts (2.47, 2.67, 2.97, 3.2),
the pan back (3.1 to 3.2) and the bell punch-in (9.4).

Morning: hard cut 11.3 to YA (asleep), 11.8 YB (eyes squeezed), 12.1 YC (eyes half open, 3/2 px jolt), 12.35 Y1 (eyes
open), 12.9 Y2 (reaching), 14.1 Y3, 15.3 PV (15.9 push onto Nani), 17.3 Y4 to 19.1. While the phone rings
(to 13.15) its screen on the pillow is lit (the dark pixels inside the drawn screen, so his fingers stay; a soft glow
on the pillow), off when it stops.

Sound: the ring is ONE continuous track 9.4 to 13.15 (rings 9.4, 10.0, 11.2, 11.8, 13.0; stops 0.15 s into ring 5 as
his fingers reach the phone). In the dream: low-pass 4.2 kHz + a little room (-8 dB, 0.11 s decay), matched to the dry
ring in the phone band over ring 3; ON the cut (2 frames) it opens to the clear, dry phone. Burst levels (phone band,
200 ms): -7.6, -8.5, -9.4, -9.8 dBFS: the first burst is the loudest moment of the hook. The buzz (vibrate_run, lows
cut) under it in the morning only, -20 under the ring, stopping with it. Clink at 8.4 as v11.5; cooker 13.6.
Measured: -14.0 LUFS, -1.5 dBTP; bell +10.3 over thunder 2; quiet before the clink -59.2, before the bell -59.4 dBFS
phone band; first strike 2.4 ms; ring 100 ms either side of the cut -13.2 / -10.9 (the bell's own ring-up inside
ring 3; v11.5's dry ring measured +2.0 there).

# v11.7 (2026-10-29): steps alone, the eye glimpse, drawn shadows, QA v11.6 fixes

Output `out/hook-test-v11.7.mp4` (20.5 s) + `-contact.png`, `-earshot.png`; older kept. Scripts `cues_v117.py`,
`render_v117.py`, `mix_v117.py`, `measure_v117.py`, `build_v117.sh` (register_v117.json = v11.6's).
Night (D0, then D1 only): 3.6 flash 1 with SHD1 (drawn wedge + cast shadow), thunder 1; 5.0 flash 2 with SHD2, thunder
2 (roll out by 5.8); 5.9 to 8.6 six footsteps ALONE (no light, no thunder, rain -14 dB, music out), phone band -44 to
-28 dBFS rising about 3 dB a step, each drier and brighter, the last at the door cut short; camera holds on the door
and creeps to the gap; 9.07 one bangle clink, the hair hint at the gap; 9.8 ONE flash (2 pulses), EG1's eye in the gap
only on the 5 frames at level >= 0.9, the gap black before and after (EG2 not used); a soft roll (thunder1 past its
crack, lowpass 800) out 0.5 s before the bell; 10.8 the bell (J-cut ring as v11.6, punch-in). Empty flash dropped;
night 12.7 s. Morning as v11.6, +1.4 s (end 20.5).
SHD1/SHD2: only their changed light/shadow region (wall x 330 to 765, the floor wedge; SHD2's arm in the window left
out), soft mask from the difference to D1, cold/desaturated like the flash, not pushed past its drawn level.
QA v11.6: (1) shadows are drawn light now; the old extraction path adds light only (never below the unlit room);
(2) hair graded to about +10 over the gap's black, dark mass above, tops feathered 18 px; (3) curtain states dissolve
over 4 frames, curtain at 0.8; (4) after-flash dip eased in over 3 frames; (5) the ringing phone shows our own faint
incoming-call screen (gradient, grey avatar, two bars, red/green buttons), glow on the pillow, fading off over 3
frames at 14.55; (6) YA/YB/YC unchanged (new art not drawn).
Measured: -14.1 LUFS, -1.5 dBTP; bell +10.1 over thunder 2; quiet after the last step and before the bell -59.9 dBFS
phone band; eye roll -31.3; first strike 2.4 ms. Frames: night changes only at the curtain dissolve, flashes, eye
flash and the bell punch-in; min luma 22.0.

# v11.8 (2026-10-29): Nani's eye held long enough to see

Output `out/hook-test-v11.8.mp4` (20.8 s) + `-contact.png`, `-earshot.png`; v11.7 kept. Scripts `*_v118.*`.
Sourabh: "I was not able to see ghost Nani". The eye flash is now 23 frames (9.8 to 10.57): pulse 1 four frames,
two frames off (the gap black), pulse 2 held bright 12 frames, a 5-frame decay; EG1's eye is in every lit frame
(level >= 0.2) and fades with the light: about 0.7 s of her eye in total, never in the dark. The camera pushes in on
the gap from 8.6 (zoom 1.16 -> 1.38 at 9.8, centred on the eye at D1 x 830, y 860) and a little more during the flash
(1.43). The soft roll on the flash as before; 0.5 s of quiet; the bell at 11.1. Everything after moved +0.3 s.
Measured: -14.1 LUFS, -1.5 dBTP; bell +10.1 over thunder 2; quiet before the bell -59.9 dBFS phone band; eye roll
-31.2. Frames: changes after 5.5 s only at the eye flash pulses, the bell punch-in and the cut; min luma 18.3.

# v11.9 (2026-10-29): v11.8 + QA v11.7 fixes

Output `out/hook-test-v11.9.mp4` (20.8 s) + `-contact.png`, `-earshot.png`; older kept. Scripts `*_v119.*`.
1. Steps (QA #1): every step highpassed 120 Hz, lowpasses opened (6 to 7.5 kHz), steps 1 to 3 lifted 14/13/13 dB in
   1.5 to 4 kHz; thunder 2's roll and the music out 0.3 s before the first step, the rain -24 under the walk. In 1 to
   4 kHz each step is 12.4, 16.1, 16.2, 15.6, 20.3, 23.5 dB over the room floor (gate 6) and 4.7 to 15.9 over the
   0.25 s before it.
2. Lit gap (QA #2): in both shadow flashes D1's slit (x 768 to 834) is filled with the corridor's cold light; the
   SHD shadow art unchanged.
3. Eye (QA #3): EG1's face graded to the lit wall's level (median), only the milky eye kept bright (a small soft
   mask at D1 (795, 693)); the mouth darkened 70% (no teeth read). The 0.77 s eye flash of v11.8 kept.
4. Hair (QA #4): +18 over the gap's black, moved up 340 px to her head height under the dark mass.
5. Dream ring (QA #5): 4th-order low-pass at 2.3 kHz + room in the dream, the first burst matched to the dry ring in
   the phone band (the hit keeps its level; its sharp WE500 strike added after the filter: first strike 2.5 ms),
   later dream rings 3 dB further away; the cut opens 1 to 4 kHz by +9.0 dB.
6. Curtain 20% further down (0.64).
Measured: -14.1 LUFS, -1.5 dBTP; bell +9.7 over thunder 2; quiet before the bell -58.8 dBFS phone band; cracks over the
bed +12.4 / +11.8 (thunder 2 0.2 under the 12 gate: unchanged from v11.7/8). Frames: changes only at the designed
cuts, flashes, the eye flash and the camera's pan; min luma 18.3.

# S2 v1 (2026-10-29): out/s2-v1.mp4 = hook v11.9 picture + S2, the approved joined audio untouched

Build: `render_s2.py` (S2 picture, 20.80 to 36.70, on mix_s2.py v2's clock) -> `out/s2-v1-picture.mp4`; concat with
`out/hook-test-v11.9-picture.mp4`; mux `out/hook-plus-s2-audio-v2.wav` as is (AAC 256k): 36.70 s, 1101 frames,
-13.9 LUFS, -1.5 dBTP. Mouth plan per frame: `out/s2-v1-mouths.txt`.
Picture: 20.80 Y8 (his line, push 1.00 -> 1.04; a cut-in from Y4, the S2 camera is 1.25x closer) with mouths-Y8
lip flap; 24.30 PV, the Nani row pressed at 24.45 (a press highlight and a touch ripple; there is no drawn thumb
movement); 24.75 our own calling screen ("Calling...", "Nani", her round photo, red end button); 25.20 Y5 phone at his
ear for the ring and the operator (no lip flap); 29.15 Y6 lowered onto his chest, the pause and Mummy off screen
(push 1.00 -> 1.05); 33.75 Y7 with mouth closed (his eyes already turned to her voice), "Aa raha hoon!" with
mouths-Y7 lip flap, to 36.70. Grade as the hook's morning.
Lip flap: states from the same dry clips the mix uses (B1 = take-a two pieces at 0.95 tempo, B2 = take-c), per frame
RMS vs the line's 95th percentile (closed < 0.12, small < 0.32, open < 0.62, wide); the gulp (first 0.5 s) closed;
every state held at least 2 frames; long open holds stepped to the neighbouring open state every 6 frames. Strip
checked frame by frame (Y8 626 to 724, Y7 1030 to 1084): closed on the gulp, on the dots pause (687 to 698) and after
each line, open on every syllable; composites clean (mouth region only, eyes untouched).

# S2 v2 (2026-10-29): out/s2-v2.mp4, QA s2 v1 fixes (audio unchanged)

`render_s2v2.py` -> `out/s2-v2-picture.mp4`, joined to the hook picture, the approved audio muxed as is (36.7 s).
- One phone shot for the call-back (24.15 to 26.35, push 1.40 -> 1.48 on the screen): Recents, the Nani row pressed at
  24.55, "Calling... Nani" from 24.85 held through the ring; cut to Y5 at 26.35.
- Y7 cut on "Beta" at 30.30 (Y6 is the stare and the cooker, 1.15 s); one push across Y6 and Y7 (1.00 -> 1.04, same
  framing on the cut: only his head turns); Y7 mouth closed until his own line.
- Beta's nervous line capped at the medium mouth (wide never used; long holds alternate medium/small).
- Y8, Y6, Y7 extended 240 px right (their last columns stretched, blurred) and 120 px at the bottom (the blanket rows);
  Y6/Y7 framed at (880, 1440): the hand and phone inside x 940 and at y 1500. Y8 framed 50 px further left (its phone
  back still reaches x about 1000, QA's accepted minor). Y8 graded x0.95 (cooler) toward Y4's last frame.
- Not done: the gulp jaw beat (#2), Y7's lower-lip shadow on states 1 and 2 (#11), the eye direction (#3, art).

# S3 + S4 picture v1 (2026-10-29): out/s4-v1-picture.mp4 (hook + S2 v2 + S3 + S4, 43.4 s, no audio yet)

`render_s34.py` -> `out/s34-v1-picture.mp4` (36.70 to 43.40). S3: S3a 36.70, S3b (the phone lit) 37.80 to 38.60,
S3a to 39.70, one slow push 1.00 -> 1.04. S4: C1 39.70 (cold diya), the wick catches at 40.70 (2 frames), one push
1.00 -> 1.06 across both; C3 41.90 to 43.40, push 1.00 -> 1.08 into the empty dust rectangle.
The lit diya: C2 redrew the diya's body (no registration onto C1: correlation 0.59), so only its LIGHT is used:
the flame (C2 much brighter than C1 near the wick) moved +70/-18 px onto C1's wick tip, and C2's warm glow as added
light (positive difference, softened, moved with the flame) on C1's own diya and dust; a faint per-frame flicker.
Waiting: media/sfx/s34 + SOUND-s34.md (the sound agent): the S3/S4 sound is to be appended after the approved S2
audio, then muxed into out/s4-v1.mp4.

# S3 + S4 sound, out/s4-v1.mp4 (2026-10-29)

`mix_s34.py`: SOUND-s34.md's layers on the picture's clock, appended after the approved hook + S2 audio (unchanged,
36.70 s) -> `out/s4-v1-audio.wav`; muxed with `out/s4-v1-picture.mp4` -> `out/s4-v1.mp4` (43.4 s).
Levels: SOUND-s34's "against speech at -18" mapped onto the approved S2 speech (Beta's line, 100 ms RMS -11.4): +6.6 dB.
S3 (36.70): colony through the window (lowpass 7k, short room, right), far kids, the earbud leak (barely), one far
cracker 37.30, one buzz through the blanket on S3b (37.80); in and out over 2 frames on the cuts. S4 (39.70): a new
place on the cut: far crickets (wide), one close cricket left, neem breeze, far dog once 40.10 (lowpass, long room),
the wick catch peaking on the lit frame 40.70; on C3 (41.90) the close cricket stops dead, the breeze out over 0.3 s,
the far crickets -6 dB and darker (4 kHz).
Measured: s4-v1.mp4 -14.4 LUFS integrated (the approved part alone -13.9; S3/S4 are quiet by design, not raised),
true peak -1.5 dBTP; the S3/S4 part peaks at -14.1 dBFS, average -32.5 dBFS: nothing near the hook's thunder or bell.

# S3 + S4 v2, out/s4-v2.mp4 (2026-10-29): QA s4 v1 fixes (approved S2 audio unchanged)

`render_s34v2.py` + `mix_s34v2.py`; 46.0 s; -14.7 LUFS, -1.5 dBTP (the approved part -13.9; S3/S4 quiet by design).
- S3 4.0 s (36.70 to 40.70): the phone lit 37.60 to 39.40 with three buzz pulses (the vibration saturated so its
  rattle sits in 400 Hz to 3 kHz: phone band -30.8 against the bed -41.3); a 1.5 px sway on the push; the earbud leak
  +4 dB (just audible), the colony -3 dB while the phone rings; the cracker +6 (phone band -29.9).
- S4: C1 40.70, the far dog +8 with lowpass 3.5k (-28.2); the wick catch +8 dB, its phone-band onset placed 1 frame
  before the flame (41.67), the crickets ducked 9 dB (close cricket 12) around it: the catch -31 vs the ducked bed -38.5.
- Flame: only C2's flame (a tight box, far brighter than C1, above its blue base), base moved onto C1's wick tip
  (+55/-37 px), growing 0.3 to 1.0 over 6 frames, eased; the glow synthetic warm light (no C2 rim/wick ghost).
- The bag: reel six's own frame (final MP4 at 112 s, saved as media/art/hook11/ref/r6-112-full.png), registered on C3's
  cot rail (scale 1.17, shift 21/-16), held 42.90 to 43.50, a 1.0 s dissolve to C3 (the bag gone), C3 held 1.5 s, one
  gentle push 1.00 -> 1.05 across them. The C3 sound drop (close cricket stops, breeze out, crickets -6 and darker) rides
  the dissolve: phone band -29.8 before, -41.8 on the empty dust.

# S5 v1, out/s5-v1.mp4 (2026-10-29): everything so far + S5, the approved S5 audio as is

`render_s5.py` -> `out/s5-v1-picture.mp4` (46.00 to 59.62, on mix_s5.py's clock moved to start after s4-v2), joined
to `out/s4-v2-picture.mp4`; audio = `out/s4-v2-audio.wav` + `out/s5-audio-v1.wav` (concatenated, untouched) ->
`out/s5-v1.mp4` (59.6 s, -14.5 LUFS, -1.5 dBTP). `register_s5.py`: N5b/N5c/N5d register on N5a within 0 to 1 px (one
camera). Mouth plan per frame: `out/s5-v1-mouths.txt`.
Picture: 46.00 N5a (slow drift 1.00 -> 1.02); 47.97 N5b on the 3rd step (feet break the strip); from the handle
(49.91) a slow push on the door (to 1.14); 50.50 N5c on the creak, the gap and the dark shape, the push creeping on;
52.15 N5d just before Mummy's first word, her lip flap (mouths-N5d, capped at medium: she is tired and low); 56.05
N5e on his breath (mouth closed through the breath), "Haan, Mummy" with mouths-N5e (capped at medium); 58.22 back to
N5a's framing, the door shut, the strip lit; 58.82 the switch: the strip (N5a's warm bright pixels under the door)
goes dark over 2 frames. Mouth strips checked frame by frame: closed before, in the pauses and after each line,
open on the syllables; composites clean (mouth region only).
Note: v1 of the S5 audio was built against s4-v1 (S5 at 43.40); appended here after s4-v2 (S5 at 46.00), unchanged.

# S5 v2, out/s5-v2.mp4 (2026-10-29): S4 v2 + S5 v2, audio upto-s5-audio-v7 (approved) as is

`render_s5v2.py` on mix_s5_v5's clock (S5 at 46.02); `register_s5v2.py`: N5h/N5i/N5j on N5g at 0 px. 64.8 s, -14.6
LUFS, -1.4 dBTP. Beta is N5g's frozen dark figure throughout the door shots: only the door/strip REGION of N5h/N5i/N5j
(where they differ from N5g, inside the door box) is composited, so no lit-phone Beta and no mask on his skin.
- N5g + a slow push as the steps come; from step 4 N5h's diya glow grows under the door, flickering, the feet sliding
  in with steps 5 and 6. The silence: creeping on the door.
- The creak (54.57 to 55.72): the door opens gradually: the leaf (the region) slides with an eased edge from the shut
  latch line to N5i's gap; the gap shows N5i (the face colder and darker everywhere but the flame).
- She leans in (0.35 s before her line): the same eased slide to N5j's wider gap, the push to 1.30 on her face, her lip
  flap (mouths-N5j, capped at medium; strip checked frame by frame).
- N5k2 (his relief, eyes closed, phone on his chest) on his breath, "Haan, Mummy" with mouths-N5k2 (capped at medium;
  closed through the breath; strip checked).
- Back on the door 6 frames before the thud: the leaf slides shut, ending on the thud (63.19); the glow under the door
  slides away and fades with her steps.

# S5 v3, out/s5-v3.mp4 (2026-10-29): one drawing, the diya at the threshold; audio upto-s5-audio-v8 (approved) as is

`render_s5v3.py` on mix_s5_v8's clock (S5 at 46.02). 66.0 s, -14.6 LUFS, -1.4 dBTP. The whole scene is N5g (padded
320 px right, 300 px down, the pads blurred into shadow) with door states, light and his face composited, one camera:
- Masks clipped to the door, the gap column and the floor wedge (no old lit phone, no haze); the gap column is always
  the state's own (no shut handle floating in it). Her glow under the door is ADDED light (N5h - N5g above 6 levels)
  inside the strip: a faint flicker from step 3, growing from step 4, the feet sliding in on steps 5 and 6.
- The creak: N5g's own leaf (handle included) slides with an eased edge to N5i's gap; N5i's face cold and dark except
  the flame. The reveal (0.5 s before her line): a cross-dissolve of the door region to N5j graded to diya-only light
  (a warm pool round the flame, falling off fast; her face at N5i's exposure; never darker than the room); the push to
  1.30 on her face; mouths-N5j (capped at medium); the flicker only near the flame.
- His line: no close-up; an eased zoom to 1.30 on N5g's angle, his face at frame (600, 1100) (inside the safe zones),
  the door with her still visible above-left; N5g-r's face only + mouths-N5g-r (capped at medium, closed through the
  breath).
- The diya: from his line's end the camera eases back to the door framing; she bends (N5j -> N5m dissolve, graded the
  same way), the diya down on the clink (63.64); the leaf slides shut over her ending on the thud (64.39); after it
  N5n's small steady glow stays under the door while her own glow slides off and fades with her steps.
- Framing: on the door shots his face sits at frame (680, 1250); the white top line (the drawings' border rows) and
  the drop under his eye cleaned.
Frames: every S5 frame changes smoothly (largest frame difference 6.9 during the eased push onto his face; no pops,
no swapped door states, no double handle); both mouth strips checked frame by frame.

# s5-v4 (2026-10-29): no padding anywhere; S2 v3 + S5 v4 + QA s5 v3

`out/s5-v4.mp4` = hook v11.9 + S2 v3 (`render_s2v3.py`) + S3/S4 v2 + S5 v4 (`render_s5v4.py`), audio
upto-s5-audio-v8 (approved) as is. 66.0 s, -14.6 LUFS, -1.4 dBTP.
- Padding audit (Sourabh: "half the frame looks blur"): stretched fill was visible in S2 Y8 (20.80 to 24.15), Y5
  (26.35 to 29.15), Y6/Y7 (29.15 to 36.70) and all of S5. Now: Y8 and Y5 framed inside their own pixels; Y6/Y7 on
  Y6-ext/Y7-ext as drawn (no paste-back seam), zoom x1.08 with the bottom kept above the original's edge (their
  outpainted bottom-right blankets differ); S5 on N5g-ext at N5g's scale (N5g's pixels at 0,0; the composites land
  on the same pixels). Hook, S3, S4: inside real pixels already.
- QA s5 v3: no dissolves showing two Mummies: N5i holds to her first breath, then a hard cut to N5j (matched
  exposure); a hard cut to N5m on the clink. His relief face (N5g-r) held to the end of S5. Her glow under the door
  fades over 9 frames as the door opens. The threshold diya: N5n's glow (moved under the gap where N5m sets it down)
  from the clink, unbroken through the close and after; the light through the gap onto the floor narrows with the
  closing leaf. Her moving glow no longer leaves after the thud (she has set her diya down).
Frames: S5 frame differences only from the eased camera moves and the two hard cuts; checked around the creak,
the reveal, the clink, the close and the thud frame by frame.

# s5-v5 (2026-10-29): QA s5-v4 + S2 audio v3 (+0.33 s)

`out/s5-v5.mp4` (66.3 s, -14.6 LUFS, -1.4 dBTP) = hook v11.9 + S2 v4 (`render_s2v4.py`, clock of mix_s2_v3: "Aa raha
hoon!" from 34.81, S2 to 37.03; Y7 = Y6-ext's plate with Y7's head composited in a feathered ellipse, so the room, the
chair and towel, the curtain light and his hand hold on the cut) + S3/S4 v3 (`render_s34v3.py`, +0.33 s) + S5 v5
(`render_s5v5.py`, S5 from 46.33): the reveal a real cut on her first word (57.6) straight into the tight framing; the
gap column clipped to y 446..1496 (the lintel and the threshold); the close slides N5m's own leaf and settles on N5g's
shut leaf in its last 3 frames (no handle pop); she withdraws: a cut to N5o (the diya alone at the threshold, its
floor light matched to N5m's) 0.2 s after the clink, the door closes over it; N5g-r's warm rim graded down by half.
Audio `out/upto-s5-audio-v9.wav` (approved) as is.

# S6 v1, out/s6-v1.mp4 (2026-10-29): s5-v5 + S6 (to the first knock, 82.99); S7 waits for audio s67-v6

`render_s67.py` on mix_s67_v5's clock (S6 from 66.30; `--until 82.99`), audio `upto-s7-audio-v5` up to there.
N6a/N6b/N6c are edits of N5g-ext (room within 1 level), normalised like S5's plate: one camera with S5; the
threshold glow (S5's GLOW_N) stays under the door. 66.30 S5's last state, the phone buzzing under his hand (a 1 px
tremble on the pulses); 68.00 on the bell N6a (phone turned over, lit); 69.30 to 71.55 PVn with our own incoming-call
screen ("Incoming call", "Nani", her photo, red/green); N6a; 71.85 he answers: N6b, an eased push to his face (1.30,
face at frame 600, 1100); mouths-N6b on "Hello...? Kaun?" (closed through the gulp and the pause) and the whispered
"Hello...?" (strip checked frame by frame), closed through the breathing; 82.14 the drop: N6c (head to the door, mouth
closed), the camera eases back to the door framing. Ready for S7 (knocks/slams with the door jolt, gap flicker, the
glow dying) on v6's clock.

# s7-v1 (2026-10-29): everything through S7 (94.8 s)

`out/s7-v1.mp4` = hook v11.9 + S2 v4 + S3/S4 v3 + S5 v6 + S6/S7 v2 (`render_s67.py` on mix_s67_v7's clock), audio
`upto-s7-audio-v7` (approved). S7: the one soft bangle knock (1 px door jolt); the breath behind the door with a very
slow creep toward it; fourteen slams, the door region jolting 2 to 4 px and the frame 1 to 2 px on each, a hairline
of light at the latch gap on the three cracks; the dead stop: the camera dead still; the threshold glow flickers and
dies at 91.85; his frozen face (N6c, mouth closed). QA s5-v5: N5m on the clink, a 0.4 s cut away to his relieved
face, back on N5o with the door closing (no same-framing vanish); the handle settles over 6 frames; his rim back to
the drawn orange; Y7's floating lower-lip shadow removed from mouths-Y7-1/2 (originals in mouths/Y7/backup-*).
Audio note: the approved WAV is -1.4 dBTP, but its soft-clipped slams overshoot in AAC (+0.4 dBTP at 256k, +1.0 at
320k). The muxed audio passes one oversampled limiter at -3 dBFS sample peak first (`out/s7-v1-audio-master.wav`):
the MP4 measures -14.9 LUFS, -1.8 dBTP (the slams' peaks a little lower; nothing else touched).

# s7-v2 and s8-v1 (2026-10-29)

`out/s7-v2.mp4` (94.8 s, audio upto-s7-audio-v7b: -14.7 LUFS, -1.4 dBTP) via `render_s67v3.py` (QA s7-v1): no door-leaf
move: every slam is a whole-frame shake growing 3 to 8 px and decaying over 4 frames, the threshold glow jumping +50%;
the crack light warm amber, strongest at the floor; on the bell straight to the PVn insert, then N6a held to the
answer; through the breathing on the line N6b reaction states (face only, on N6b): a swallow as the breath begins, eyes
to the door on the bangle clink (his whisper on that face), a blink as the breath answers, a swallow as it comes closer;
the dropped phone's screen dims out before the glow dies.
`out/s8-v1.mp4` (109.5 s, audio upto-s8-audio-v2: -14.8 LUFS, -1.3 dBTP) via `render_s8.py` on mix_s8_v2: B8 with a
push in to his face (2.35) by the whisper, mouths-B8 (capped at medium, strip checked); each peek a quick crack opening
(0.35 s, the dark door edges sliding apart) with a slow push into the corridor (P8a far, P8b closer, P8c empty); on peek
3 the camera drifts left then right (he looks around), stills on his relief breath, the black door edge sweeps in from
the left (0.28 s); the hit: hard cut to R8v2 (her full face), a 5 px jolt and a fast tiny push-in, held 1 s; black to
the end.

# s8-v2, s8-v3 (2026-10-29)

`grade_night.py`: a post-grade over S5 to S8 (from 46.33) on the joined picture: a toe curve (v3, Sourabh "a bit more
light": in 0/5/10/20/35/60/100/160 -> 2/4/7/14/27/50/90/155), the diya's warm light kept near its level, the blue cast
pulled toward the hook's teal-grey. s8-v2: R8d (the door closing, his POV) on the close, a hard cut to R8v3 on the
hit's own frame (3237; the S5 picture was 1 frame long: trimmed, the join is now frame-exact: 3285 frames); the shut
of peeks 1 and 2 (the leaf's dark edge sweeps in from the right over 4 frames); lips closed on each m of "Mummy"; the
two steps over his room (S7's last frame), the camera turning to the door. s8-v3 (`out/s8-v3.mp4`, 109.5 s, -14.8 LUFS,
-1.3 dBTP): QA s8-v2: her figure lifted with a mask (what is brighter than its local background inside her box: sari
luma about 40 to 55 after the grade), the far window, its floor patch and the dead diya lifted the same way; a faint
cold edge light on the bedroom door's frame and leaf in S6/S7.
Not done (need art): the dead diya cannot sit at y 1300 to 1450 without a ~3x zoom (it is drawn at panel y 2346 of
2559): needs P8a/b/c outpainted about 600 px at the bottom (or the diya drawn higher); the steps need a frame of him
getting up (feet down off the bed).

# s8-v4 (2026-10-29): out/s8-v4.mp4 (110.9 s, -14.7 LUFS, -1.3 dBTP), audio upto-s8-audio-v4 (S7's end silent)

`render_s8.py` on mix_s8_v3's clock (peeks 1 and 2 held 0.7 s longer, their slow push running through; hit 109.31).
N6d (he sits on the bed edge, feet down: an edit of N5g-ext, normalised like S5/S6's plate, S7's door framing) on the
two steps, then B8 at the door on the whisper. The peeks framed at 1.26 to 1.36 (peek 3 at 1.30) with the frame bottom
above the dead diya's smoke: the diya fully out of frame (the glow dying in S7 already told it). s8-v3's night grade.

# v12 sound (2026-10-29): flash 2 gone, the bell on the face

Sound only (the picture is built from the same clock): `cues_v12.py`, `mix_v12.py` -> `out/hook-test-v12-mix.wav` =
`out/hook-v12-audio.wav` (18.87 s). Sourabh: (1) the second shadow flash and thunder 2 (thunder4) removed; flash 1 +
thunder 1 kept, its roll now runs on and is gone 0.3 s before the steps; the music peaks at flash 1 (-26) and sinks out
before the steps. (2) The six footsteps (5.20 to 7.90, 0.7 s earlier) and the bangle clink (8.37) unchanged; near
silence under the slow zoom (-62 dBFS phone band). (3) The eye flash at 9.10 with a short soft roll (-32, out by 9.9);
the bell bursts in at 9.17 (2 frames after the face appears), no 0.5 s quiet; the J-cut ring and the morning exactly
as v11.9, 1.93 s earlier: cut 11.07, ring stop 12.90, cooker 13.37, end 18.87.
Clock: door 0, D1 1.40, gust 2.10, flash 1 3.60, steps 5.20 to 7.90, clink 8.37, eye 9.10, bell 9.17, cut 11.07,
yb 11.57, yc 11.87, y1 12.10, y2 12.67, y3 13.87, pv 15.07, pv push 15.67, y4 17.07, end 18.87.
Levels: the master gain +0.3 dB over the auto value so the morning bed is exactly v11.9's level (S2's bed continues it
seamlessly): -13.8 LUFS, -1.5 dBTP; AAC 192k -1.5 dBTP. Phone band (200 ms): the bell's first burst -10.1, the
morning ring -11.5, thunder 1 -22.0: the bell is the loudest hit.
Joined: `out/hook-plus-s2-audio-v4.wav` (S2 v3 from 18.83) and `out/upto-s8-audio-v5.wav` (108.98 s; everything after
the hook 1.933 s earlier than in upto-s8-audio-v4; -14.7 LUFS, AAC -1.3 dBTP).

# v12b sound (2026-10-29): 1.8 s for the slow zoom

`cues_v12b.py`, `mix_v12b.py` -> `out/hook-v12b-audio.wav` (19.93 s). v12 with 1.8 s of near silence from the bangle
clink (8.37) to the eye flash (10.17); the bell 10.23; cut 12.13; end 19.93 (everything from the eye 1.07 s later than
v12; 0.867 s shorter than v11.9). Morning bed re-matched to v11.9's level (0.0 dB). -13.9 LUFS, AAC 192k -1.5 dBTP.
Joined: `out/hook-plus-s2-audio-v4b.wav` (S2 from 19.89), `out/upto-s8-audio-v5b.wav` (110.04 s, -14.7 LUFS, AAC -1.1 dBTP).

# s8-v5 (2026-10-29): hook v12b + everything through S8 (110.03 s, -14.7 LUFS, -1.1 dBTP), audio upto-s8-audio-v5b

`render_v12.py` (hook v12b on cues_v12b): no second shadow flash; after the clink (8.37) a slow eased zoom to very
close on the gap (2.35 at 10.17); ONE soft flash (no hard pulses, decaying over 0.6 s) with her face at once, graded
way down (face x0.4 of v11.9, only the milky eye bright x1.7); the bell 2 frames later with a jolt, no punch-in; the
morning as before, earlier (hook 19.93 s, 598 frames). The later scenes' pictures unchanged, joined after it; the
night grade from 45.46. QA s8-v4: B8 from step 2 (he is up), N6d before it; R8d framed on its lower leaf so no
handle shows before R8v3 (her frame untouched, not mirrored); peek 3 matched to peeks 1 and 2 (corridor median).

## s8-v6 (2026-10-29)
Hook v12bc (eye ~1.3 s, zoom creeps under the bell, flash fades to room level, face lifted a little) + S2 v4 + S3/S4 v3
+ S5 v6 (599 frames) + the time-passing beat (render_beat.py: S5's last state -> N5p, bed region only, 1.2 s dissolve,
slow push; 105 frames) + S6/S7 v4 (opens on N5p, the phone glow on the buzz, PVn "3:12 AM") + S8 v4 (B8b). Night grade
from 45.4633. 3406 frames, 113.53 s; audio upto-s8-audio-v6 as is: -14.8 LUFS, -1.3 dBTP. out/s8-v6.mp4.

## s10-v1 (2026-10-29): S9 + S10, render_s910.py
Clock media/voice/s910/mix_s910.py (S9 = frame 3406). S9: F9 (door) -> flash 1 cut to M9 (M9a's bag/hands region from
1.90) -> F9 2.30, push onto his face, "Nani...?" with mouths-F9 -> flash 2 cut to M9a, M9b's head composited at 5.45,
flash 3 on it, a slow push to her head -> F9 wide 7.60 -> F9b on the fall 8.55 (2-frame jolt) -> black 9.60.
M9 set brought to B8b's teal dark (per-channel gain), she is lifted inside her box; the flash = M9-flash/M9 low-pass
ratio on every state, colder, extra on her face; envelope strike, dip, flicker, decay to the room (never below).
S9 graded with grade_night.py alone (out/s9-v1-picture-graded.mp4). S10 (day_soft): YA -> YC on the breath -> Y1;
his reply on Y1 with mouths-Y8 moved onto Y1's mouth (scale 0.62, turned 16 deg, ring colour match, feathered
ellipse; closed on the m of "Mummy"); S10b from his first step with the door leaf cropped out (steps and door off
screen); S10c from the drone, slow push to the bag (whole bag in frame); black is the audio's hard cut.
4082 frames, 136.06 s; audio upto-s10-audio-v1 as is: -14.8 LUFS, -1.3 dBTP. out/s10-v1.mp4.
Open: Y1's transplanted mouth is a stand-in (a real mouths-Y1 set would be cleaner); S10b's drawn swinging door unused
(a static motion-blurred leaf would read frozen); no zip-fully-open drawing (pull 2 is heard over F9).

## full-v1 (2026-10-29): hook to S11 on out/full-audio-v1.wav, nothing trimmed
render_beat2.py (beat-v2): QA s10-v1 #3, a dark dip (whole frame to 6% from 0.5 s, S5's last state -> N5p swapped at
1.5 s at the bottom, back up by 2.6 s): never two faces. render_s91011.py: S9 v2 clock (mix_s910_v2), S10, S11
(mix_s11). QA s10-v1 folded: (1) the M9 set darkened by ONE luminance gain (hue kept), her lift and the flash light are
luminance lifts of what is brighter than its surround (no box of light), M9 shots get grade_night's toe only (no cold
pull): off-white saree, grey hair, blue bag; (2) zip states change on each pull's frame (ZIP times), picture times are
frame centres (the 1-frame lag gone), the faint = F9 close -> F9b wide on the thud (fall clip onset +0.50);
(4) mouths-Y1 on the reply; (5) S10c-open. S9: F9 wide | flicker 1.00: M9, pulls 1-3 | F9 push, "Nani...?" |
flicker 5.60: M9, pull 4 | F9 close, "Nani..." (mouths-F9, cap 3) | M9, pull 5 (M9c), slow creep onto her head |
SNAP 9.44: hard cut close on M9b's head over M9c (hard neutral-cold light, 3-frame jolt), the laugh | F9 close |
thud: F9b wide | black. S11: black under the narrator; R8v2 (stand-in for C1-face) emerging from the dark over 3 s
from 0.25 s before her line, slow push, no lip flap; hard cut at 12.52.
Missing (code picks them up by name when they land): M9z1, M9z3 (pulls 1, 3, 4 hold the previous state), F9-terror,
C1-face (S11), F9-laugh.
full-v1 result: 4575 frames, 152.50 s, -14.6 LUFS, -1.2 dBTP (full-audio-v1 as is).

## full-v2 (2026-10-29): the expression states (ART-MAP "Beta terror pass"), nothing trimmed
- render_s5v7.py (wraps render_s5v6): face-only states on N5g (state minus N5g-ext inside his face box): steps 1/3/5
  N5g-dart, 2/4/6 N5g's own face (darting); the music cut N5g-hold; the creak N5g-flinch to the reveal. 599 frames.
- render_s67v4.py (from s67v3): N6a-disbelief after the call screen; N6b-fear on the breathing, N6b-fear2 rising
  (the whisper stays N6b-door + mouths); N6c-panic on the cut call; from the drop the S7 states (phone dark on the
  blanket): S7b, S7a on the soft knock (0.6 s), S7b through the breath, S7c hands over ears from the first slam, S7d1
  on the dead stop, N5g-hold from the flame-out. Screen dimming dropped (no lit phone in S7 now).
- render_s8v5.py (from s8): the whisper on B8b-fear + mouths-B8b-fear; B8b-fear when silent; Preact1 after peek 1
  (B8 framing), Preact2 after peek 2 (its own wide shot), Preact3 on peek 3's relief breath (to 0.6 s before shut 3,
  then the crack closing).
- render_s91011v3.py: M9z1/M9z3 on their pulls (states after pulls 1-5: M9z1, M9a, M9z3, M9z3, M9c); F9-terror close
  after the snap, F9-laugh (wide, sliding down the door) from T_FALL-0.25 to the thud, F9b on it; F9-drain not used;
  S10 Y1-confusedL as the eyes open, Y1-confusedR from Mummy's call, Y1 + mouths-Y1 reply; S11 on CTA-C1.
full-v2 result: 4575 frames, 152.50 s, -14.6 LUFS, -1.2 dBTP (full-audio-v1 as is). out/full-v2.mp4.

# S4 audio v2 (2026-10-29): one continuous shot

`mix_s4v2b.py` -> `out/s4-audio-v2.wav` (5.0 s, was 5.3) and `out/full-audio-v2.wav` (152.21 s). Same level system as
mix_s34v2 (SOUND-s34 targets against the approved S2 speech). Courtyard dusk from the cut (far crickets -36, one close
cricket -42, neem breeze -40, the far dog once at 0.35 s); a very low dread under the tilt (the score's 333220,
lowpass 900, -50); THE MOMENT at 3.40 s (global 43.56): the wick catch (onset 1 frame before the flame) + a soft low
swell (a real gust from the hook's wind_window_a, lowpass 1.2 kHz, and a low bowed string note from 507741, lowpass 500;
no synthesized whoosh), then hollow quiet (close cricket stops dead, breeze out, far crickets -7 dB and darker).
S4 global 40.16 to 45.16; everything after 0.30 s earlier than in full-audio-v1 (S5 45.16, S6 68.63, S8 97.13,
S9 113.24, S10 127.51, S11 139.68, end 152.21).
AAC check on the full file: the S8 hit (now 111.64) overshot to -0.6 dBTP at 192k in this encode (AAC varies with the
joined content), so it is trimmed 1.5 dB (111.5 to 112.9): AAC 192k -1.7, 256k -1.8, 128k -0.9 dBTP; -14.7 LUFS. Cost:
the S8 hit now measures -9.1 dBFS (50 ms) vs the S7 slams -7.8.

full-audio-v2 re-rendered (coordinator: the S8 hit must stay the biggest moment): the S7 slams lowered 2.5 dB
(89.45 to 92.20, growth and rattle kept, one gain) and the S8 hit kept 1.5 dB under its stem level (the least that
keeps AAC under -1 dBTP: at full level it overshoots to -0.6 at 192k). Measured (50 ms): full band hit -9.1 vs slams
-10.3; phone band (250 Hz to 8 kHz) hit -11.2 vs slams -18.7 (+7.5 dB) and the bell -11.7. -14.9 LUFS; AAC 192k
-1.7, 128k -0.8, 256k -1.8 dBTP.

## full-v3 prep (2026-10-29): S4 v4 and the CTA (waiting for full-audio-v3 and QA full-v2)
- render_s4v4.py: S4T one slow eased tilt (0.25 to 3.25 s) from the photo to the charpai; at 3.40 (frame 102,
  global 43.567) S4T-b's band (rows 2330 to 3830, feathered) swaps in on one frame: the diya lit AND the bag gone; the
  flame breathes (its own light, on twos), a tiny push. out/s4-v4-picture.mp4 150 frames (reel 1205 to 1354);
  out/s3-v3-picture.mp4 = s34-v3's first 120 frames (S3 unchanged). Join: hook v12bc 598 + S2 v4 487 + S3 120 +
  S4 150 = 1355 frames = 45.167 (S5 at 45.16 in full-audio-v2).
- render_cta.py (clock in cta_clock.json: PLACEHOLDER until full-audio-v3): S10c-open frozen at S10's last framing
  (z 1.12, cx 643), 40% darker over 1 s; "Nani kuch kehna" -> CTA1 dissolve 0.6 s, a slow drift to cx 808 / z 1.14 (her
  pointing hand whole at the drawing's right edge, her eye at the left); her line -> CTA2 in its own closer shot (z 1.9
  on her eye and the card), "Follow karo" in Permanent Marker (media/fonts, Apache 2.0) perspective-mapped into the card,
  ink multiplied; "share" -> CTA3 (wide again) and the pills SHARE / COMMENT / FOLLOW (the earlier reels' CTA pill:
  #F2B33D, #0A1020 Baloo 2 800, back-out pop 0.36 s) right-aligned at x 1004, y 470 / 630 / 790, staying to the end;
  hard cut to black at the audio's end.

## full-v3 (2026-10-29): S4 v4 + the new CTA on full-audio-v3 (cta_clock.json filled: S11 from 139.68), QA full-v2 NOT
folded (it landed during the build). Join: hook 598 + S2 v4 487 + S3 120 + S4 150 + S5 v7 599 + beat v2 105 + S6/7 v5
855 + S8 v5 483 = 3397 (S9 at 113.23); night grade from 45.1633; + S9 v3 428 + S10 v3 365 + CTA 392 = 4582.

## full-v3b (2026-10-29): qa-full-v2 folded
- #1 render_s2v5.py: lips closed at the envelope dips of "number" (reel 642-643) and "baje" (685-686).
- #2/#3 render_s5v8.py: only the eyes (and the mouth) change, small feathered ellipses at N5g's own features; no
  darting alternation (the drawn dart looks away from the door): wide eyes on step 3, + the held-breath mouth on the
  music cut, the flinch eyes+mouth on the creak. #4: "Haan Mummy": closed on the m onset and on the mm dip.
- #5/#6/#7/#14 render_s67v5.py: N6b-fear/fear2 pasted by eyes, brows and mouth only (the blue rim and the jaw stay);
  N6c-panic's screen dims over the 0.35 s before the drop; S7c held through the dead stop to the flame-out, then
  N5g-hold (S7d1 dropped).
- #8 render_s8v6.py: B8 in silence = mouths-B8b-fear state 0 (one mouth style, closed).
- #10/#12/#13/#15/#16/#17/#18 render_s91011v4.py: zip pulls 1-3 dissolve the bag/hands region over 3 frames; pull 4
  holds M9z3 (a split dissolve held a half-ghost bag); pull 5 dissolves M9z3 -> M9c over 0.4 s; the buckle gets a slow
  camera sink (whole frame); S10: YA cut to Y1-confusedL on the waking breath (YC dropped: a dissolve showed two
  faces); Mummy's call and the reply on Y1-confusedR + mouths-Y1 (closed while she speaks); the reply's "Mu" onset and
  "mm" dip both closed. Not changed: #9 (none needed), #11 (pull 4 has no new drawing), #19 (S11 replaced by the CTA).
- S5 "Mummy" mm: the take has no envelope dip inside the word: closed at 55% into the voiced run (lip idx 52-53).
full-v3 result: 4582 frames, 152.73 s, -14.8 LUFS, -1.7 dBTP. full-v3b: same numbers (QA full-v2 folded).

## full-v3c (2026-10-29, last build of the session): CTA v2 (Sourabh)
render_cta.py -> out/cta-v2-picture.mp4: CTA2 (her eye + the "Follow karo" card, closer shot) is the main frame from
her line to the end (no CTA3); a very slow push (z 1.90 -> 2.00); the pills centred in the empty floor under the card
(y 1185 / 1335 / 1485; clear of her eye and the card; the last pill above y 1560). full-v3c = full-v3b + CTA v2:
4582 frames, 152.73 s, -14.8 LUFS, -1.7 dBTP. QA full-v3b had not landed: nothing from it is folded.

## full-v3d (2026-10-29, last pass): qa-full-v3b folded (CTA3 items moot: the card shot holds to the end)
- render_s5v9.py: the eye patch graded to N5g's skin ring (#1); "Haan Mummy": m onset closed 2 frames + the mm (#2).
- render_s67v6.py: swallow and blink pasted by the eyes/brows/mouth mask (the rim stays) (#3); S7c -> N5g-hold 0.1 s
  after the flame-out (#4).
- render_s91011v5.py: zip states hard-swap on their pull frames (the dissolves doubled hands/bag) (#5 #6), pull 5
  under a 2-frame camera jolt; Y1-confusedL with mouths-Y1 state 0 (#7).
- render_cta.py v3: S10c -> CTA1 as a dark dip (S10c to 12% over 0.5 s, CTA1 rising over 0.6 s on "Nani kuch"):
  never two bags (#8); the card shot pushes linearly 1.90 -> 2.14 to the end (#12).
- Not mine: #9 (digital zero before "Beta", audio). #13 (card text order) left as Sourabh asked for "Follow karo".

## full-v4 (2026-10-29 next session): everything Sourabh approved this session, one script
- Audio: `audio_full_v4.py` -> out/full-audio-v4.wav (no music): S8 "Kaun...? ...Kaun...?" (kaun-c, mix_s8_v5.py, spliced
  at 97.1343 x0.888), S4 crickets 1.2 s under S5's start, S11 = out/bachcho/s11-audio-g1.wav from 139.68 (13.39 s), the
  0.55 s digital zero before Nani's swell filled with -66 dBFS dark room tone (item 6). Ends 153.069.
  `audio_music_v4.py` -> out/full-audio-v4-more.wav / -less.wav (cue table there; M1/M5 Nu Flute, M2 Unseen Horrors,
  M3 Long Note Four, M4 Gathering Darkness; less = no M2/M4). No whole-mix squash; -1.5 dBFS 4x limiter only on overs.
  more -15.2 LUFS / AAC -1.3 dBTP; less -14.8 / -1.4.
- Picture: `render_s8v7.py` (Kaun lip flap: k closed, au open, n half; no mm closures), `render_cta_v4.py` +
  `cta_clock_v4.json` (Bachcho onsets from the raw take through the gap keeps and 1.05 tempo; 402 frames),
  `build_full_v4.py`: join (4592 frames) -> night grade 1355-3396 -> S3 push into the window + 0.8 s dissolve to S4 ->
  S4 push into the diya (anchored on the flame 0.793/0.607, no drift) + 1.2 s fade through black into graded S5 -> mux.
  out/full-v4-more.mp4, out/full-v4-less.mp4 (same picture). QA: reviews/qa-full-v4-{A,B,C}.md.
