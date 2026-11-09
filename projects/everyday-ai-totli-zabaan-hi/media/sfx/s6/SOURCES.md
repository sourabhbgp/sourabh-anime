# Reel 8, Scene 6: sound sources (2026-11-05)

All **CC0** (licence read off each Freesound page by `fs.py`; rows in `src/sources.json`). No caption credit needed. No ElevenLabs.
Cut and placed by `audio-s6/build_s6.py` (no separate stems). Nobody has heard these.

| Use | Source (title, author) | Page | Cut |
|---|---|---|---|
| camcorder flip screen opening | Palmcorder camcorder PV-L559 foley.wav, tullisdr | https://freesound.org/s/676889/ | 98.15 + 1.10 s (hinge detents, small snap; AST: Cash register 0.18, Creak 0.11) |
| play button | same | same | 87.44 + 0.20 s (one click) |
| tape motor | same | same | 29.75 to 47.4 s, then 46.0 back to 32.0 reversed, 1.5 s crossfade (AST on the source 32 to 40 s: Mechanisms 0.20, Ratchet 0.17, Gears 0.16) |
| birds inside the tape | North India Countryside Birds chirping .WAV, Audiobaaz911 | https://freesound.org/s/690626/ | from 16.0 s, high-passed 1.2 kHz (AST: Bird 0.67, no speech) |

Reused from this reel: `../hook-v3/fx-pat-1.wav`, `fx-pat-2.wav` (CC0 660851, the toddler's pats), `../s4-s5/fx4-cloth-settle.wav` (CC0 856380, she sits).
Downloaded, not used: 447887 (Sony Video8 camcorder), 762652 (VHS-C camera noise), 670176 (house sparrows), all CC0.
Tape hiss is generated noise (band 2.5 to 9 kHz), no source.

## Toddler voice (added 2026-11-05): a real child, no ElevenLabs

| Use | Source (title, author) | Page | Licence | Cut |
|---|---|---|---|---|
| toddler's tries at a word, "b.. ba.. bai.. bai" | Baby babble.mp3, bvaudio ("Small child babbling. Very little room sound. Recorded in Vancouver, Canada on a Samsung S7 Edge", tags toddler, babble) | https://freesound.org/s/395198/ | **CC0** (read off the page by `fs.py`) | syllables 4.59, 0.555, 29.925 s (twice, the second +1.5 st). `make_babble.py` builds `toddler-babble-1/2/3.wav`, cut list in `toddler-babble.json`. Per-syllable measures in `src/fs-395198.syl.json` |

No credit needed (CC0). Recorded as a phone memo, used here as the HQ preview (mp3), which is fine inside the camcorder chain.
Downloaded and checked, not used: freesound 538613 (2-year-old, but an adult talks over her), 467856 (2-year-old boy, says real English words), 469125 (3-year-old, too much speech), 471060, 416676, 543978 (all CC0);
Wikimedia Commons "Even tempered baby 14 months communicative.ogg" by stephan, public domain (https://commons.wikimedia.org/wiki/File:Even_tempered_baby_14_months_communicative.ogg), kept in `src/wc-even-tempered-baby-14m.*` as the next best source.
