# Scene 3 music: "Simple Duet" (2026-11-17)

Track: "Simple Duet", Kevin MacLeod (incompetech.com), CC BY 4.0, `../music-cands-film/p2-simple-duet.mp3` (credit line
in that folder's CREDITS.md). Built by `mix_s3_music.py` over the approved v2 stems (unchanged; the stems rebuild
`S3-FINAL.wav` to -108 dB residual). Out: `S3-FINAL-music.wav/.mp3`, `stems-music/music.wav`, `music.json` (the plan
as built). No-music master kept: `S3-FINAL.wav`. Video: `anim/S3/S3-slideshow-v3.mp4` (+ `-30fps`), top of `watch.html`.

Bar grid (librosa, .venv-parler): beat about 1.0 s. Piano opening 0:00 to 0:17.5, near-silent dip 0:18 to 0:20.5,
violin enters 0:21.1, sub-phrase dip 0:30.5 to 0:31.0, next phrase 0:31.44. The lift: soft passage 2:22 to 2:27.7, full
entry on 2:28.42 (about 16 dB louder), sub-phrase end about 2:34.

Levels are dB vs speech (the whole track levelled to -18 LUFS, as the stems), then Scene 1's master gain and limiter.

| Cue | Source in to out | Scene in to out | Level | What it does |
|---|---|---|---|---|
| (3A) | none | 0 to 13.2 | | The room breathes; nothing under her message (9.18 to 12.4) |
| M1 | 0:15.1 to 0:31.5 | 13.2 to 29.6 | -40 at 13.4, -18 by 15.6; -17 to -15 from 19.2; -21 under Friend A (23.15 to 26.33, dip from 0.35 s before); back to -16 over 1 s; out 28.0 to 29.6 | 1 s of room after the stop, then the end of the piano opening, sad and low, under the phone's knock; the track's own near-silence under his breath (16.3); the violin enters with the 3C dissolve (19.2), warmer; it leaves on its sub-phrase dip inside the 3D dissolve |
| M2 | 2:24.7 to 2:33.8 | 27.9 to 37.0 | soft passage at -12 (it is about 16 dB under its full part); full entry at -18 on the smile (31.6), -17 to 33.4; -21 at the rain (34.1), -28, -40, gone by 37.0 | "The lift": its soft passage overlaps M1's phrase end in the dissolve, its full entry lands on the smile, kept small; thins as the rain starts, never under the held breath (37.35), blanket or catch (40.15) |
| (3E) | none | 37.0 to 40.9 | | Dry crying |
| M3 | 0:30.7 to 0:35.4 | 40.9 to 45.6 | -34 at 41.3, -21 at 42.4, -19 at 44, -18 at the end | The main passage resumes exactly where M1 paused (0:31.44 on the 3F dissolve centre 41.6), gently; still playing at the scene end |

Also: the music's 1 to 4 kHz band is cut 2.5 dB under Friend A's line and his long breath. "The ending" (3:03) is not
used: kept for Scene 7.

**For Scene 4:** at Scene 3's end the track is at source 0:35.44, level -18 vs speech, mid-phrase; its phrase end is
about 0:39 (then its own dip 0:39 to 0:42.5, next phrase 0:42.78). Continue from 0:35.44, no jump.

## Gates (`check_s3_music.py`)

- Integrated -18.7 LUFS (no-music master -18.6), true peak -1.9 dBTP, max short-term -13.0; MP4 after AAC -18.7 / -1.6.
- Clicks 0, dropouts 0, mono fold-down loss 0.45 dB.
- Friend A's line 16.9 dB over the music, 15.7 over music + bed (phone band). The other lines have no music under them.
- Music vs the room+fx bed (300 Hz to 4 kHz): 3B entry +6 to +11 dB (the room is very quiet), then the track's own dip
  under the knock and breath (16 to 17 s); 3C +7 to +14 between lines; 3D +3 to +10; 3F +1.5 to +6 (the stall bed).
  One planned soft spot at 29 s (-4.6): M1's phrase end handing over to the lift's soft passage under the dissolve.
- Music at the held breath, blanket and catch: below -89 dBFS (silent).
