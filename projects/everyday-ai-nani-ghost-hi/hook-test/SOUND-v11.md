# Hook sound v11.3: build, drop, footsteps, whisper, hit (2026-10-28)

v11.2 follows the horror critic's clock (`reviews/taste-hook-test-v11.0.md` section 6, about 13.0 s) and its
sections 1, 2.1, 2.3 and 2.8. Why v11.0 failed (critic, measured): the sound curve ran backwards, loudest at frame 0
(-24 to -21 dBFS) and then decaying, the thunders only 3 to 4 dB over the bed, the silence plays as calm because
nothing built toward it, and the ring was friendly and lasted 0.3 s at night. v11.2 flips it: near silence at
frame 0, a bed that rises for 7.3 s, a HARD cut to silence, then the ring.

Sounds: `media/sfx/hook-v11/` (see its `SOURCES.md`) plus the owned PD thunders in `media/sfx/hook-v2/`. Mode:
horror, then light. One horror music bed under the night only (Sourabh 2026-10-28); no music in the morning.

Rules: real recordings only (no synthesized whoosh, creak, riser, slam); every sound has its cause on screen; the
silence is the reel's one rationed near-silence; the ring is the loudest moment of the hook. The reel-sound skill's
PROVEN rule "no music in the hook" is overridden here at Sourabh's request (2026-10-28): write his verdict into
`reel-sound/EVIDENCE.md` either way after he hears it.

Levels are **dBFS, 100 ms RMS, full band** (the critic's numbers) unless marked phone band (250 Hz to 8 kHz).
Times are the critic's clock; the builder re-times them to the drawn picture's real cut frames.

## v11.3: more fear, still no face (Sourabh 2026-10-28: "bring the fear in the hook, without showing the face")

**This section overrides the cue sheet below where they differ.** Picture (builder's clock, exact frames to follow):
the shadow of a long-haired figure comes into the room on two flashes, closer each time (3.6, 5.0); an empty flash
(6.3); a strand of hair at the door gap in the dark (6.8); the hard cut to silence (7.3); the whisper (about 8.4); the
phone lights and the bell rings (9.4). The new sounds say she is walking toward him without ever showing her:
footsteps that come closer between flashes, her bangles, then her voice at his ear.

| t (s) | Picture | Sound | Level (100 ms RMS dBFS unless "peak") |
|---|---|---|---|
| 0.0 to 3.6 | as v11.2 (door, creak at 1.4, the one gust at 2.2) | as v11.2; bed -40 rising | bed ramp now ends at **-22** at 7.3 (2 dB lower than v11.2, so the steps read over it) |
| 3.6 | flash 1: the shadow, far | thunder 1 (`thunder3`) | crack **-18**, roll -30 by 0.6 s |
| 4.15, 4.70 | dark hold | footsteps, set 1: far. `steps/step_13.wav`, `step_02.wav`; lowpass 3 kHz + the room's short reverb, panned toward the door | peak -34 |
| 5.0 | flash 2: the shadow, closer | thunder 2 (`thunder4`) | crack **-16**, roll -30 by 0.6 s |
| 5.55, 6.15 | dark hold | footsteps, set 2: closer. `step_04.wav`, `step_06.wav`; lowpass 5 kHz, less reverb | peak -30 |
| 5.85 | (between the two steps) | bangle clink 1, soft, far: `ring/bangles_clink_far.wav`; lowpass 6 kHz, the room reverb, toward the door | peak -36 |
| 6.3 | the empty flash | **no thunder** (the absence: the flash with no sound is the question "where is she?", and it leaves the air for set 3) | |
| 6.55, 7.05 | dark, the hair strand at the gap (6.8) | footsteps, set 3: close. `step_14.wav`, `step_01.wav`; full band, dry | peak -26 |
| 7.05 to 7.3 | | the last step stops dead; nothing after it | |
| **7.3** | new S1 pillow level | **hard cut of every layer to silence** (2 frames) | room tone -56 only |
| 7.70 | (hold) | bangle clink 2, close: `ring/bangles_clink.wav` (glass churaa), dry, left | peak -38 |
| 7.95 to 8.4 | (hold) | dead quiet: room tone only, nothing else | -56 |
| **8.4** | (hold) | Nani's whisper "Beta...": `media/voice/hook/ghost-beta.wav` (the v10 hook take, 0.95 s) | -20 (peak about -12), see below |
| 9.35 to 9.4 | | 50 ms of room tone between her last breath and the bell | |
| **9.4** | the phone lights | the bell (`ring/bell_a_room.wav`) on this frame, buzz under it | rings -9, -8.5, -8, -8 (as v11.2) |
| 11.4 | morning, mid-ring (0.2 s into ring 3) | the ring carries across the cut | |
| 12.0 | | the ring stops mid-burst | |

**Footsteps:** real barefoot steps on ceramic tile (qdo, Freesound CC0), each a different footfall, cut one by one by
`hook-test/make_steps_v11.py` and placed by hand, 0.55 to 0.6 s apart: a slow walk. Each set is closer: 8 dB louder
from set 1 to set 3 in peak, and brighter (lowpass opens 3 kHz, 5 kHz, full) with less room. They only play in the
dark holds, never on a flash or a thunder roll. The last step (7.05) is the closest and the walking stops there: the
silence at 7.3 then means "she is standing right here". Gate: each step at least 6 dB over the bed in the 1 to 4 kHz
band (200 ms window); if not, glide the bed down 3 dB over 0.3 s for each set and back after. Steps 03, 05, 10 of the
cut set contain voice or rustle (earshot "man speaking"): never use them. Alternate set: `steps/alt_slap_*.wav`
(sharper tile slap, SpliceSound CC0).

**Bangles:** clink 1 is far and soft, at her walking pace between two steps (a bangle moves when she walks); clink 2 is
close, dry, on his left, in the silence: she is beside the bed. After it, 0.45 s of dead room tone before the whisper.

**The whisper:** the v10 take, processed as v10 did (`mix_hook.py`: highpass 120 Hz; the "Be" (first 0.36 s) up
5 dB), plus: dry (no reverb at all), panned hard-ish left (about 70% left: her mouth at his left ear), very close (no
lowpass; keep the breath). Level -20 RMS, peak about -12: clearly the loudest thing in the silence and at least 8 dB
under the bell. The file has 0.15 s of silence before "Be" (QA v8.1), so the voice is heard from about 8.55 and the file ends at 9.35;
the bell lands 50 ms later on the light-up frame. Its voice is Nani's cast voice (ElevenLabs), already approved in v10.

**Changes from v11.2 this forces:** (1) the buzz's lead-in pulse alone before the light is dropped: the whisper fills
that place, and a buzz under her breath would muddy it; the buzz starts with the bell at 9.4, -18, under it. (2) Both
thunders down: 3.6 crack -18, 5.0 crack -16, so the bell (-8) is **8 dB over the loudest thunder** (100 ms RMS); check the
same 8 dB in the phone band, lowering both thunders further if needed, never raising the bell past -1 dBTP. Each crack
still stands 12 dB over the dipped bed (-42 for the 0.3 s before each flash, ducked 6 dB under the crack). (3) The
v11.2 D3 distant roll is gone (the empty flash is silent). (4) The silence (7.3 to 8.4) is no longer empty: it holds
clink 2 and dead room tone; the dead stretch right before the whisper (7.95 to 8.4) is the one that must stay at room
tone only (phone band at or below -50 dBFS).

**Risk to judge by ear:** the whisper plus the bangles may tell the viewer "Nani" before the morning reveal; the bell's
jump may also feel smaller after a voice than after pure silence. If so, cut clink 2 first, then lower the whisper.

## Cue sheet

| t (s) | Picture | Sound | Level |
|---|---|---|---|
| 0.00 | D0 door shut, slow push | room tone; rain on glass, far; the bed starts | room -52, rain -42, bed -40 |
| 1.40 | D1 hand's-width gap (hard cut) | ONE creak, 0.7 s, stops dead (10 ms out, no fade, the door never moves again) | creak -28 |
| 2.20 | (the N4c wide from the bed side lands at 2.6) | the ONE wind gust, rising from nothing to a peak at 2.6 to 2.8 on the curtain, gone by 3.4 | peak -26 |
| 2.60 / 3.00 | curtain, 2 drawn states | the gust's peak (no second gust) | |
| 3.30 | | bed dip before the flash | bed to -42 for 0.3 s |
| 3.60 | flash 1 on the wide: him asleep, room empty | thunder 1 crack, roll sinks | crack -14, roll -26 by 0.6 s |
| 4.20 | D1 dark, hold | bed rising | |
| 4.50 | | the higher bed layer enters | -34, rising to -24 by 7.3 |
| 4.70 | | bed dip before the flash | bed to -42 for 0.3 s |
| 5.00 | D2 flash: shadow in the light bar (thunder on flash frame 1) | thunder 2, the loudest sound before the ring | crack -12 (2 dB over thunder 1), roll -26 by 0.6 s |
| 5.50 | D1 dark, hold 1.0 | bed climbing | |
| 6.50 | D3 small flash: the bar of light empty | distant roll only, 0.4 s after the flash (no crack) | -28 (see the D3 note) |
| **7.30** | new S1 pillow level, slit behind him | **HARD cut of every layer to silence** (bed, rain, all off in 2 frames, no fade) | room tone only, -56 |
| 8.10 | (same hold) | OPTIONAL, Sourabh's call: one faint glass-bangle clink, slightly left, dry | -44 |
| 8.70 | (same hold) | the phone's vibration buzz alone, one pulse, in the silence | -30 |
| **8.95** | S2: the phone lights | the bell ring starts on this frame; the buzz continues under it | ring -9 rising to -8, buzz -18 |
| 10.15 | S2b: his eyes snapped open, not moving | ring on (nothing added) | |
| **10.95** | morning (M1 mid-jerk; M2 at 11.6) | hard cut mid-ring (0.2 s into ring 3); ring runs on 0.6 s | morning beds in on the cut |
| 11.55 | | the ring stops mid-burst (missed call), 5 ms out | |
| 12.20 | | cooker whistle (through the wall) | see Morning |
| 13.00 | end | | |

## The night, layer by layer

| Layer | File | Notes |
|---|---|---|
| Room tone | `hook-v2/room_tone.wav` (alternative: the quiet stretches of `src/wind_352721.ogg` if the steady noise reads as hiss on a phone) | -52 under the night, -56 after the 7.3 cut. Never digital zero |
| Rain on glass, far | `rain_glass_a.wav` from 10 s | -42 from frame 0, steady, far (lowpass about 6 kHz); not raised for the storm; cut dead at 7.3 |
| The gust | the single strongest gust in `wind_window_a.wav` (ear-pick; `wind_window_b.wav` if its whistle reads better) | the only wind in the hook: in at 2.2, peak -26 on the curtain, out by 3.4. No wind bed |
| Creak | `door_creak_a.wav`: a 0.7 s piece from inside the creak (1.0 to 1.7 s of the file, or the best 0.7 s by ear) | -28 at 1.40 on the D1 cut, ends with a 10 ms cut: the door stops, it does not drift shut |
| Thunder 1 | `hook-v2/thunder3.wav` with v9.7's `bite()` | crack -14 on the flash frame, roll down to -26 within 0.6 s |
| Thunder 2 | `hook-v2/thunder4.wav` with `bite()` | crack -12 (the critic's level), the loudest thing before the ring; roll -26 within 0.6 s |
| D3 distant roll | `hook-v2/thunder1.wav` from 0.35 s on (past its crack), lowpass 500 Hz, 0.15 s fade-in | 0.4 s after the D3 flash. The critic's -30 would sit 8 dB under the bed (-22 there); give it -28 and duck the bed 4 dB for 0.8 s so the roll is felt, not lost |
| Bangles (optional) | `ring/bangles_clink.wav` (glass bangles, "churaa") | -44, panned slightly left, dry; Sourabh decides (it may give the reveal away). Mostly above 4 kHz, so on a phone it is a tiny glassy tick: that is the point |

**Thunder over the bed:** each crack stands at least 12 dB over the bed under it. The bed is dipped to -42 for the
0.3 s before each flash (the dip the critic keeps) and ducked 6 dB for 0.5 s under each crack, coming back as the
roll sinks. At 3.6 the bed is about -30 (dipped -42), at 5.0 about -26 (dipped -42): thunder 1 sits 16 dB and
thunder 2 14 dB over the undipped bed at the crack (28 to 30 dB over the dipped bed).

## Music bed (night only)

**Base layer:** `music/bed_a_tension_amb.wav` (neilraouf, Freesound CC0, no credit), from 9 s into the extract (its own
slow rise). One dB-linear ramp: **-40 at 0.0 to -20 at 7.3**, with the dips and ducks above as the only breaks in it.
Fallback `music/bed_b_tension_drones.wav` (Vospi, CC0).

**Higher layer (critic: a higher sustained layer from 4.5 s, -34 to -24):** `music/bed_c_dark_strings.wav`
(Magmi.Soundtracks, CC0), highpassed at about 300 Hz so it sits over the base. Ear check first: if any phrase in it reads
as a tune, drop the layer and let the base carry the rise alone (a tune breaks the "no melody" rule).

**The cut at 7.30:** the bed (both layers), rain and anything still ringing go off in 2 frames (67 ms at 30 fps),
no fade, on the picture cut to the pillow shot. This is the scare's setup, the sudden drop the reference short has.
Room tone alone at -56 from there. Silence 1.4 s: phone band 100 ms RMS at or below -50 dBFS, above digital zero.

## The ring

**Pick: `ring/bell_a_room.wav`**, a real old mechanical telephone bell recorded in a room (craigsmith, Freesound CC0),
cut into the classic double ring "trrring trrring" by `hook-test/make_ring_v11c.py`: 0.4 s ring, 0.2 s gap, 0.4 s ring,
0.8 s gap (1.8 s cycle), every ring a different piece of the bell, each starting on a bell strike and ending with a
25 ms damp. Why this one (measured, file peaks all at -1 dBFS): its first ring is -11.1 dBFS in the phone band
against -17.7 for the Western Electric 500 and -22.2 for the grandmother's 1920s phone, so on a phone speaker it is
6 to 11 dB louder at the same true peak. Its first strike reaches half its peak in 10 ms and the bell rings up to
full over 0.2 s (a bell, not a beep). earshot puts it in the same strong band as the other bells (below).

**Vibration buzz:** `ring/vibrate_run.wav` (a Sony Ericsson buzzing against a soft surface, JamesOC, CC0; lows below
120 Hz cut). It starts at 8.70: its first pulse plays 0.25 s alone at -30 in the silence, then the bell starts at 8.95
and the buzz runs on under it at -18 (pulses 0.55 s on, 0.5 s off: its own rhythm, not locked to the bell).

**Envelope over the rings** (at night the light is at 8.95; rings at 8.95, 9.55, 10.75, 11.35):

| Ring | Starts | Level (100 ms RMS) |
|---|---|---|
| 1 | 8.95 | -9 (true peak -1 dBTP; the jump is 47 dB over the -56 room) |
| 2 | 9.55 | -8.5 |
| 3 | 10.75 | -8 (the cut to morning at 10.95, 0.2 s into this ring) |
| 4 | 11.35 | -8, stopped at 11.55 (0.2 s in, mid-burst), 5 ms out |

Level steps only in the gaps, never inside a ring. 2.0 s of ringing at night (rings 1, 2 and the head of 3), then 0.6 s
in the morning: the same file runs across the cut without a break. At night the ring is dry and close (the phone is
beside his head); in the morning it gets the bedroom's short room reverb (trim the dry level so before and after the
cut measure the same). The buzz stops with the bell at 11.55.

**If the bell's ring-up feels soft as a jump**, layer the first 50 ms of `ring/bell_c_we500.wav` (its first strike is
within 1.8 dB of its peak in 2 ms) under ring 1 only, 6 dB down. Not needed if the cut from -56 already startles.

## Ringtone candidates (v11.2)

All Freesound CC0; built files in `media/sfx/hook-v11/ring/`. earshot z, query A = "loud phone ringtone breaking
silence at night, unsettling, sharp", query B = "old telephone metal bell ringing, harsh, in a dark room" (one call at a time):

| File | Source | A | B | Phone-band RMS, first ring | First strike |
|---|---|---|---|---|---|
| **`bell_a_room.wav`** (pick) | old mechanical telephone, in a room (craigsmith /483331/) | +4.5 | +4.2 | **-11.1** | 50% in 10 ms, full over 0.2 s |
| `bell_c_we500.wav` | 1950s Western Electric 500, brass bells (mycompasstv /456433/) | +4.2 | +4.3 | -17.7 | 50% in 2 ms |
| `bell_b_oma.wav` | a 1920s phone from the recordist's grandmother's house (MrOptimism /509743/) | +3.9 | +4.3 | -22.2 (most energy above 8 kHz) | 50% in 1 ms |
| `ring_a_synth_trill.wav` (v11b, now fallback) | electronic trill (Ferrettomato /383439/) | +4.7 | +3.3 | -6.8 | 18 ms to 90% |

The trill wins query A but is the "friendly electronic" sound the critic rejected; on the bell query it falls to last.
All three bells are recorded, none is a brand tune.

## Open question for the director (still open)

The critic's clock has the ring stop 0.6 s into the morning (M1 jerk, M2 upright at 11.6), which answers the v11.0
question (5 to 6 s of ring under the relief beat): the ring is gone before he looks round. If the picture brings back
a long morning hold before the grab, the old question returns: either he silences it within about 1 s of the cut
(my pick) or the ring drops 8 to 10 dB after the cut and sits in the room until the grab.

## Morning (S2), light mode

| Layer | File | Job | Level (under his normal speech) |
|---|---|---|---|
| Colony bed | `colony_morning.wav` | birds, crows, far scooters, the far hawker: the one bed | -22 to -25 dB under speech; up 3 dB in the opening wide right after the grab |
| Far bhajan | `bhajan_far_src.wav` processed as a neighbour's speaker (bandpass 300 Hz to 3.5 kHz, light saturation, short slap echo, from outside the window) | far music, panned toward the window | about 6 dB under the colony bed; never under a line at a level that competes |
| Cooker whistle | `cooker_whistle.wav`, one whistle (about 1 to 3.5 s or 12 to 14.5 s of the file) | the kitchen specific; also sets up Mummy in the kitchen | 12 to 15 dB under speech, through a wall, in a gap. Wall filter: gentle high shelf down and lowpass about 8 kHz, so the cooker's 5.7 to 6.3 kHz whistle tone survives (a 5 kHz lowpass leaves only hiss) |
| Kids' cracker | one bang from `crackers_diwali.wav` (6.2, 89.8, 101.6 or 192.0 s) | Choti Diwali, far | 12 to 15 dB under speech, in a gap, not on a punchline pause |

Order after the ring stops at 11.55 (each in a gap, none on a word, none in the beat after "Nani... ka number?"): the bed and the
bhajan come in on the cut at 10.95 (2-frame crossfade, no pre-lap); the cooker whistle at 12.2, in the first gap after the ring stops (it also reads as "ordinary
morning"); the cracker later, in the gap before Mummy's "Beta, utho!". The beat after "Nani... ka number?" (a story
turn) gets nothing new: only the bed.

## Loudness and checks

- **Reel target:** about -14 LUFS integrated, true peak -1 dBTP (ffmpeg `ebur128=peak=true`), one true-peak
  limiter on the bus, oversampled (as `mix_hook.py`: 192 kHz, `alimiter`), never used to fix balance.
- **The hook on its own will measure under -14** (v9.7 measured -15.6): it is mostly quiet with one hit, and the
  silence is the point. Do not raise the quiet parts to chase the number. The hook's own gates instead:
  - the ring is the loudest moment of the hook: 100 ms RMS at least 4 dB over thunder 2's crack (the critic's -8 vs
    -12) and in the phone band at least as much (the bell carries 1 to 4 kHz better than the thunder); it also lands
    47 dB over the silence before it, which is what makes it jump. If the phone band margin is under 4 dB, lower
    both thunders, never raise the ring past -1 dBTP;
  - the silence window (7.3 to 8.7) at or below -50 dBFS phone band, 100 ms RMS, and above digital zero; the bed must be gone within 2 frames of 7.30;
  - each thunder crack at least 12 dB over the bed under it (phone band, 200 ms); the bed rises steadily from -40 to -20 (no step except the flash dips);
  - the ring starts on the light-up frame (first strike within 10 ms of it); ring 1 to 4 rising -9 to -8; the ring's level after the cut equals before it.
- **Phone-speaker checks:** run `hook-test/measure_hook.py` on the muxed MP4 (phone band 250 Hz to 8 kHz); play the
  MP4 on a phone speaker at mid volume (not headphones): the creak, the gust, both cracks, the D3 roll and the ring must be heard, the
  ring must startle, the cracker and cooker must read as what they are; mono fold-down check (no wind or rain
  vanishing in mono); the ring's level after the cut equals before it (no jump on the picture cut).
- Then the reel-qa skill, and Sourabh hears the hook alone before it is joined.

## History: v11b ringtone pick (superseded by the bell above)

Three CC0 candidates in `media/sfx/hook-v11/ring/`, each built by `hook-test/make_ring_v11b.py` from its source's
first ring (1.0 s ring + 0.5 s gap, 8 cycles, 12 s, peak -1 dBFS). `earshot rank "loud phone ringtone breaking
silence at night, unsettling, sharp"` (z, built file):

1. **`ring_a_synth_trill.wav` (pick), z +4.7.** Ferrettomato's plain electronic phone ring (two tones, 1.45 and
   1.63 kHz, alternating fast): the harsh default-style trill. 81% of its energy sits in 1 to 4 kHz, the band a
   phone speaker plays loudest, so it cuts hardest on a phone; no brand tune.
2. `ring_c_cordless_close.wav`, z +4.3. A real cordless phone recorded close (SpliceSound). Softer attack (about
   80 ms to full): less of a jump.
3. `ring_b_old_digital.wav`, z +4.3. A real 80s/90s digital phone recorded in a room (IENBA). A warble at 750 Hz
   with only 35% of its energy in 1 to 4 kHz: thinner on a phone speaker, but the most "old phone in the dark"
   feel, a fit if the director wants Nani's era in the ring.

Not used: a cell phone recorded ringing on a table (trip2000, CC0, /52287/) ranked highest overall (z +4.9) but its
ring is a melody of unknown origin (likely a phone maker's tune): dropped on the brand rule. The marimba and
`ring_trill.wav` (ours, z +4.0) are retired.
