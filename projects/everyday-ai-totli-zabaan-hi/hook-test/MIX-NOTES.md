# Hook S1 audio mix v1 (2026-11-02, Sourabh away; nobody has listened yet)

Build: `.venv-voice/bin/python hook-test/mix_hook.py [cues.json] [--no-whisper]` (run from the project folder).
Input placements: `hook-test/cues-v1.json` (never edit in place; v2 = a new cue file). Plan: `SOUND-PLAN.md`.
Outputs in `hook-test/render/`: `hook-audio-v1.wav` (13.2 s, 48 kHz 24-bit stereo), `stems/` (voices, outside, inside,
foley, plus pre-limiter; all pre-limiter, they sum to the pre-limiter mix), `hook-audio-v1-cues.json` (every event for
the picture builder), `hook-audio-v1-qa.txt` / `-qa.json` (the printout below), `check-phone.wav`, `check-mono.wav`,
`listen-hook.html` (local page: mix, each stem, phone and mono checks, live cue table).

## What the script does

- Path of part 2 (`sound-v3/build.py`: `make_ir()`, `ff()`), not `scripts/build_mix.py`. No loudnorm, no loops (every
  bed is longer than its window), no music, no whoosh or glass sound.
- Levels are set relative to A = Beta's line 04 integrated over 7.30 to 9.94. Beds are calibrated by integrated
  loudness while playing, hits by momentary (400 ms) max, each with its room wet included. Room wet is measured: the
  wet path is scaled to sit exactly X dB under its dry path (bedroom IR RT60 0.4, house 0.6, open air 1.1 for the dog).
- Voices: 01 at 0.00 (hp 250, lp 2.2 kHz, house IR 6 under); 02 at 2.25 rendered through the outside chain (lp 2.5 kHz)
  and the across-the-room chain (hp 120, bedroom IR 12 under), crossfaded 2.40 to 2.85; chuckle 03 at 3.08 (across
  the room, 15 % right); 04 at 7.15 close (hp 80, 2:1 compression, bedroom IR 19 under, centre).
- Outside bus: street bed (ridden +3 dB in her gaps, +2 over 0 to 1.5), far main road (lp 350 Hz 4th order), crows
  (ridden -6 under her syllables, -3 over 0 to 1.5, -4 under the dog), scooter (pass peak 0.97 in gap A, panned 40 %
  left to 20 % right, ridden -4 under her syllables), dog bark at 1.90 in gap B. The glass: the whole outside bus goes
  through a time-varying lowpass, 16 kHz to 700 Hz (4th order, exponential in frequency, sine ease) and -12 dB over
  2.30 to 2.80, done as an STFT magnitude mask (zero-phase, no zipper). Specifics fade out by 3.30; the street stays as
  the window wash (A-34, gliding to -37 at 10.1, -38 at 11.1) with the bedroom IR fading in over the same 0.5 s.
- Inside: fan air from 2.35 (full by 2.95) at A-30 with a seeded wobble of +-1.5 dB on irregular 2.5 to 4 s knots,
  -2 dB under his line, rising to A-27 over 11.1 to 12.1; fan tick at A-40 from 2.60.
- Foley: every hit placed so its transient (first sample within 20 dB of its peak) lands on the cue time; the pull
  slide and cord rattle are placed by their start. Bedroom IR 14 under (click and rail 16 under).
- Pre-click dip: fan, tick and window wash -4 dB over 6.55 to 6.78, back over 6.80 to 7.20. 6.60 to 6.80 is fan only.
- Bus: no glue compressor (not needed: the limiter does 1 dB); 4x oversampled `alimiter` at -2.0 dBFS, attack 1 ms,
  release 150 ms; its 1 ms lookahead trimmed (48 samples, final vs pre-limiter lag checked 0).
- End: 0.3 s fade 12.9 to 13.2 inside the 13.2 s (file length = picture length). Head: no fade on the mix; her voice
  is sample 0 (speech from 0.08), the street fades in under it over 0.25 s.

## Key sync points (from `hook-audio-v1-cues.json`)

her calls 0.00 and 2.25 (speech 2.38); scooter peak 0.97; dog 1.90; glass 2.30 to 2.80; chuckle 3.08; catch 3.95;
thumbs 4.30, 4.68; pull 5.05 to 5.85; cord taps 5.20, 5.52; clip 6.25; rattle 6.28 to 6.60; **CLICK 6.800** (rail
6.805); his line 7.15 (speech 7.30 to 9.94). Each voice event carries `phrases` in mix time for lip flap (his line:
7.34 to 8.31, 8.58 to 9.16, 9.41 to 9.90).

## Numbers (final WAV)

| Check | Result | Target |
|---|---|---|
| Integrated | -16.7 LUFS (after AAC 192k: -16.7) | about -16 |
| Short-term max | -14.5 LUFS | under -10 |
| True peak | -2.0 dBTP (after AAC 192k: -2.0) | under -1.5 |
| Pre-limiter peak | -0.9 dBFS, 1.1 dB over the ceiling | at most 3 over |
| Worst limiter gain reduction | 1.0 dB at 6.80 (click), 0.5 at 9.75 (his line) | small |
| Line 01 far | A-5.8, bed under it A-18.9: 13.1 dB over the bed (phone sim 18.7) | |
| Line 02 closer | A-4.3, bed A-26.8: 22.5 dB over (phone 25.2) | |
| Chuckle | A-9.1, bed A-26.4: 17.2 dB over (phone 26.6) | |
| Line 04 (A) | -14.0 LUFS, bed A-29.6 (phone 33.7 over) | room 25 to 35 under |
| Mono fold | L/R correlation 0.95; loudness change on fold: mix -0.1, outside -0.5, others 0 to -0.1 dB | mono-safe |
| Whisper (dry / mix / mono / phone) | line 1: beTA / berTA / berTA / beTA; line 2: beTA in all four; line 4: all seven words in all four | words survive |
| Specifics on her syllables | scooter A-26 / A-24 under line 1 (its peak sits in the gap at A-19.5), dog none, crows A-33 at most | no peaks on words |

## Changes from the plan (and why)

1. **A = -14.0, not -14.5; line 1 A-6 (Decision 9 said A-7); line 2 A-6 opening to A-4 (plan: -9 to -6).** At the plan
   levels the hook measured -17.3 LUFS; the brief asks about -16 and the plan says lift her calls before anything else.
   Line 2 also had to start no quieter than line 1, or the "closer" call would read farther. Still short of -16 by 0.7:
   more would push her weak calls up to his close level.
2. **Line 2 crossfade is equal-gain (raised cosine), not equal-power.** The two chains are the same take, so an
   equal-power law summed to +3 dB mid-fade (first run: line 2 at A-3.4).
3. **Click at A-9.7, not A-8.** The click file's peak is far above its body (crest about 25 dB). At A-8 its stem peak was
   +3.1 dBFS; it is limited on its own stem to -1.0 dBFS (0.5 ms lookahead, 10 ms release), which costs 1.7 dB of
   momentary level. It is still the loudest foley by 8 dB.
4. **Scooter ridden -4 dB under her syllables** (not in the plan): its pass is broad, and its tail sat 13 dB under her
   "ta" at 1.13.
5. **Street bed is mono** (the stem file and the source are mono; SOURCES says stereo). Kept at centre, no fake width.
   The width comes from the crows (true stereo, M/S width 0.8) and the pans of road, scooter and dog.
6. **Tail:** 0.3 s fade at 12.9 to 13.2 inside the picture length (brief), not 0.5 s after 13.2 (plan), so the WAV and
   the 13.2 s picture are the same length. Scene 2 decides the real join.
7. Script path `hook-test/mix_hook.py` and cue file `hook-test/cues-v1.json` (brief), not `hook-test/sound/` (plan).

## Doubts for the reviewer (listen in this order)

1. **Line 1 at frame 0.** Far and band-limited (250 Hz to 2.2 kHz) at A-6 over a street at A-19. Whisper hears "berTA"
   in the mix (dry: "beTA"), "beTA" on the phone sim. If it reads as "no sound" on a phone, open the lowpass to 3 kHz
   before raising the level (plan).
2. **The glass move (2.30 to 2.80):** the outside stem falls from -26.3 LUFS (1.9 to 2.3, dog included) to -43.2 (2.85 to 3.3), about 17 dB in 0.5 s
   (lowpass plus -12 dB). It may feel abrupt;
   a slower tail (2.30 to 3.0) is the first fix.
3. **Chuckle over her "ta"** (Decision 3): Whisper still hears "beTA" in the mix, but nobody has heard the overlap. If
   it masks her, move the chuckle 0.3 s later (cue file v2).
4. **Fan as a machine** (open question 4): fan-air is broadband air (AST Vehicle 0.22). Fallback ready: set
   `fallback_db` to -3 in a v2 cue file.
5. **The window wash after 10.1** measures A-40 (target -37): the recording itself gets quieter there; it is left as the
   natural ebb (glides only, no step).
6. **Foley timing:** placed on the konte times in the plan; the picture builder must put the catch at 3.95, the click at
   6.80 (inside S1-06, not on its cut at 6.60) and the rest per the cue JSON, or the cue file moves.
7. Nothing was judged by ear: every number above is a meter or Whisper. Real-phone pass still owed (sound-mix skill).

## v2 (2026-11-02): the 5 fixes of `reviews/sound-r1.md`

Build: `.venv-voice/bin/python hook-test/mix_hook.py hook-test/cues-v2.json`. Outputs `render/hook-audio-v2.wav`,
`render/hook-audio-v2-cues.json`, `render/hook-audio-v2-qa.txt`. `render/stems/`, `check-phone.wav` and
`check-mono.wav` now hold v2 (v1 stems rebuild from `cues-v1.json`). Everything else is v1 unchanged.

| Fix | Change in `cues-v2.json` | Result |
|---|---|---|
| 1 window hole | fan-air from 2.30, full by 2.70 (was 2.35 to 2.95); fan-tick from 2.50, full by 2.80. Sweep kept at 2.30 to 2.80 | phone-band (300 Hz to 8 kHz) bed floor over 2.25 to 3.30: **-51.0 dBFS** at 2.60 (review target not below -52; v1 -61.1) |
| 2 line 1 consonant | lowpass 2.2 to **3.0 kHz**, hp 250 and level kept; street bed highpass 60 Hz (2nd order) | Whisper line 1: dry / mix / **mono** / phone = beTA / beTA / **beTA** / beTA (v1 mix and mono: berTA). Line 1 A-5.8, 12.6 dB over its bed |
| 3 catch | highpass 120 Hz (4th order), A-22 to **A-18** | A-18.0 full band; 300 Hz to 8 kHz band A-19.6 (review floor A-20: passes, just). No source swap |
| 4 pull slide | lowpass 5 kHz (2nd order), A-20 to **A-23** | A-23.0 |
| 5 fan tick tone | notch 3127 Hz -18 dB (Q 6) and 5780 Hz -12 dB (Q 4) on fan-tick (the review's -10 / -6 left the 3.1 kHz tone 7.6 dB over its neighbours; the measured peak is 3127 Hz, 3100 to 3141) | inside stem: 3.1 kHz tone 3.7 dB over neighbours (v1 7 to 10); 5.76 kHz still 7.1 dB, likely fan-air's own content |

v2 numbers: integrated **-16.7 LUFS** (AAC 192k -16.7), short-term max -14.5, true peak **-2.0 dBTP** (AAC -2.1),
pre-limiter peak -0.9 dBFS (1.1 over), worst limiter 1.1 dB at the click, mono fold -0.1 dB (correlation 0.95), his
line all words on mono and phone, line 2 beTA in all four, room under his line A-29.5. Phone sim (500 Hz chain): lines
over the bed +19.2 / +24.2 / +26.5 / +33.8 dB.

v2 doubts: the catch only just clears the phone floor (swap for a skin or sheet source with 2 to 4 kHz content if the
real-phone pass loses it); fan-tick is the first thing to drop if the room reads as a machine. The in-script "phone
sim foley" lines fold a centred stereo hit with 0.5 L + 0.5 R, so they read about 3 dB under the band-only figure above.
Still owed: a real-phone pass at normal volume.

## v3 (2026-11-02): Mummy re-voiced as struggling stroke speech

Build: `.venv-voice/bin/python hook-test/mix_hook.py hook-test/cues-v3.json`. Outputs `render/hook-audio-v3.wav`,
`render/hook-audio-v3-cues.json`, `render/hook-audio-v3-qa.txt`; `render/stems/` and the check files now hold v3.
Everything else is v2 unchanged (all five review fixes kept, same distance chains and levels).

- **Voices:** `01-mummy-beta1-v2.wav` (2.32 s) at 0.00, speech from sample 0: voiced "bhee" 0.00 to 1.49, breathy
  "hta" 1.61 to 2.19. `02-mummy-beta2-v2.wav` (2.02 s) moved to **2.22** (was 2.25), right after call 1: "bhe" 2.22 to
  3.10, a fragment 3.37 to 3.46, "ta" from 3.64. It would run to 4.15, so its tail **breaks off at the catch**: fade
  3.93 to 3.97 (catch transient 3.95). The outside-to-room crossfade stays 2.40 to 2.85.
- **Chuckle** 3.08 to **3.11**, so its first pulse sits in her new break (3.10 to 3.37).
- **Dog removed.** Call 1 has no gap left (only 1.49 to 1.61) and the bark at 1.90 would land on her breathy "hta",
  the most fragile sound in the hook. Konte asks for a dog under her call; the only way back is a bark under the
  voiced "bhee", which breaks the no-specific-on-a-word rule. Reviewer's call.
- **Scooter** peak stays at 0.97, now under the voiced "bhee" (ridden -4), and -10 under the "hta" (1.55 to 2.25).
  Crows -6 under her syllables, -12 under the "hta" (their 2.02 caw falls there).
- **Breathy "hta" on the phone:** A-6.7 full band, 10.4 dB over its bed; phone sim 20.5 dB over the bed. No lift
  needed, so none was applied.

v3 numbers: integrated **-16.7 LUFS** (AAC 192k -16.7), short-term max -14.5, true peak **-2.0 dBTP** (AAC -2.1),
pre-limiter peak -0.9 dBFS, worst limiter 1.1 dB at the click, mono fold -0.1 dB (correlation 0.94), window-pass floor
-50.5 dB (target not below -52), room under his line A-29.5.

| Line | Level | Over bed (full / phone) |
|---|---|---|
| 01 far, whole call | A-5.6 | +12.2 / +21.0 |
| 01 breathy "hta" | A-6.7 | +10.4 / +20.5 |
| 02 closer | A-3.8 | +20.4 / +23.4 |
| 04 his line (A) | -14.0 LUFS | +29.5 / +33.8 |

Whisper (dry / mix / mono / phone): line 1 vairTA / berTA / berTA / bera nA; line 2 bahuTa do / baheTa dA / baheTa dA /
(not understood). By design Whisper no longer hears a clean "beta", even dry; the mix keeps the dry file's "be" and
"ta" sounds on mix and mono. On the phone sim line 2 is lost to Whisper (dry file only half heard too): **the ear must
judge whether "Beta" still comes through on a phone**; if not, open line 2's outside lowpass (2.5 kHz) to 3 kHz as line
1 was. The chuckle alone reads low on the phone (about -34) now that it no longer overlaps her "ta".

### v3b (2026-11-02): call 2 outside lowpass 2.5 to 3 kHz

`cues-v3b.json` (writes the v3 outputs: `render/hook-audio-v3.wav`, stems, `hook-audio-v3-cues.json`, `-qa.txt`, all
overwritten in step). Only change: call 2's outside chain lowpass 2.5 to 3.0 kHz, as line 1 got in v2. Dog stays cut.
Numbers unchanged: -16.7 LUFS, short-term max -14.5, true peak -2.0 dBTP (AAC -2.1), mono -0.1 dB, call 2 A-3.8,
+20.4 dB over the bed (phone +23.4).

Whisper on call 2 (dry / mix / mono / phone): bahuTa do / beba da / beba da / be.N dua (v3: phone not understood). The
phone now gets the "be" onset. The fix only reaches 2.22 to about 2.6: the crossfade into the full-band room chain
(2.40 to 2.85) means her "ta" (3.64) was never lowpassed. Whisper loses the "ta" in the dry file too, so that is the
performance, not the mix. Whisper is also unstable on line 1 dry (this run "rial", v3 "vairTA"); the mix and mono
still give "berTA". Whether she reads as trying to say "beta" is an ear call.
