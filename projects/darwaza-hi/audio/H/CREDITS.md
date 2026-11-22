# Darwaza Hook: sound credits

All sounds are CC0 (public domain dedication) from Freesound, downloaded as the site's high-quality mp3 previews with a
generic User-Agent (2026-11-21). No credit is legally required; listed for the record. No music.
Voice: ElevenLabs (cast key MUMMY, Kahani, `brand/voice/cast.json`), our subscription. No ElevenLabs sound effects.

| File (`sfx/src/`) | Source | Author ("title") | Licence | Used for (`mix_h.py`) |
|---|---|---|---|---|
| fs-709948_3199363.mp3 | https://freesound.org/s/709948/ | Squidems ("Doorbell") | CC0 | BELL 1, two-tone ding dong on frame 0 (ring ducked under her name); BELL 2, the same bell far and muffled |
| fs-635732_612689.mp3 | https://freesound.org/s/635732/ | kyles ("room tone quiet apartment kitchen night ... distant city traffic") | CC0 | the hall's room tone (file 31 s on, unlooped; 100 Hz hum notched out) |
| fs-803447_15375955.mp3 | https://freesound.org/s/803447/ | Valerie-Vivegnis ("Ceiling fan in silent room") | CC0 | the ceiling fan, soft air (motor hum filtered) |
| fs-451946_612689.mp3 | https://freesound.org/s/451946/ | kyles ("crickets night urban park or residential backyard ... India") | CC0 | the far lane through the window: two stretches without the owl (18.2 s, 28.4 s) |
| fs-232932_4211564.mp3 | https://freesound.org/s/232932/ | bmusic92 ("Sliding Wooden Chair") | CC0 | her chair pushed back as she rises (0.27 s on) |
| fs-272084_4181170.mp3 | https://freesound.org/s/272084/ | sturmankin ("ceramic_01c_barefeet_run") | CC0 | two bare-foot slaps on the tiles (7.22 s, 7.58 s), pitch varied |
| fs-189678_3491884.mp3 | https://freesound.org/s/189678/ | sangtao ("foot slipping in the bathtub") | CC0 | v2: her bare foot slipping on the tiles, one rising skin squeak (0.99 s on, 0.22 s; tub boom cut below 260 Hz) |
| fs-718600_13244981.mp3 | https://freesound.org/s/718600/ | 478oUUGLdhedgLJ ("Glasses clatter": metal-framed glasses on an indoor floor) | CC0 | THE HERO: her glasses hitting the tiles and bouncing |
| fs-337755_1720410.mp3 | https://freesound.org/s/337755/ | madpiper ("glasses fall") | CC0 | the glasses' short skid toward us (0.40 s on, top only) |
| fs-181177_2417094.mp3 | https://freesound.org/s/181177/ | jmdh ("Body falling to floor": a real body falling from standing) | CC0 | the soft body thud (tail dropped, a 25 % saturated copy so a phone plays it) |
| fs-455304_6229882.mp3 | https://freesound.org/s/455304/ | Klangkobold ("Tinnitus") | CC0 | the faint ring in her ears after the fall (moved up two octaves to about 5.6 kHz, slow in, slow decay) |

Each file was checked with the AST classifier (`ast_check.py`, `seg_ast.py`): the bell reads "Doorbell 0.94"; short foley
reads loosely on AST (the barefoot run reads "Clip-clop / Walk, footsteps", the glasses "Crack / Coin dropping"), so those
were also chosen from the uploaders' own descriptions and onset analysis (`onsets.py`). Rejected: 827464, 442280, 640766,
555016 doorbells (noisy floor, single tone, synthetic, buzzer); 656629 room tone (speech in it); 345230, 535451 fans (read as
water); 450620 tinnitus (660 Hz with a heartbeat: too horror); the owl stretches of 451946.

Edits (all ours): trims, filters, fades, panning, slow random gain drift on the beds, a synthesized hall reverb (RT60 0.7 s)
on voice and foley, the muffle (low-pass and a far reverb) from the cut to H-04.

v2 (2026-11-22, slip instead of snag): the saree snap (429993) and the chair screech (791970) and chair knock were removed,
the slip squeak (189678) added; AST reads that short squeak loosely as "Gasp / Grunt" (a voice-like squeak), so it was chosen
from the uploader's tags (bathroom, body, foot, slipping) and its pitch track (a tonal glide up to about 420 Hz). Rejected: 641386
(foot skid on wood: mostly hiss), 593848 (slip on ice: a crunch), 408618 (slide on glass: reads as music), 365608 (shoe steps).

Unused downloads were deleted.
