## What was built (agent v5-sound, 2026-11-28; round 2: blade slides, buried-tick dips)

- **Cues:** `v5/sound/v5cues.py` reads `final/open/timing-open5.json` (falls back to `timing-open5-standin.json`
  here only while the real file is missing). Cues after the opening's 176 frames come from `final/timing.json` as
  built, so they follow any shot change agent B makes.
- **Snips (6):** the same CC0 scissor clicks as v4 (792726), stepping up in level (-13.5 to -11 dB before the stem
  gain) and pitch (0 to +1.5 semitones), so the barber sounds like he speeds up. Before every click a real blade
  slide (CC0 393059, "Tijeras"): its 70 ms "shh" up to 1 ms before its own click, high-passed at 1.2 kHz and
  soft-clipped so it is dense, peak level with our click, carrying the same level step and pitch shift. Our click is
  the "k", so the layer's own click is left out and the two peaks never stack (with it, the opening lost 1.8 dB of
  headroom). Each snip is about 75 ms in all: crisp and short. They peak at the ceiling (-2.5 to -5 dBFS in the
  Edits base), as loud as v4's snips.
- **Ticks:** CC0 canvas tap (623624), high-passed and pitched up 5 to 6 semitones: a tiny, light "tk". The nose-tuft
  landing (frame 116) is 5 dB louder and pitched less (+3), the clearest one.
- **Sniff:** CC0 sniff (67167), one short nasal inhale, starting on the scrunch frame. AST labels: Snort 0.45,
  Gasp 0.44 (AudioSet has no reliable sniff class at this length; a "sniff" file was chosen by its title and band:
  hiss above 4 kHz, no voice).
- **Blow:** CC0 mouth puff (432170, the 8.40 s "pff", AST Gasp/Snort/Sigh), loudest as the tuft leaves (142).
- **Flutter:** CC0 tiny whoosh (569258), high-passed at 900 Hz, 30 ms soft attack, 12 dB under the blow.
- **Song (preview only):** v3c unchanged (in from frame 0, the fill-bar downbeat on the first snip at 0.267 s, the
  held "ghabraaye" faded 16.2 to 18.6 s). Added rides only: -4.5 dB with 60 ms ramps around the sniff and the blow
  (0.47 s apart, so the two 0.3 s dips merge into one, 4.08 to 4.84 s: two dips with a 0.1 s gap would pump), and
  -3 dB for about 0.15 s with 40 ms ramps around each BURIED tick. "Buried" is decided from the song itself, not a
  frame list, so it follows v5-open's cues if they move: a tick is dipped when the song's median 10 ms level in 1 to
  4 kHz over its window is more than 1 dB above the opening's median. Today that picks exactly ticks 22 (+5.7 dB) and
  150 (+3.9 dB). Tick 150's dip starts where the sniff/blow dip ends (4.84 to 5.08 s), so the song does not bounce
  up and down again in 80 ms.
- **Edits base `final-v5-nomusic-clean.mp4`:** no bed. Sounds after the opening at v4's exact gain; the opening at
  its own gain (loudest snip -2.5 dBFS) so the limiter never flattens the snips' rise; 4x oversampled limiter at
  -2 dBFS. Peak -2.0 dBFS sample / -2.0 dBTP (v4 was -0.4).
- **`final-v5-nomusic.mp4` audio** (`mix.py v5`, with the room and fan bed as before): same opening cues. Its bus
  gain is 1 dB lower than v4 (+13.2 vs +14.2) because the louder last snip sets the peak cap.
- **v4 still builds bit-identical:** `mix.py` and `mix_clean.py` without `v5` reproduce `out/mix-nomusic.wav` and
  `out/mix-clean.wav` (md5 checked), and `mix_preview.py v4` reproduces `music/preview/mix-v4.wav` (md5 checked,
  rechecked after round 2).

## Honest limits (from the numbers, not heard)

- **Snips:** with the slide, every snip now stands out of the song: the slide reads over the song's median in the phone
  band on all six (+1.9 to +27.6 dB, column "Blade slide"). On 60 and 100 the click alone still sits under a loud
  song moment in 1 to 4 kHz (-8.4, -2.0); the "shh" carries those two. Before the slide, 60 and 100 read -13.8 and
  -3.4 dB with nothing on top.
- **Ticks 22 and 150:** with the 3 dB dip (the top of the 2 to 3 dB allowed) they went from about -1.8 dB to +0.3 and
  +0.7 dB in the phone band: level with the song, not on top of it. Ticks 52 and 93 and the tuft tick stand clear
  (+6 to +18 dB). A louder tick or a deeper dip would break "soft, tiny" or "the song does not change".
- **The sniff, the blow + flutter and the tuft tick** are the clearest sounds in the opening (+16 to +18 dB in the
  phone band), helped by the dip.
- The brush rows are unchanged from v4 and listed only for reference. Strokes 2 and 3 read low because their
  energy comes later than the 150 ms window, not because they changed.
- Nobody has listened yet. The levels are set by measurement. Sourabh's ear decides.

## Sources (all CC0, Freesound; licence read off each page by `step1/sfx/fs.py`)

| Use | Source | Page |
|---|---|---|
| Snips | Scissor Snips, Colonnades | https://freesound.org/s/792726/ |
| Blade slide under the snips | Tijeras.wav, sbaneat | https://freesound.org/s/393059/ |
| Ticks | Canvas tap, snoopcena | https://freesound.org/s/623624/ |
| Sniff | sniff.wav, jrssandoval | https://freesound.org/s/67167/ |
| Blow | Various short blows/puffs of air from male mouth, rykenn | https://freesound.org/s/432170/ |
| Flutter | Whoosh (tiny), Nakhas | https://freesound.org/s/569258/ |

## Commands (from the repo root, once `final/out/final-v5-nomusic.mp4` exists)

```
P=projects/chhota-sourabh/ep02-barber/final
.venv-parler/bin/python $P/mix.py v5          # -> out/mix-nomusic-v5.wav (mux into final-v5-nomusic.mp4)
.venv-parler/bin/python $P/mix_clean.py v5    # -> out/mix-clean-v5.wav + out/final-v5-nomusic-clean.mp4
.venv-voice/bin/python  $P/mix_preview.py v5 v5 -1   # -> out/preview-sarjo-v5.mp4
.venv-parler/bin/python $P/v5/sound/check.py  # -> this CHECK.md + opening-wave.png
```
