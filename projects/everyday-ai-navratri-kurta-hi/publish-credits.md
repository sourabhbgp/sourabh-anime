# Reel five: music and sound credits for posting

Checked 2026-10-13 against the scripts that build the reel's audio: `media/sfx/make/reel_mix.py` (writes
`video/assets/audio/reel-mix.wav`, v6.6) and `media/sfx/make/s1_v7_mix.py` (writes the S1 part, `video/assets/audio/mix.wav`
and `media/sfx/s1-shop-bed-v7.wav`, which `reel_mix.py` loads). Every file those two scripts read is listed below.
Licences and pages as recorded in `media/sfx/SOURCES.md`.

## Music (needs credit)

| Title | Artist | Where | File | Licence |
|---|---|---|---|---|
| Fluffing a Duck | Kevin MacLeod | from S2's first frame to the end, ducked under every line (no music in S1) | `media/music/fluffing-a-duck.mp3` (ID3: title "Fluffing a Duck", artist Kevin MacLeod, album "Royalty Free", 2010) | CC BY 4.0, https://creativecommons.org/licenses/by/4.0/ ; page https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100593 |

The only music file in either script. The voices are ElevenLabs (ours); no song.

## Sounds (no credit needed)

| File | Used in | Licence |
|---|---|---|
| `src/Sunday_in_the_city_street_noise1.ogg`, `noise2.ogg` (Commons, cori / pdsounds.org) | street bed, whole reel | Public domain |
| `src/442697-SBssa-Crowd_Talking_003.wav` (Commons, SBssa) | shop crowd murmur, whole reel | CC0 |
| `src/freesound/fs-172446_166333.mp3` (Freesound, makbulchowdhury, "Dhol outside") | far pandal dhol, S1 opener | CC0 |
| `src/Bicycle-bell-1.wav` (Commons, Soundscape_Leuphana) | rickshaw bell, S1 opener | CC0 |
| `src/freesound/fs-819602_9141240.mp3` (Freesound, EvilMania, shutter) | phone shutter on the tag photo, S3 | CC0 |
| whoosh, scooter engine (synthesized in our own scripts) | S1 | our own code |

CC0 and public domain need no attribution, so the caption credits the music only.

## Caption credit line (last line of the caption)

Music: "Fluffing a Duck" by Kevin MacLeod (incompetech.com). Licensed under Creative Commons: By Attribution 4.0 (creativecommons.org/licenses/by/4.0). Cut and mixed under our voices.

## Flags

1. Checked from the scripts, not by listening to the final MP4: if the final render uses a different mix than
   `reel-mix.wav`, re-check.
2. The incompetech track page was not opened from here (URL from `SOURCES.md`).
