# Hook S1 audio v1: independent sound review r1 (2026-11-02)

Reviewer did not make the mix and did not listen (no ears): every verdict below is a meter, a spectrogram or
Whisper. Input: `render/hook-audio-v1.wav`, `render/stems/`, `render/hook-audio-v1-cues.json`, `board/konte.json`.
Own measurements (scripts in the session scratchpad): BS.1770 momentary per stem every 0.1 s, phone-band (300 Hz to
8 kHz) levels, Welch spectra, ffmpeg spectrograms (mix, outside 0 to 4 s, foley 3.8 to 7.2 s), waveform and envelope
autocorrelation, 0.5 s chunk self-similarity, Whisper large-v3-turbo on mono fold and on a 300 Hz to 8 kHz phone sim,
AAC 192k re-encode.

## Verdict: FIX FIRST

Two checks fail on the load-bearing first 3 s (window pass smoothness, line 1 on mono or full range). Each fix is one
or two numbers in a new cue file (`cues-v2.json`) and a rebuild. The rest is clean.

## Per item

| Item | Result | Evidence |
|---|---|---|
| Loudness | PASS | I -16.7 LUFS (AAC 192k: -16.7), short-term max -14.5 (rule: under -10), LRA 13.1 |
| True peak | PASS | -2.0 dBTP on WAV and after my own AAC 192k encode |
| Limiter | PASS | worst 1.0 dB at 6.80 (click); stems sum to pre-limiter exactly (max diff 6e-8) |
| Head and tail | PASS | first 5 ms under -86 dBFS (no click at sample 0); last 10 ms -114 dBFS |
| No music, no comic, no whoosh | PASS | none in the stems; no glass sound; the only hit is the click |
| Line 1 on phone (first 2 s) | PASS | phone sim: Whisper "beTA" (p 0.71); phone level A-5.4 on "be", A-9.0 on "ta"; 18.7 dB over the bed |
| **Line 1 on mono / full range** | **FIX** | mono fold Whisper: "bera" + "tA" (p 0.45), the stereo mix also "berTA"; dry file "beTA". The 2.2 kHz lowpass takes the consonant. Earbud and speaker-off-phone listeners lose the hook word |
| Line 2 and chuckle over "ta" | PASS | Whisper "beTA" (p 0.72 to 0.83) on phone and mono with the chuckle on top; line 2 rises -25 to -16 dB through the crossfade (reads closer) |
| His line | PASS | all ten words on phone and mono (p 0.88 to 1.0); room under it A-29.6 (rule 25 to 35) |
| **Window pass (2.30 to 2.80)** | **FIX** | full band falls smoothly -31 to -46.6 dB, but it undershoots: phone-band bed -42.8 (2.25), **-61.1 (2.70)**, then back to -49.7 (3.15). The outside is gone by 2.80, the fan is full only at 2.95, and her break (2.80 to 3.25, voice -31 to -44) exposes an 11 dB hole followed by the room swelling in. Confirms MIX-NOTES doubt 2 with a number |
| Fan / room as machine | PASS, note | no loop: 0.5 s chunk self-match max 0.20 (inside), 0.46 (window wash, lowpassed so naturally higher), every source longer than its window. But `fan-tick` carries a narrow tone at 3.10 to 3.14 kHz (and 5.76 kHz), 19 dB over its neighbours in the source, 7 to 10 dB over floor in the inside stem; on the phone 1/3 octave it is about level with the floor. It is the first thing to drop if Sourabh hears a machine |
| **Catch at 3.95** | **FIX** | onset 3.947 (good) but the peak lands at 4.059 and about 80 % of its energy is under 80 Hz (sub-80 peak -22 dBFS, phone-band share -9.8 dB). Earbuds: a low bump with no cause on screen. Phone: A-25.5, effectively silent. The touch is the story beat |
| **Pull slide 5.05 to 5.85** | **FIX** | AST "Spray 0.40"; spectrogram shows broadband 6 to 10 kHz hiss for 0.8 s in a -40 LUFS room: reads as air or spray, not skin |
| Cord taps, clip, click timing | PASS | tap peaks 5.223 / 5.520, clip 6.252, click 6.800 exactly, inside S1-06 (6.60 to 7.10), not on its cut; pre-click dip present (mix -39 at 6.75) |
| Click size | PASS | phone A-9.4, about 89 % of its energy in 300 Hz to 8 kHz; crest 16.8 dB, no flat top (1 sample within 0.2 dB of peak) |
| Cuts vs konte | PASS | konte cumulative 1.5, 2.8, 4.0, 5.0, 6.1, 6.6, 7.1, 10.1, 11.1, 13.2: catch in S1-03 before the 4.0 stop, pull in S1-04b, clip and rattle in S1-05, his speech 7.30 to 9.94 inside S1-07, nothing new from 10.10 |
| Mono fold level | PASS | correlation 0.95, mix -0.1 dB on fold |
| Near-silence stretches | PASS (sad mode) | 3.9 to 6.1 at -35 to -42 LUFS and 10.2 to 13.2 at -42: intended; fan always under, no digital silence |

## The 5 fixes (cue file v2, then rebuild and re-run these checks)

1. **Window hole:** bring `fan-air` to full by **2.70** (start 2.30, not 2.35 to 2.95), or stretch the outside sweep to
   **2.30 to 3.00** (lowpass end 700 Hz, -12 dB, same curve). Target: phone-band bed never below -52 dB between 2.25 and
   3.30 (now -61.1 at 2.70).
2. **Line 1 consonant:** open its lowpass **2.2 kHz to 3.0 kHz** (the plan's own first remedy), keep hp 250 and the
   level (A-5.8). Pass when mono-fold Whisper hears "beTA" on line 1. Also **highpass 60 Hz (2nd order)** on the street
   bed: it is 22 % sub-80 Hz energy under her far voice, costs nothing on a phone.
3. **Catch:** **highpass 120 Hz (4th order)** on `fx-catch-cloth`, then raise it **+4 dB to about A-18** momentary;
   if the phone sim still reads under A-20, swap for a source with 2 to 4 kHz content (skin or sheet, not blanket).
4. **Pull slide:** **lowpass 5 kHz (2nd order) and -3 dB** (A-20 to A-23) so it reads as skin, not spray.
5. **Fan tick tone:** **notch 3125 Hz, -10 dB, Q 8** (and 5760 Hz, -6 dB) on `fan-tick`; if the room still reads as a
   machine on the phone pass, drop `fan-tick` entirely (Decision 4 fallback), not the fan.

Not fixes: the chuckle stays where it is; the click level stays; the window wash ebb after 10.1 (A-40) is fine.
Still owed after v2: one real-phone pass at normal volume (sound-mix skill).

## v2 (2026-11-02): re-check of `render/hook-audio-v2.wav`

Same tools as above, re-run on the v2 mix and v2 stems (stems still sum to the pre-limiter mix, max diff 6e-8).

| Item | Result | Evidence |
|---|---|---|
| 1. Window pass floor | PASS | phone-band bed 2.25 to 3.30: min **-51.5 dB at 2.65** (v1 -61.1 at 2.70; target not below -52); settles at -49.5 to -50, so the dip is now 1.5 to 2 dB, not 11. Full band falls -32 to -44.5 by 2.70 and holds, no undershoot |
| 2. Line 1 in mono / full range | PASS | Whisper "beTA" on mono fold (p 0.71) and phone sim (p 0.70); the v1 mono read was "bera tA". Line 2 "beTA" on both. Street bed sub-80 share -8.4 dB (v1 -6.6) |
| 3. Catch at 3.95 | PASS, marginal | sub-80 share **-22.4 dB** (v1 -1: the thump is gone), phone-band share -1.9 dB, onset 3.945. Phone sim A-23.4 (my v1 swap line was A-20), but that is about 9 dB over the phone-band room there, so it reads in a quiet room. Swap for a skin or sheet source only if the real-phone pass loses it |
| 4. Pull slide | PASS | above-6 kHz share -8.0 dB, phone-band share -0.5 dB, A-23 (phone A-24.9); taps still peak on 5.20 / 5.52 |
| 5. Fan tick tones | PASS | 3.125 kHz now 2.2 dB over floor (v1 about 10). 5.76 kHz is still 9.6 dB over its local floor in the tail, but at -94 dB it sits 41 dB under the tail's phone-band total: not audible. Fan-air's own 229 Hz motor line (+5 dB over floor, 14 dB under the band total, present in the source and in v1) reads as a fan, not a buzz |
| Could have broken: loudness / peak | PASS | I -16.7 LUFS, true peak -2.1 dBTP after my AAC 192k encode, short-term max -14.5, limiter worst 1.1 dB at 6.80 |
| Could have broken: looping, timing, edges | PASS | inside chunk self-match 0.22 (no loop); catch 3.945, tap2 5.520, clip 6.250, click 6.799 onsets; head 5 ms under -86 dBFS, tail 10 ms -120 dBFS |
| Rest of v1 passes | PASS | voices, room under his line (A-29.5), mono fold (-0.1 dB, corr 0.95) unchanged |

**Verdict v2: SHIP for the hook test.** Still owed: one real-phone pass at normal volume. Listen there for the catch
(the quietest story sound) and for the fan reading as a machine. The fallback for the fan is to drop `fan-tick`.

## v3 (v3b build, 2026-11-02): re-check of `render/hook-audio-v3.wav`, Mummy re-voiced

The same tools, plus voicing and pitch measured on the new takes (40 ms autocorrelation, voiced when the peak is over
0.5) and a full-mix spectrogram. Whisper cannot judge "trying to say beta": the speech is impaired on purpose, and its
reads change from run to run. Mine: call 1 mono "baheM varTA", phone "berTa nA"; call 2 mono "hai ...", phone "hai ...".
The mixer's run gave "beba da". So the calls below are judged on their acoustic pieces, and the final say is by ear.

| Item | Result | Evidence |
|---|---|---|
| Call 1 is an effortful attempt, not a whisper | PASS | a voiced "bhee" core 0.10 to 0.58 (low and flat, 170 to 198 Hz, peak -15 dB), then an unvoiced breath trail 0.6 to 1.45 at -28 to -38 dB, then a short voiced "ta" 1.75 to 1.85. Voiced share is 0.28 overall, but the voiced pieces are the loud ones. That is a broken word with breath, not a whisper and not a clean "Beta". Phone: +21 dB over the bed, and the breathy "hta" +20.5 |
| Call 2 is an effortful attempt | PASS, ear check | "bhe" well voiced (0.91, 246 Hz, a little higher and more urgent than call 1), a fragment at 3.37, then "ta" from 3.64 with a steep falling glide (7.6 semitones, harmonics down to about 110 Hz). No wobble or bounce that could read comic or drunk. Two risks for the ear: (a) Whisper hears the onset as "hai", so call 2 carries the effort and call 1 must carry the word; (b) the falling "ta" could tip into a groan. Not a mix fix |
| Call 2 breaks off at the catch | PASS | the voice falls from -21 (3.80) to -31 (3.92), then the 3.93 to 3.97 fade takes it to the stem floor; the catch onset is 3.945, right on it. The fade also cuts her room tail, but that tail would sit about 12 dB under an already-falling voice, around the fan level (-44), so in the mix it is a 13 dB choke in 40 ms, not an edit cut. Optional polish: fade only the dry voice and let the 0.4 s bedroom tail ring |
| Dog cut | PASS | with no gap left in call 1, any bark lands on a syllable: the no-specific-on-a-word rule wins over the konte note. The scooter alone still gives the street life (A-21 under "bhee", -34 under "hta"). Update the konte S1-01 sound line to match |
| Chuckle | PASS | now in her break; phone +16.7 dB over the bed (about -34 absolute: quiet but clear in a quiet room) |
| v2 fixes, regression | PASS | window floor -51.1 dB (target not below -52); catch sub-80 -22.4 dB, phone A-23.4; pull above-6 kHz -8.0 dB; tones 3.125 kHz +2.4 dB and 5.76 kHz +6.6 dB over floor (inaudible, as in v2); no loop (0.22); foley onsets 3.945 / 5.520 / 6.250 / 6.799 unchanged |
| Loudness, peak, mono | PASS | I -16.7 LUFS, true peak -2.1 dBTP after my AAC 192k encode, short-term max -14.5, mono -0.1 dB (correlation 0.94), room under his line A-29.5 |
| Head | PASS | speech starts at sample 0; first 5 ms at -70 dBFS (a breath fade-in), no click |

**Verdict v3: SHIP for the hook test.** Nothing measured fails. Owed on the real-phone pass at normal volume: does a
viewer still hear "Beta" in the two calls (call 1 is the one that carries the word), does call 2's falling "ta" read as
effort rather than a groan, and is the catch audible.
