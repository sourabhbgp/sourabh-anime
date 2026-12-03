# v6 sound check

Files: `final-v6-nomusic-clean.mp4`, `preview-sarjo-v6.mp4`. Timing: `timing.json`.

## Cues by level (peak in -30..+150 ms, strokes to +500 ms; floor = phone-band RMS of the 250 ms before)

| t (s) | cue | clean peak dBFS | clean phone band peak | preview phone band peak | preview phone floor before | OK |
|---|---|---|---|---|---|---|
| 0.200 | ear snip | -2.4 | -8.4 | -9.5 | -32.9 | yes |
| 0.433 | landing tick | -4.8 | -10.0 | -7.9 | -32.4 | yes |
| 0.500 | sniff | -4.2 | -11.4 | -9.7 | -29.8 | yes |
| 1.100 | ear snip | -2.0 | -9.0 | -10.0 | -34.2 | yes |
| 1.367 | landing tick | -8.7 | -10.5 | -8.5 | -34.9 | yes |
| 1.533 | palm thump | -4.0 | -18.4 | -16.4 | -30.2 | yes |
| 1.967 | cape rustle | -10.0 | -12.1 | -10.1 | -58.3 | yes |
| 2.067 | cape rustle | -9.2 | -12.1 | -10.1 | -40.5 | yes |
| 2.600 | ear snip | -2.0 | -10.2 | -11.3 | -33.7 | yes |
| 2.833 | landing tick (tuft) | -3.5 | -4.5 | -2.4 | -32.2 | yes |
| 2.933 | breath in | -11.0 | -18.2 | -16.2 | -26.8 | yes |
| 3.100 | breath out | -7.8 | -15.7 | -13.6 | -26.3 | yes |
| 3.600 | ear snip | -2.4 | -11.0 | -11.9 | -31.2 | yes |
| 3.900 | pff | -2.1 | -3.0 | -3.9 | -53.9 | yes |
| 3.967 | flutter | -2.1 | -3.0 | -3.9 | -30.3 | yes |
| 4.300 | tuft lands back | -5.0 | -6.8 | -4.8 | -21.8 | yes |
| 4.900 | ear snip | -2.1 | -1.3 | -2.4 | -32.5 | yes |
| 5.333 | exhale | -9.0 | -16.1 | -14.1 | -53.5 | yes |
| 8.133 | soft snip | -4.9 | -7.6 | -5.8 | -76.2 | yes |
| 8.933 | soft snip | -4.0 | -18.9 | -17.9 | -70.3 | yes |
| 9.667 | soft snip | -4.8 | -18.6 | -16.9 | -70.0 | yes |
| 10.400 | pickup grip | -5.8 | -9.5 | -9.2 | -21.4 | yes |
| 12.533 | stroke | -2.0 | -4.5 | -5.9 | -26.0 | yes |
| 13.067 | stroke | -15.0 | -19.9 | -10.5 | -24.0 | yes |
| 13.600 | stroke | -23.4 | -32.5 | -12.3 | -24.1 | yes |
| 14.633 | set-down knock | -2.1 | -7.4 | -7.9 | -25.7 | yes |
| 14.800 | bounce | -12.6 | -18.5 | -11.6 | -27.0 | yes |
| 17.133 | soft snip | -4.6 | -12.6 | -11.1 | -23.6 | yes |
| 17.667 | pff | -5.9 | -6.9 | -6.1 | -25.7 | yes |
| 17.733 | flutter | -5.9 | -6.9 | -6.1 | -27.5 | yes |
| 18.067 | tuft lands back | -8.0 | -9.8 | -7.3 | -22.6 | yes |

## Give-up beat 5.500 to 6.367 s (0.87 s)

Max |sample|: clean 1.01e-07, preview 1.82e-07 (not exact zero); after the first 5 ms: clean 0.00e+00, preview 0.00e+00 (AAC leaves about 1e-7 = -140 dBFS in the first 4 ms of a cut to zero; the wavs are exact zero).
Last 20 ms before it: clean peak -104.7 dBFS (fade-out of any tail).

## Loudness (ffmpeg ebur128, true peak)

| file | integrated LUFS | true peak dBTP | max short-term LUFS | sample peak dBFS | clipped samples |
|---|---|---|---|---|---|
| final-v6-nomusic-clean.mp4 | -18.9 | -1.8 | -18.6 | -2.0 | 0 |
| preview-sarjo-v6.mp4 | -15.3 | -2.9 | -12.6 | -2.9 | 0 |

## Song (song stem alone, RMS dBFS)

- before the song start (9.737 s): -240.0 (silence)
- fade-in 9.737 to 10.087: -24.8 then -18.8
- 'aaja' on P 10.067: -13.1
- fade-out 17.297 to 18.550: -16.4 then -31.3, after: -240.0
- vocal onset (500-2500 Hz, +12 dB over the gap) at 10.052 s = P -15 ms

Cues failing: 0.
