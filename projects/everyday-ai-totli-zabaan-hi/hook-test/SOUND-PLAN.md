# Reel 8 hook (S1): sound plan v1 (2026-11-02)

Mode: **sad**. No music in the hook, no whoosh, pop, sting or sticker sound, no footsteps. Real quiet sounds only.
Stems: `media/sfx/hook/` (built by `make_stems.sh`, licences in `SOURCES.md`, all CC0). Voices: `media/voice/hook/`
(`01` to `04`, see its `NOTES.md`). Research: `docs/research/sound-street-to-room.md`. The final mix waits for
locked voices and picture timing; this sheet is what the mix script implements.

## Place

- **Outside (S1-01, S1-02 to the glass):** evening, a Bengaluru layout street seen from the sky: independent houses,
  rain trees, light two-wheeler traffic, house crows settling on roofs, one far dog, the main road a low far wash.
- **Inside (from the glass):** her sick room, ceiling fan on, window shut, the street a dull bass wash through the
  glass. One bedroom IR (RT60 0.4 s, `make_ir()` from part 2's `sound-v3/build.py`) on her voice, his voice and all
  foley, so they sit in one room.

## Timeline (seconds from frame 0)

Cuts follow `board/konte.json` with one change, **S1-07 at 3.0 s instead of 2.1 s** (open question 1): Beta's picked
line has 2.64 s of speech and must play on his own shot.

| Cut | t |
|---|---|
| S1-01 | 0.00 to 1.50 |
| S1-02 | 1.50 to 2.80 |
| S1-03 | 2.80 to 4.00 |
| S1-04 | 4.00 to 5.00 |
| S1-04b | 5.00 to 6.10 |
| S1-05 | 6.10 to 6.60 |
| S1-06 | 6.60 to 7.10 |
| S1-07 | 7.10 to 10.10 (board: 9.20) |
| S1-08 | 10.10 to 11.10 |
| S1-09 | 11.10 to 13.20 |

**Level unit:** A = Beta's line (`04`) after its close chain, measured integrated over its own span. All levels below are
dB relative to A (short-term level of a layer while it plays; for hits, peak short-term). A is set to -14.5 LUFS.

### Voices

| t (in file) | Voice | Level | Chain (EVIDENCE C rows) | Notes |
|---|---|---|---|---|
| 0.00 | `01-mummy-beta1` ("be" 0.00 to 0.82, "ta" 1.13 to 1.85) | -10 | "inside a house, heard from outside": highpass 250, lowpass 2.2 kHz, house IR (RT60 0.6) wet 6 dB under dry, mono centre | the first sound of the reel; nothing starts before it. If a phone check loses the word, open the lowpass to 3 kHz before raising the level |
| 2.25 | `02-mummy-beta2` ("be" 2.25 to 3.07, "ta" 3.31 to 3.92) | -9 opening to -6 | starts with the same outside chain (lowpass 2.5 kHz); equal-power crossfade 2.40 to 2.85 into "across the room": highpass 120, bedroom IR wet 12 under | her voice opens as we cross the glass: the same curve as the street, inverted |
| 3.08 | `03-beta-chuckle` (0.58 s) | -8 | across the room: highpass 120, bedroom IR wet 12 under, panned 15 % toward his side of frame | first pulse in her break (3.07 to 3.31), second over the start of her "ta", as the board asks ("over her broken Be...ta") |
| 7.15 | `04-beta-haath` (speech 7.30 to 9.94) | 0 (A) | close: highpass 80, light compression (about 3 dB), bedroom IR wet 18 to 20 under, centre | dry and near; nothing new under it |

### Outside (S1-01 to the glass)

| t | Layer | Level | Filter / pan | Fades and rides |
|---|---|---|---|---|
| 0.00 | `amb-street-base` (bed: birds, light traffic) | -22 under her words, -19 in her gaps | stereo, pan width 70 % | fade in 0.00 to 0.25 under her first syllable (not before it); +2 dB over 0.0 to 1.5 (we descend toward the street) |
| 0.00 | `amb-mainroad-far` (bed: far wash) | -28 | lowpass 350 Hz (4th order), mono, 30 % right | constant; out with the glass sweep, gone by 3.3 |
| 0.00 | `amb-crows` (wide nature) | -24 at caw peaks | lowpass 5 kHz, stereo, slightly high in the mix (top of frame) | caws at 0.85 (gap A, in the clear), 1.23 and 2.02: ride -6 dB under each of her syllables, back up in gaps; -3 dB over 0.0 to 1.5 (we leave the roofs) |
| 0.00 | `sp-scooter` (specific) | -18 at the pass peak 0.97 | lowpass 3 kHz, mono, panning 40 % left to 20 % right over the pass | peak lands in gap A (0.82 to 1.13); its tail falls under the glass sweep |
| 1.86 | `sp-dog` (one far bark, 1.90 to 2.07) | -14 peak | lowpass 2.5 kHz, open-air reverb wet 6 under, 35 % left | lands in gap B (1.85 to 2.25), the only specific there; crows ridden -4 dB from 1.88 to 2.30 |

### The glass (S1-02, 2.30 to 2.80)

- One eased move on the whole outside bus: lowpass sweeps from 16 kHz to 700 Hz (exponential in frequency, sine
  ease in and out) and the level drops 12 dB, both over 2.30 to 2.80, timed to the frames where the window fills the
  screen and the camera passes the pane. **No glass sound, no whoosh:** the filter move is the transition.
- After 2.80 only `amb-street-base` stays outside, as the window wash; crows, main road, scooter and dog tails fade
  to silence by 3.3 (they are inaudible through glass anyway).
- Fan pre-laps under the move: `fan-air` from silence at 2.35 to its level at 2.95; `fan-tick` from 2.60.
- If the final camera keys move the pane frames, the whole window shifts with them (the sweep follows picture).

### Inside (from 2.80)

| t | Layer | Level | Filter / pan | Fades and rides |
|---|---|---|---|---|
| 2.80 on | window wash (`amb-street-base` continuing) | -34, -37 from 10.1, -38 from 11.1 | lowpass 700 Hz, then bedroom IR wet 10 under; panned 30 % toward the window's side of frame | glides only, no steps |
| 2.95 on | `fan-air` (tone bed) | -30; -32 under his line; -27 from 11.1 | mono centre, lowpass 5 kHz | a slow drawn wobble of plus or minus 1.5 dB, irregular periods 2.5 to 4 s (never a regular cycle) |
| 2.60 on | `fan-tick` (interesting mono) | -40 | highpass 400, mono, 10 % off centre | barely there; if it reads as a clock or machine on the phone, drop it, not the fan |
| 3.95 | `fx-catch-cloth` (her fingers find his) | -22 | bedroom IR wet 14 under | lands on the catch and the camera stop; after her "ta" ends (3.92) |
| 4.30, 4.68 | `fx-thumb-1`, `fx-thumb-2` (her thumb strokes twice) | -28, -30 | same | the second softer |
| 5.05 to 5.85 | `fx-pull-slide` (his fingers slide out) | -20 body | same; trim to 0.80 s, 0.15 s fade out | natural speed though picture is at 65 %: never time-stretched (it is pitched -1 semitone only) |
| 5.20, 5.52 | `fx-cord-tap-1`, `fx-cord-tap-2` (the coiled cord swings against the rail) | -24, -27 | same | the second duller and quieter |
| 5.85 to 6.10 | (her empty fingers held) | nothing new | | a cleared beat |
| 6.25 | `fx-clip-off` (button lifted from its clip) | -18 | same | |
| 6.28 to 6.60 | `fx-cord-rattle` (trimmed, fade out from 6.50) | -24 | same | ends by 6.60 so 6.60 to 6.80 is fan only |
| 6.55 to 6.78 | dip before the hit | fan, tick and wash -4 dB | | 0.2 s of near silence before the click (hook rule 0.2 to 0.5 s) |
| 6.80 | `fx-click` + `fx-click-rail` 5 ms later (plastic, then the metal rail) | -8 and -16 peak | close, bedroom IR wet 16 under | the loudest foley; stem level set on the stem, never by the limiter; layers recover over 6.80 to 7.20 |
| 10.10 to 11.10 | S1-08 | nothing new | | her fingers closing on the button stay silent (emotional face beat, sad-mode rule) |
| 11.10 to 13.20 | S1-09 | fan only, rising to -27 over 11.1 to 12.1 | | near silence; no hard stop at the end: Scene 2 decides the transition; for the hook-alone listen, a 0.5 s fade after 13.20 |

### Spotting list (visible causes with no sound, and why)

- His walk (S1-02, S1-03): no footsteps (rule, 2026-10-28).
- Her hand sliding a few centimetres on the rail before it curls (S1-03, about 3.6 to 3.9): no sound; it sits under
  her "ta" and the chuckle, and the catch at 3.95 carries the touch.
- His dismissive hand shrug (S1-07): no sound; a gesture in the air under his own line, and nothing goes under the line.
- The camera descent and dive: no wind or whoosh (sad mode); the perspective rides carry it.
- Blinks, her look up (S1-08), the half smile (S1-09): emotional holds, nothing new.
- His phone: silent (open question 6).

## Loudness and checks

- **Do not normalise the hook alone to -14 LUFS.** It is mostly near silence plus one loud line; loudnorm would lift
  the fan and the room into a hum. A (his line) sits at -14.5 LUFS; the hook alone will measure about -17 to -18 LUFS
  integrated by design. The -14 to -15 LUFS integrated target is measured on the joined reel. If the hook alone must
  read -14 to -15, raise her calls and the room 2 to 3 dB first, never through loudnorm.
- True peak at most -1.5 dBTP on the final MP4 after AAC (meets the brief's -1 and the skill's -1.5 to -2).
  No 3 s window louder than -10 LUFS short-term. Pre-limiter peak at most 3 dB over the ceiling.
- Before any reviewer: phone sim and mono fold (EVIDENCE C), both "Be...ta" words understood; the mute-the-voices
  test (a world still goes on); no outside specific peaks on any of her syllables; the fan does not read as a machine.

## What the mix script must do

Write `hook-test/sound/mix_hook.py` on the part 2 path (`projects/everyday-ai-mummy-birthday-2-hi/video-p2/sound-v3/build.py`:
`make_ir()`, the `ff()` chain runner), not `scripts/build_mix.py` as is (its limiter, single-pass loudnorm and looping are
the known flaws in `sound-mix`). It must:

1. Read every placement above from one cue file (`hook-test/sound/cues-v1.json`), never edited in place; a new mix is
   a new cue file.
2. Place each stem at its time with gain, pan, fixed filters and edge fades (no pops: at least 5 ms on every edge).
3. Render two chains for her line 2 and equal-power crossfade them over 2.40 to 2.85.
4. Build the outside bus and apply the time-varying lowpass and gain sweep (process in short overlapping blocks or
   render a few static filter states and crossfade them; no zipper noise).
5. Draw the rides (street, crows, fan wobble, duck under his line, the pre-click dip) as gain curves with smooth
   shapes, never steps.
6. Bedroom IR (RT60 0.4 s) on her inside voice, his voice and all foley at the wets above; house IR (0.6 s) on her
   outside voice.
7. Bus: optional glue compression (2:1, at most 2 to 3 dB), 4x oversampled limiter at -1.5 dBTP, attack 1 ms,
   release 150 ms.
8. Print a QA note: integrated, short-term max, true peak, worst gain reduction, and the level of each layer under A.
9. Export the mono-safe stereo 48 kHz WAV for the render, plus stems (voices, outside, inside, foley) for fixes.

## Open questions

1. **S1-07 is 2.1 s; Beta's picked line has 2.64 s of speech** (the 1.1x alternate still 2.41 s). The plan assumes
   S1-07 at 3.0 s (speech ends 9.94, 0.16 s before her reaction shot; the hook becomes 13.2 s). The other path,
   starting his line inside S1-06, puts a voice over the click.
2. Her line 2 starts at 2.25 (inside S1-02) so the dog has a gap and her "ta" ends before the catch at 3.95. Picture
   must keep the catch at about 3.95 and the camera stop at 4.0.
3. The chuckle over her "ta" (as the board asks) needs an ear check that both stay clear.
4. `fan-air` reads Vehicle 0.22 on AST (broadband air); no fan file scored as a clean fan class. Needs an earshot
   or listen check against "machine"; fallback: lower it 3 dB and let `fan-tick` and the wash carry the room.
5. Window side of frame in the final room plate sets the wash pan (currently "toward the window").
6. His phone stays silent (his chuckle carries it); a faint phone video under the chuckle could read comic.
7. Pressure cooker and temple bell are built as alternates but left out: two short gaps already hold a crow, a
   scooter and a dog under her calls.
8. Stems come from Freesound HQ previews (Ogg, about 192 kbps), not the original WAVs (those need a login): fine on
   a phone, worth swapping if Sourabh logs in.
9. **Opening loudness.** Her first call at A-10 (about -24.5 LUFS) in a 250 Hz to 2.2 kHz band, over a street at
   about -36, is the first 2 s of the reel: on a phone speaker it may read as "no sound" before the hook word lands.
   Candidate A-7 to A-8 for line 1 with the same chain; decide on a real phone at normal volume (Sourabh's call).

## Decisions (Claude, 2026-11-02, Sourabh away)

1. S1-07 = 3.0 s (konte updated); hook 13.2 s.
2. Picture keeps the catch at about 3.95 s and the camera stop at 4.0 s.
3. Chuckle over her "ta": keep, the sound reviewer judges clarity; if masked, move the chuckle 0.3 s later.
4. Fan: use it with the fallback ready (-3 dB, fan-tick and wash carry the room) if the reviewer hears a machine.
5. Wash pan: toward the window side of the final room plate (the window is behind the camera after the dive: centre-rear, keep it near centre).
6. Phone stays silent.
7. Cooker and temple bell stay out.
8. HQ previews are fine.
9. Opening loudness: her first call at A-7 (audible on a phone speaker from frame 0; the hook word must land). Hook preview integrated about -16 LUFS; the joined reel goes to -14 to -15.
