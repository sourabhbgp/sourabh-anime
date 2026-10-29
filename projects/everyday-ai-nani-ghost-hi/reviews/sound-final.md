# Sound review: FINAL render full-v4-less.mp4 (2026-10-30)

**Verdict: PASS.** Clean to post. Nothing blocks. Three optional balance notes (S10 dialogue hot on a phone, the S10
door close, the S3 buzz plant under the flute) and info notes below; none is a defect.

Rubric: reel-sound, sound-mix, sound-ambience. Owner decisions taken as fixed (music picks and spots, no music or
ambience after 2:07, no footsteps in the ending, bag drone kept). Nothing edited.

## How it was measured

- The MP4's own audio (AAC decoded) for every number below, plus `out/full-audio-v4-less.wav` and the no-music base
  `out/full-audio-v4.wav`. Music stems rebuilt from `hook-test/v11/audio_music_v4.py`'s cue table (M1i, M2, M4, M6):
  base + stems x +1.1 dB predicts the final WAV to -20 dB residual (the WAV is 48 samples, 1 ms, late: limiter
  latency, harmless). MP4 audio is sample-aligned with the WAV; audio and video are both 154.967 s.
- K-weighted momentary (400 ms) and short-term (3 s) loudness every 0.1 s; 10 ms band envelopes (<300 Hz, 1 to 4 kHz,
  >6 kHz) at every cut and every music in and out; an 8 kHz high-pass transient scan over the whole reel and the music
  stem; speech-band (300 Hz to 3.4 kHz) voice vs music margins; phone band (300 Hz to 6 kHz) and intelligibility band
  (1 to 4 kHz) per line; mono fold-down; limiter gain reduction (pre-limit stems vs final); AST over S10 and the CTA.

## Checks

| Check | Result | |
|---|---|---|
| Loudness (MP4, after AAC) | -14.9 LUFS integrated, true peak **-1.1 dBTP**, LRA 15.5 LU | PASS |
| Limiter | pre-limit peak -0.7 dBFS (1.8 dB over the -2.5 ceiling); worst gain reduction 1.8 dB, 7 s total over 1 dB, never over 3 dB | PASS |
| Digital silence | only 94.99 to 97.11 (MP4) / 94.987 to 97.135 (WAV): the designed one. No other zero run | PASS |
| Clicks, music edges | M1i in 19.93 (1.5 s fade, music rises from -122 dB), out 42.00 (cosine, -99 dB at 41.94, smooth); M2 in 43.40 (inaudible start), hard out 51.94 on the last step (splatter >6 kHz -49 dBFS for 2 ms, covered by the step); M4 in 100.96, hard out 108.06 covered by the door (108.11); M6 in 113.60, hard out 122.50 (no HF burst) | PASS |
| Clicks, scene cuts | 19.93, 36.17, 40.17, 45.17, 65.13, 68.63, 97.13, 113.23, 127.50, 140.68, end: no tick above the material. Hardest edge is the bag drone's hard cut at 140.68 (-25 dBFS low end to -78 in 4 ms): splatter 1 to 4 kHz -61 dBFS, inaudible | PASS |
| Level jumps at cuts | 1 s before vs after: no cut jumps more than 7 LU except the designed drops (65.13 into the night beat, 97.13 out of silence, 113.23 into S9's black) | PASS |
| Music under voices | speech-band margin over music on every line with music: S2 Beta and operator min 14.2 / median 23.9 dB; Mummy's far call min 23.3 / median 32.4 (was 5.9 in v4 review); S9 stammer min 12.3 / median 17.1. Flute duck now held: at most 1.8 dB move per 0.1 s (was 5.8, the pumping is gone) | PASS |
| No music / ambience after 2:07 | music stems are zero after 122.50; S10 pauses sit on the planned floor (-60 dBFS RMS, below 400 Hz, -58 LUFS M), 133.0 to 135.6 included | PASS |
| No footsteps in the ending | AST: 133.0 to 135.5 silence, 135.6 to 137.5 "Door" (open, close), no steps | PASS |
| S10 wake breaths | two quick gasps at 128.00 and 128.55 (50 ms RMS -16, peak -7 dBFS, momentary -19.3 LUFS), about 10 LU under the S10 lines (-8.5 to -11); the old wake breath was M -13.7. The calming breaths that follow (129.25 to 130.4, -40 to -50 dBFS) sit under Mummy's call and are not heard: see note C | PASS |
| CTA laugh after "follow karo" | "aur follow karo" + echo decays to -35 dBFS by 152.9; laugh starts 153.0; laugh decays to -57 at 154.80 and -73 at 154.90; the whole S11 file (14.299 s) is in, no truncation, no end click | PASS |
| Mono | whole reel: mono fold-down -0.2 LU vs stereo. Worst scene S4 crickets (correlation 0.38) loses 1.6 dB; CTA 0.9 dB; no phase cancel | PASS |
| Phone band (300 Hz to 6 kHz) | whole reel -16.6 vs -14.9 full range. The hit loses 2.9 dB, snap+laugh 2.4, CTA laugh 0, every line audible. Low-heavy by design: S7 knocks (lose 11.8 dB, 74% under 100 Hz, but still -29 dBFS in band), S10 door, the bag drone (-51 in band, owner kept it as felt only) | PASS |
| Loudest 3 s windows | hook bell S -9.5 (13.2; the only window over -10; hook approved), S9 snap+laugh -10.6, **S10 lines -11.4 (132.9)**, CTA -11.9 | see A |

## Notes (optional; ranked)

### A. S10's two lines are the hottest dialogue in the reel on a phone (medium, optional)
- **Where:** 129.05 to 130.5 Mummy off screen "Beta, idhar aana!"; 130.85 to 132.9 Beta "Haan, aata hoon Mummy."
- **Measured (active speech, 1 to 4 kHz):** S10 Mummy -18.1, S10 Beta -18.1 dBFS, against S2 Beta -23.9, S2 Mummy far
  -23.9, S6 "Hello...? Kaun?" -22.3, S5 Mummy -30.4, CTA narrator -27.3. Phone band: S10 Beta -13.7 vs S2 -19.1. S10
  dialogue median momentary -14.3 LUFS, the highest of any scene (S2 -15.2, S5 -17.9, S9 -18.2); the limiter is
  touching both lines (peaks pinned at -2.5). Her "another room" voice is as loud as his close one and 6 dB over her
  far call in S2 (perspective mismatch).
- **Why:** after the faint and the black, the quiet morning lines jump up 5 to 6 dB on a phone speaker.
- **Fix (if Sourabh wants it before posting):** in `media/voice/s910/mix_s910_v3.py` Mummy -33 to -37 and Beta -24 to
  -27, rebuild s910 -> `audio_full_v4.py` -> `audio_music_v4.py` -> mux. Expect the reel at about -15.0 LUFS (still in
  range). Not required: no defect, only balance.

### B. The S10 door close is near dialogue level in the empty room (low, optional)
- **Where:** door open 135.70 to 136.1, close 136.85 to 137.2.
- **Measured:** peaks -7.1 and -5.3 dBFS, 100 ms RMS -16.6 / -14.8, after 2.6 s of near silence; AST reads the close
  as "Door 0.62, Slam 0.11". The cue is planned as "ordinary".
- **Fix:** door close -4 dB (open -2 dB) in `mix_s910_v3.py`. Skip if he likes the bump before the bag reveal.

### B2. The S3 phone-buzz plant (Nani's call) sits only 0 to 8 dB over Ishikari Lore (low, optional)
- **Where:** three buzz pulses at about 37.1, 37.7 and 38.3 (0.6 s apart, `mix_s34v2.py` S3b, "the phone on the bed
  lights up once"), under the flute's 6 s fade (36.0 to 42.0, only about 1 dB down at 37.7).
- **Measured (100 ms RMS):** pulses -27 to -28 dBFS against flute notes -24 to -36 between and on them; speech-band
  margin 0.5 dB at 37.7, 3.9 to 5.3 dB at 37.8 to 38.6. AST on the base alone hears birds and music there, no phone.
  The v4 review (item 8) flagged this; the earlier fade start did not clear it.
- **Why:** it is the set-up for Nani's call in S6; on a phone the flute's plucks can hide it.
- **Fix:** a fixed -4 dB dip on M1i from 37.0 to 39.0 with 0.3 s ramps in `audio_music_v4.py`, the same shape as the
  Mummy-far dip already there. Touches no pick, fade or cut.

### C. The "calming" half of the wake breaths is masked (info)
- The calmer breaths (129.25 to 130.4) are 25 to 35 dB under Mummy's call, which enters at 129.05 on top of them. What
  a viewer hears is two quick gasps, then her call; the settling is carried by the picture. If he wants the calming
  heard, Mummy's call would have to start about 1 s later (picture change): not for tonight.

### C2. Unseen Horrors (S9) bobs once between zip pulls (info)
- 117.4 to 118.6: M6's duck lets go from -11 to -6 dB and back over about 1.2 s in a pause between pulls (no voice);
  the 400 ms music level moves about 4 dB. At the skill's 4 to 6 dB cap for short-gap rises; listen for it, no fix
  needed unless it reads as pumping.

### D. Two tiny near-silence dips at cuts (info, inaudible)
- 65.11 to 65.33 (S5 into the night beat): 10 ms RMS dips to -95 dBFS for 0.2 s between -50 and -60 material.
- 113.27 to 113.41 (S8 black into S9): dips to -98 for 0.14 s from a -65 floor.
- Not digital zero, both under levels nobody hears. Next time: overlap the fades by 0.2 s.

### E. True peak headroom is thin (info)
- -1.1 dBTP after AAC meets the <= -1 target, but the skill's -1.5 to -2 target is missed by 0.4 dB and Instagram
  re-encodes. A limiter at -3.0 dBFS (now -2.5) would give about -1.6 dBTP at about -15.0 LUFS. Optional; no clipping
  risk at the current level.

### F. CTA Nani voice is very dark (info, approved sound)
- Nani's "Bachcho... share karo, comment karo... aur follow karo" has 1.2 to 5 kHz at only 2.4% of its energy (1 to
  4 kHz -33 dBFS active, 15 dB under S10). On a phone it is clear in level but soft in consonants; the on-screen
  SHARE / COMMENT / FOLLOW pills carry the words. Leave as is (approved ghost voice).

## What works

- Every music in and out is clean, and each hard cut sits on its story beat (the last step, the empty corridor, before
  the snap). Ishikari Lore's duck is now smooth and holds through Mummy's far call with 23 dB clearance.
- The designed silence 94.99 to 97.13 is the only digital zero; the ending has no music and no ambience and is never
  digital zero.
- The wake breaths are 5.6 dB lower than v4's and well under the lines; the CTA laugh starts only after the echo and
  ends on its own.
- Loudness, true peak, limiter work, mono and phone checks are all inside target.
