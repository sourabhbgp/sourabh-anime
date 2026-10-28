# hook-v11 sound sources (2026-10-28)

Every file below is **CC0 or public domain**: no caption credit is needed. Only CC0, PD (and CC BY with a caption
credit) are allowed; CC BY-SA files (for example the Commons street-vendor recordings by Subhashish Panigrahi) were
skipped on purpose, as were BBC SFX and BigSoundBank. No ElevenLabs sound.

Originals are in `src/` (git-ignored). The working copies next to this file are the same audio converted to 48 kHz
24-bit WAV, untrimmed (the picture is not timed yet). Licences were read on each Freesound page (licence box) and
from the Commons API `extmetadata` on 2026-10-28. "AST" = the MIT AST AudioSet classifier check the reel-sound skill asks for.

**Quality gap:** Freesound only gives the original WAV/FLAC after a login; these are Freesound's `-hq` previews
(Ogg Vorbis about 192 kbps, 128 to 140 kbps for some). Fine for beds and far layers; if a close sound (the door creak)
sounds lossy on headphones, the original needs a Freesound login (Sourabh's call).

## Night (S1)

| Working file | Source (in `src/`) | Author | Licence | Page | AST / notes |
|---|---|---|---|---|---|
| `door_creak_a.wav` (8.5 s) **first pick** | `door_840331.ogg` | Robo9418 | CC0 | https://freesound.org/s/840331/ | "Old wooden door from a closet, creaking very slow". AST: Creak 0.39. Creak from 0 to 6.35 s, then small ticks |
| `door_creak_b_long.wav` (151 s) | `door_125310.ogg` | alienistcog | CC0 | https://freesound.org/s/125310/ | "Wooden door with rusty hinges opened and closed very, very slowly", mic very close. Long creak runs 17.5 to 28.1 s and 29.5 to 41.9 s (AST: Creak at 20 to 40 s). Use for a longer swing |
| `door_creak_c.wav` (8.5 s) | `commons_Squeaky_door.ogg` | leonmire | Public domain | https://commons.wikimedia.org/wiki/File:Squeaky_door.ogg | AST: Door 0.68. Alternate |
| (not converted) | `door_637484.ogg` | kyles | CC0 | https://freesound.org/s/637484/ | "door wood creak open slow", 11.7 s. Alternate |
| (not used) | `commons_Squeaky_door_hinge.ogg` | MKFI | Public domain | https://commons.wikimedia.org/wiki/File:Squeaky_door_hinge.ogg | a metal storage-locker hinge, not wood; AST read it as a cat |
| `wind_window_a.wav` (51.7 s) **first pick** | `wind_567356.ogg` | TRP | CC0 | https://freesound.org/s/567356/ | "Cold winter wind from window, little gusts", tags howl, moan, inside. AST does not confirm wind (reads broadband wind as "Vehicle"; AudioSet's wind class is mostly mic rumble): **ear check needed** |
| `wind_window_b.wav` (40.5 s) | `wind_331527.ogg` | DAVESTALKER | CC0 | https://freesound.org/s/331527/ | "Wind whistling thru a sliding window that doesn't seal well, 30 mph+, higher gusts at 15 s". Has a tonal whistle (AST "Bird" from 15 s): use only if the whistle does not read as a bird |
| (not converted) | `wind_577339.ogg`, `wind_623604.ogg`, `wind_352721.ogg` | TRP; khenshom; joseph.larralde | CC0 | https://freesound.org/s/577339/ , /623604/ , /352721/ | alternates: strong gusts at a window (AST: ocean-like, steady); strong wind heard indoors (iPhone); soft gusts on a stormy night (quiet, -45 dBFS) |
| `rain_glass_a.wav` (58 s) **first pick** | `rain_669486.ogg` | xkeril | CC0 | https://freesound.org/s/669486/ | "Interior perspective of rain hitting my closed windows, drops on the glass". AST: Rain / Rain on surface / Inside, small room from 10 s on (0 to 10 s has a bird: skip it) |
| `rain_glass_b.wav` (81.7 s) | `commons_Rain_against_the_window.ogg` | cori | Public domain | https://commons.wikimedia.org/wiki/File:Rain_against_the_window.ogg | AST: Rain on surface 0.36. First 10 s has a rumble (AST: thunder): skip it. Mono 128 kbps origin |
| thunder (already owned) | `../hook-v2/thunder1.wav` to `thunder5.wav` | stephan (pdsounds.org) | Public domain | https://commons.wikimedia.org/wiki/File:Storm_thunderbolts.ogg | five different cracks of one PD storm (see `../hook-v2/CREDITS.md`); reuse, nothing new downloaded |

## The ring (S1 to S2)

| Working file | Source | Licence | Notes |
|---|---|---|---|
| `ring_marimba.wav` (12 s, 6 cycles) **first pick** | synthesized by `hook-test/make_ring_v11.py` (ours) | ours, no licence needed | An **original** 6-note marimba-like phrase (modal synthesis, mallet click, 2 ms attack): the "modern smartphone" sound. 1.6 s phrase + 0.4 s gap per cycle. Notes 622 Hz to 1.24 kHz with partials to 11 kHz. AST: Ringtone 0.30 (top) on the first cycle. Not Nokia, not iPhone Opening/Marimba, not Samsung Over the Horizon |
| `ring_trill.wav` (12 s, 6 cycles) | synthesized, same script | ours | A generic electronic phone trill: 1.2 / 1.5 kHz alternating at 16 Hz, 1 s on, 1 s off, 3 ms attack. AST: Telephone 0.48, Telephone bell ringing 0.26. Reads "a phone" with no doubt; less "smartphone" |
| (not used) | `ring_528111.ogg` (fspera, CC0, https://freesound.org/s/528111/), `ring_77166.ogg` (7by7, CC0, /77166/), `ring_379416.ogg` (fennelliott, CC0, /379416/) | CC0 | Kept in `src/` for comparison only. 77166 was "recorded for a stage play" (provenance of the tune unknown); recorded ringtones can carry a phone maker's melody even when tagged CC0, so our own synthesized ring is the clean route |

## Morning (S2)

| Working file | Source (in `src/`) | Author | Licence | Page | AST / notes |
|---|---|---|---|---|---|
| `bhajan_far_src.wav` (19.8 s) | `bhajan_191450.ogg` | amalapo | CC0 | https://freesound.org/s/191450/ | "Song welcoming the onset of Diwali", a woman singing on the Ganges bank (unaccompanied). To be made a far neighbour's speaker: bandpass about 300 Hz to 3.5 kHz, slight saturation, short slap, far down. AST: singing / speech |
| `temple_bells.wav` (8.9 s) | `bells_271627.ogg` | LoopUdu | CC0 | https://freesound.org/s/271627/ | Bells for prayers at two Hindu temples (Brickfields, Kuala Lumpur). AST: Bell 0.40. Alternative or partner to the bhajan, far |
| `cooker_whistle.wav` (32.5 s) | `cooker_536520.ogg` | Jibanshil | CC0 | https://freesound.org/s/536520/ | Pressure-cooker whistle (its tags also say tin-whistle, so checked): AST Hiss / Steam on every whistle; spectrum shows the cooker's tonal shriek at 5.7 to 6.3 kHz over hiss, the real thing. Whistles at about 1 to 3.5 s, 6.5 to 7.5 s, 12 to 14.5 s, 23 to 28 s. A voice at about 19 and 31 s: avoid those |
| (not used) | `cooker_700317.ogg` | Manindhra_D | CC0 | https://freesound.org/s/700317/ | residential ambience said to hold a cooker whistle; very quiet (-56 to -70 dBFS) and no whistle found |
| `cracker_single.wav` (2.3 s) | `cracker_609588.ogg` | unfa | CC0 | https://freesound.org/s/609588/ | one close firecracker bang (AST: whip / burst, pop): too close for "distant"; use filtered and far down, or prefer the Diwali file |
| `crackers_diwali.wav` (326 s) **first pick for crackers** | `crackers_712284.ogg` | prospekt42 | CC0 | https://freesound.org/s/712284/ | "Mid-distant fireworks in an urban residential neighbourhood in Thane, Maharashtra, around Diwali" (night, but single bangs lift out cleanly). AST: Firecracker. Clean single bangs at 6.2, 89.8, 101.6, 192.0 s (others at 27.9, 46.9, 59.8 s, quieter) |
| `colony_morning.wav` (111 s, mono) **the colony bed** | `colony_404900.ogg` | seventhsamurai | CC0 | https://freesound.org/s/404900/ | "Exterior ambiance at 7:30 am in a residential neighbourhood in Bangalore: some birds, light passing vehicles, vendor shouting at a distance". AST: crows, birds, vehicles, speech. **This one layer is birds + colony + the far hawker**: do not stack another bed doing the same job. The vendor call is to be found by ear (speech flagged near 8, 28, 46, 68 to 72, 90 s); one horn near 78 s: avoid |
| `birds_balcony.wav` (88 s) | `birds_508976.ogg` | SoundEnsemble (Piotrek Zyla) | CC0 | https://freesound.org/s/508976/ | Morning birds from a hotel balcony in Jaipur (doves, chirps; an owl-like hoot near 60 to 70 s: skip). Only if the colony bed needs more birds on the wide |

Search notes: Commons and Freesound CC0 have no clean recorded "bhajan from a neighbour's loudspeaker"; the
singer recording above, processed as a far speaker, is the closest free match. Gemini Lyria (allowed for music,
instrumental only) cannot make a sung bhajan. No CC0 hawker call alone was found; the colony bed carries one.

## Music bed (S1 only), `music/` (added 2026-10-28)

All three are **Freesound CC0** (licence box checked on each page): no caption credit, and none is in Instagram's or
YouTube's Content ID catalogue the way Kevin MacLeod tracks are. None of the IDs appears in any earlier reel's notes
(searched every `freesound.org/s/` link in projects, docs, campaigns, brand). No Kevin MacLeod track is used, so the
YouTube intro's "Disquiet", "Promises to Keep" and its "Not reused" list are untouched. Working files are 20 s
extracts at 48 kHz 24-bit stereo; full previews in `music/src/`.

`earshot rank "slow dark horror drone, low strings, suspense, no melody, no drums"` (z-scores; whole files / extracts):

| Working file | Source | Author | Licence | Page | earshot z (file / extract) | Measured |
|---|---|---|---|---|---|---|
| `bed_a_tension_amb.wav` (20 to 40 s of the source) **first pick** | `tension_amb_617518.ogg` (233.5 s) | neilraouf | CC0 | https://freesound.org/s/617518/ | +3.5 / **+4.2** ("dark and tense music") | a slow natural rise: -38 dBFS at 20 s to -29 at 36 s, the centre of the sound falling from 530 Hz to 310 Hz as it rises (it gets darker and bigger), no onsets (no hits, no notes) |
| `bed_b_tension_drones.wav` (0 to 20 s) | `tension_drones_368146.ogg` (258 s) | Vospi | CC0 | https://freesound.org/s/368146/ | +3.5 / +3.6 ("ambient synth pad") | a steady low drone, -22 dBFS, centre about 280 to 300 Hz, no onsets; no built-in rise (the swell would be our gain only) |
| `bed_c_dark_strings.wav` (4 to 24 s) | `dark_strings_448216.ogg` (99.7 s) | Magmi.Soundtracks | CC0 | https://freesound.org/s/448216/ | +3.1 / +3.4 ("ambient synth pad") | "dark cello music" made in FL Studio: steady -16 dBFS, brighter (centre about 1 kHz); a sampled-cello line may read as a tune: ear check for melody |

Downloaded, not kept as candidates: `drone_suspense_130982.ogg` (reacthor, CC0, /130982/: one synth note B, reads
as "deep sub bass", nothing under 100 Hz survives a phone) and `cello_drone_465558.ogg` (carrieedick, CC0, /465558/:
a cello edited into a drone but it pulses every 18 s with a fresh bow attack, "singing bowl" to earshot). Skipped:
"Cellos Destroyed and Droned with Paulstretch" (/195850/), made from a recording of a Scelsi piece, so its CC0 is
doubtful.

## Ringtone v11b, `ring/` (added 2026-10-28; Sourabh rejected the marimba on v11.0)

All Freesound CC0 (licence box checked on each page), no caption credit; full previews in `ring/src/`. Working files
are made by `hook-test/make_ring_v11b.py` (first ring trimmed to 1.0 s + 0.5 s gap, 8 cycles, 48 kHz 24-bit mono).
earshot z for "loud phone ringtone breaking silence at night, unsettling, sharp": source file / built file.

| Working file | Source | Author | Licence | Page | earshot z | Notes |
|---|---|---|---|---|---|---|
| `ring_a_synth_trill.wav` **pick** | `ring_synth_383439.ogg` (10 s) | Ferrettomato | CC0 | https://freesound.org/s/383439/ | +4.5 / **+4.7** | "A simple electronic phone ring made in the Hybrid 3 synthesizer": 1.45 / 1.63 kHz trill, 1.53 s rings every 2.5 s in the source; 81% of energy in 1 to 4 kHz; no brand tune |
| `ring_c_cordless_close.wav` | `ring_cordless_close_369846.ogg` (23 s) | SpliceSound | CC0 | https://freesound.org/s/369846/ | +4.3 / +4.3 | real cordless electronic phone, close; 80 ms attack |
| `ring_b_old_digital.wav` | `ring_old_digital_828203.ogg` (9.8 s) | IENBA | CC0 | https://freesound.org/s/828203/ | +4.7 / +4.3 | real 80s/90s digital phone (H4n, MKH 50), 750 Hz warble, thin on phones |
| (not used) | `ring_cell_vibrate_52287.ogg` | trip2000 | CC0 | https://freesound.org/s/52287/ | +4.9 | cell phone on a table with vibrate; its ring is a melody of unknown origin (possibly a phone maker's tune): dropped |
| (not used) | `ring_office_450042.ogg`, `ring_cordless_beeps_637748.ogg` | kyles | CC0 | https://freesound.org/s/450042/ , /637748/ | +4.1, +4.6 | office phone (only 24% in 1 to 4 kHz, slow attack); cordless beeps (one 1.2 s beep every 6 s) |
| (copy) | `ring_trill_ours.wav` | ours (`make_ring_v11.py`) | none needed | | +4.0 | ranked last; retired with the marimba |

## Ring v11.2: recorded telephone bells, vibration buzz, bangles, `ring/` (added 2026-10-28, horror critic's notes)

All Freesound CC0 (licence box checked on each page), no caption credit; previews in `ring/src/`. Built by
`hook-test/make_ring_v11c.py`: double ring "trrring trrring" (0.4 s ring, 0.2 s gap, 0.4 s ring, 0.8 s gap; 4 cycles,
7.2 s), each ring a different piece of one bell burst, starting on a strike, 25 ms damp at the end, peak -1 dBFS.
earshot z: query A "loud phone ringtone breaking silence at night, unsettling, sharp" / query B "old telephone metal
bell ringing, harsh, in a dark room".

| Working file | Source | Author | Licence | Page | earshot A / B | Notes |
|---|---|---|---|---|---|---|
| `bell_a_room.wav` **pick** | `bell_room_483331.ogg` (40.4 s, 7 rings) | craigsmith | CC0 | https://freesound.org/s/483331/ | +4.5 / +4.2 | "Old mechanical telephone. Seven rings. In room." Phone-band RMS of ring 1: -11.1 dBFS (best of the bells by 6 dB+) |
| `bell_c_we500.wav` | `bell_we500_456433.ogg` (60.5 s) | mycompasstv | CC0 | https://freesound.org/s/456433/ | +4.2 / +4.3 | 1950s Western Electric 500, brass bells; sharpest strike (50% in 2 ms); the preview decodes over 0 dBFS (+2.6), so the original may be clipped: ear check |
| `bell_b_oma.wav` | `bell_oma_509743.ogg` (11.7 s) | MrOptimism | CC0 | https://freesound.org/s/509743/ | +3.9 / +4.3 | a 1920 to 1930 phone from the recordist's grandmother's house; most energy above 8 kHz, thin on phones |
| (not built) | `bell_gpo746_435578.ogg` | dangale | CC0 | https://freesound.org/s/435578/ | | UK GPO 746, a real double ring, but recorded "in another room" and quiet (-28 dBFS peak): wrong perspective for a phone on his pillow |
| (not built) | `bell_largeroom_870608.ogg` | CHallSmith | CC0 | https://freesound.org/s/870608/ | | classic bell in a large room, slow 110 ms rise |
| `vibrate_run.wav`, `vibrate_pulse.wav` | `vibrate_soft_69585.ogg` (16.7 s) | JamesOC | CC0 | https://freesound.org/s/69585/ | | Sony Ericsson W300i buzzing in vibrate mode "against a soft surface" (a pillow stand-in); 0.55 s pulses every 1.05 s; highpass 120 Hz |
| (alternate) | `vibrate_349483.ogg` | ThePacifist | CC0 | https://freesound.org/s/349483/ | | two 1.5 s buzzes, harder surface |
| `bangles_clink.wav` (optional beat) | `bangles_churaa_646777.ogg` (0.84 s) | pbimal | CC0 | https://freesound.org/s/646777/ | | "glass bangles jingle together" (churaa); one short clink |

Not used: `Bangles.wav` (breglad15, /175435/) is **CC BY**, not CC0, and was already Nani's bangles in the
diwali-safai reel; the CC0 churaa is used instead.

## Footsteps and a second clink, v11.3 (added 2026-10-28)

All Freesound CC0, no caption credit; previews in `steps/src/` and `ring/src/`; cut by `hook-test/make_steps_v11.py`.

| Working file | Source | Author | Licence | Page | Notes |
|---|---|---|---|---|---|
| `steps/step_01..14.wav` **pick** (use 01, 02, 04, 06, 13, 14) | `steps_ceramic_530579.ogg` (90.7 s) | qdo | CC0 | https://freesound.org/s/530579/ | "barefoot walking on ceramic tiles", Zoom H6; soft thuds, centre 1.2 to 2.5 kHz. earshot ("a single bare foot step on a tile floor"): step_01 +3.6 strong; 14, 06 plausible. Steps 03, 05, 10 hold a voice or rustle (earshot "man speaking"): do not use |
| `steps/alt_slap_01..06.wav` | `steps_tile_slow_197403.ogg` (33.5 s) | SpliceSound | CC0 | https://freesound.org/s/197403/ | "Footsteps, Tile, Male Barefoot, Slow Pace"; very clean but slappy (centre 8 to 10 kHz, earshot hears "high heels"): alternate |
| (not cut) | `steps_tile_444619.ogg` | vintage2005 | CC0 | https://freesound.org/s/444619/ | barefoot steps on tile, very quiet (-45 dBFS) |
| `ring/bangles_clink_far.wav` | `bracelets_491749.ogg` (13.5 s), clink at 3.76 s | _lourii | CC0 | https://freesound.org/s/491749/ | glass bead bracelet and a crystal bracelet moving: the far clink |
| voice (owned) | `media/voice/hook/ghost-beta.wav` | Nani's cast voice (ElevenLabs) | ours | | the v10 hook whisper "Beta...", 0.95 s, reused |
