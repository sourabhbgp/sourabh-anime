# Thoda Waqt Scene 1: sound credits

All sounds are CC0 (public domain dedication) from Freesound, downloaded as the site's high-quality mp3 previews with a
generic User-Agent (2026-11-16). No credit is legally required; listed for the record. No music, no narrator.
Voices: ElevenLabs (cast keys GIRL and BETA, `brand/voice/cast.json`), our subscription. His breaths and held-in crying
are his own voice (BETA, non-verbal ElevenLabs take, `breath/`), not ElevenLabs sound effects.

| File (`sfx/src/`) | Source | Author ("title") | Licence | Used for (`mix_s1.py`) |
|---|---|---|---|---|
| fs-217236_4054839.mp3 | https://freesound.org/s/217236/ | roofusj ("steady rain in the city.wav") | CC0 | the rain bed, the whole lane, file 31 s on, one unlooped stretch |
| fs-673481_1661766.mp3 | https://freesound.org/s/673481/ | felix.blume ("Rain on the ground, recording close to the drops...") | CC0 | close splats on the lane around him (file 30 s on); the shaken-drop patter on her shrug (file 95 s) |
| fs-465698_4995514.mp3 | https://freesound.org/s/465698/ | realgone ("rain water downpipe.wav") | CC0 | the downpipe by his gate, picture left (file 60 s on) |
| fs-616617_97550.mp3 | https://freesound.org/s/616617/ | TRP ("120804 Rain, under umbrella, on fabric, like static, binaural.wav") | CC0 | rain drumming on her umbrella, frame right, moving off as she leaves (file 12 s on) |
| fs-638843_1661766.mp3 | https://freesound.org/s/638843/ | felix.blume ("Footsteps under the rain with rubber boots...") | CC0 | her five soft steps leaving, fading right |
| fs-207139_2568776.mp3 | https://freesound.org/s/207139/ | ahill86 ("PuddleSplash.wav") | CC0 | her one puddle step, breaking his reflection (27.55 s) |
| fs-506526_10890814.mp3 | https://freesound.org/s/506526/ | wildtofurkey ("JumpIntoPuddle.wav") | CC0 | the splash of his knee (with a synthesized low thud under it) |
| fs-546279_4937681.mp3 | https://freesound.org/s/546279/ | Mega-X-stream ("Single drip - dripping") | CC0 | drips off his knuckles (S1-05p) |
| fs-667386_14357477.mp3 | https://freesound.org/s/667386/ | MasterSuite ("droplet") | CC0 | the tear landing on his hand (band-passed, about 27 dB under speech) |
| fs-166325_2104797.mp3 | https://freesound.org/s/166325/ | deleted_user_2104797 ("Water_drop_9.wav") | CC0 | the drop into the puddle by his knee (S1-08i2) |

Every file was checked with the AST classifier (`ast_check.py`); rejected on that check: 796562 umbrella (speech in the
take), 81730 sidewalk drips ("chewing"), 553238 and 531566 puddle steps (crunch, clip-clop).

Edits (all ours): trims, filters, fades, panning, slow random gain drift, the muffle on the stunned beat, a short
synthesized outdoor slap on the voices, the synthesized knee thud.

Unused downloads were deleted.

## Music (round 5 options, laid by `mix_s1.py --music music-plans/<n>.json`; files and research in `music-cands/`)

Licences read on each track's own page by the research agent (`music-cands/CANDIDATES.md`). Caption credit for the
one Sourabh picks (last line of the caption):

| Option | Licence | Credit line |
|---|---|---|
| 1 Penumbra | CC BY 4.0, https://www.scottbuckley.com.au/library/penumbra/ | Music: "Penumbra" by Scott Buckley, released under CC-BY 4.0. www.scottbuckley.com.au |
| 2 The Way It's Supposed To Be | CC BY 3.0, https://ccmixter.org/files/tobias_weber/47947 | Music: "The Way It's Supposed To Be" by tobias_weber, from "Sanity" by aussens@iter and "Ain't The Way It's Supposed To Be" by Dave Merrick and Doxent Zsigmond (ccmixter.org), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0) |
| 3 Trio for Piano, Cello, and Clarinet | CC BY 4.0, https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100033 | Music: "Trio for Piano, Cello, and Clarinet" by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). Cut and mixed under our voices. |
| 4 Prelude in E minor, Op. 28 No. 4 | CC BY 3.0 (dual GFDL; we use CC BY), https://commons.wikimedia.org/wiki/File:FChopinPreludeOp28n4.OGG | Music: Prelude in E minor, Op. 28 No. 4 by Frederic Chopin, recording by Porticodoro / SmartCGArt Media Productions (Wikimedia Commons), licensed under CC BY 3.0 (creativecommons.org/licenses/by/3.0) |
| 5 Helena's Lament | CC BY 4.0, https://www.silvermansound.com/free-music/helenas-lament | Music: "Helena's Lament" by Shane Ivers - https://www.silvermansound.com (CC BY 4.0) |

Option 6 (`music-06-ref-snehithane-PRIVATE`) is NOT licensed: "Snehithane (Reprised Version)" by Varun Sunil (an
instrumental reprise of A. R. Rahman's "Snehithane", identified by Shazam), the audio of Sourabh's reference reel (harry.kehl
upload), a local feel test only. If chosen, it can only be added inside the Instagram app (Use audio / Edits),
never in our MP4 or on YouTube (`music-cands/CANDIDATES.md` section 11).
