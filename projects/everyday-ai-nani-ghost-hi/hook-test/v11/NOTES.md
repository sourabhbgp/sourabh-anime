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
