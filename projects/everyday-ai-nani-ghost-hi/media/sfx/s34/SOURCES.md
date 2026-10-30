# S3 / S4 sound sources (2026-10-29)

All **Freesound CC0** (licence box checked on each page): no caption credit. Previews (`-hq`, Ogg) in `src/`
(git-ignored); working files cut by `hook-test/make_s34.py` (48 kHz 24-bit mono). Four S4 files are the same
recordings reel six used for Nani's courtyard (`projects/everyday-ai-diwali-safai-hi/media/sfx/CREDITS.md`), on
purpose: S4 is that courtyard, so it should sound like it. SFX reuse is allowed; no music is reused. AST / earshot
checks are on the cut segment.

| Working file | Source (in `src/`) | Author | Licence | Page | Segment | Check |
|---|---|---|---|---|---|---|
| `s3_colony_afternoon.wav` | `fs-398860_7631926.ogg` | Sagnik_Basu | CC0 | https://freesound.org/s/398860/ | 8.0 to 12.5 s | "afternoon, a small rural place in Kolkata, light wind, leaves", birds; AST Bird 0.42, no speech in this stretch (speech and a far loudspeaker song elsewhere in the file) |
| `s3_kids_far.wav` | `fs-634978_7891112.ogg` | tferrino | CC0 | https://freesound.org/s/634978/ | 20.0 to 24.5 s | "a couple of kids playing at a distance, echoing among buildings, afternoon"; AST Speech 0.70 (kids' voices, far, -53 dBFS) |
| `s3_cracker_far.wav` | `../hook-v11/crackers_diwali.wav` (prospekt42, /712284/) | prospekt42 | CC0 | https://freesound.org/s/712284/ | 191.9 to 193.4 s, lowpass 3 kHz | a Diwali bang in Thane, not the one S2 uses; AST Explosion 0.46 |
| `s3_earbud_leak.wav` | `fs-655615_13228046.ogg` ("Happy Hip Hop Beat", 192 s) | Seth_Makes_Sounds | CC0 | https://freesound.org/s/655615/ | 30.0 to 34.5 s, bandpass 1.5 to 6 kHz (the tinny leak) | an instrumental beat, no vocals; AST Music 0.77. Never used in an earlier reel (searched every CREDITS/SOURCES) |
| phone buzz | `../hook-v11/ring/vibrate_pulse.wav` (JamesOC, /69585/) | JamesOC | CC0 | https://freesound.org/s/69585/ | one pulse | the same phone as the hook's ring, buzzing on a soft surface |
| `s4_crickets_far.wav` | `fs-130412_2373374.ogg` | Abinash87 | CC0 | https://freesound.org/s/130412/ | 20 to 25 s (reel six used 20 s on) | "November, East India village"; AST Cricket 0.50 |
| `s4_cricket_close.wav` | `fs-467099_1661766.ogg` | felix.blume | CC0 | https://freesound.org/s/467099/ | 95 to 100 s, highpass 2 kHz (as reel six S4) | AST Cricket 0.85 to 0.95 |
| `s4_neem_breeze.wav` | `fs-864398_15375955.ogg` | Valerie-Vivegnis | CC0 | https://freesound.org/s/864398/ | 26 to 31 s (reel six's neem breeze) | AST Rustling leaves (weak, as in reel six) |
| `s4_dog_far.wav` | `fs-698258_1661766.ogg` | felix.blume | CC0 | https://freesound.org/s/698258/ | 102.7 to 104.4 s (one bark, 9 dB clear of the others), lowpass 2.5 kHz | "dogs barking in a small village during the night"; AST Dog 0.23, Bow-wow 0.20 |
| `s4_wick_catch_alt.wav` **pick** | `fs-398448_3438463.ogg` ("Match Ignite (No Strike)") | brachern | CC0 | https://freesound.org/s/398448/ | whole 0.8 s | a flame catching, lit from another flame: no strike, no matchbox. earshot ("a small flame catching on an oil lamp wick, soft") z +3.9 strong |
| `s4_wick_catch.wav` (alternate) | `fs-464099_8644110.ogg` ("StrikeMatchLightCandle") | shelbyshark | CC0 | https://freesound.org/s/464099/ | 3.30 to 4.70 s, after the strike | reel six's wick; z +2.3 weak here (it still carries the match's crackle) |

Rejected: `fs-515295_9159316.ogg` (Breviceps, CC0, a smartphone vibration): band-limited it read as "Quack" (AST
0.45); the hook's own phone buzz is used instead.
