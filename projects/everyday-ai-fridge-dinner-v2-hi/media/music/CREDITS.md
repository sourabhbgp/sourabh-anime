# Music credits: everyday-ai-fridge-dinner-v2-hi

`music-kuchbhi.mp3`, 71.46 s (the reel's exact length), built by `../sfx/make/music.sh`:

- A, 0.00 to 45.10: "Pixel Peeker Polka - faster", from its first note (0.029 s). Lively comic
  polka for the fight.
- 0.6 s `acrossfade` (qsin) centred on 44.80 (Mummy's "Waah").
- B, 44.50 to 71.46: "Easy Lemon", from 2.67 s, so the start of its second phrase lands on 44.80.
  Light and warm, for the release.
- Each half matched to -16 LUFS (static gain), limiter -1 dBFS. The last 1.5 s dip 6 dB, not to
  silence: `build_mix.py` trims the tail below -28 dBFS and would loop a file that comes out
  shorter than the reel; it adds its own 3 s fade to silence. Checked: after that trim the file is
  still 71.46 s.

Why these: the storyboard's auditions measured for the share of energy in the speech band
(300 to 3400 Hz, less leaves room for the voice): Pixel Peeker Polka faster 0.14, Spazzmatica
Polka 0.29, Hammock Fight 0.84 (and 41.7 s, too short); Easy Lemon 0.06, Hamster March 0.86,
Wallpaper 0.07 (reel one's track, so not reused).

| File | s | Source | Licence |
|---|---|---|---|
| music-kuchbhi.mp3 | 71.46 | built here from the two below | CC BY 4.0 (both) |
| src/Pixel_Peeker_Polka_-_faster.mp3 | 202.0 | https://incompetech.com/music/royalty-free/mp3-royaltyfree/Pixel%20Peeker%20Polka%20-%20faster.mp3 | CC BY 4.0 |
| src/Easy_Lemon.mp3 | 126.4 | https://incompetech.com/music/royalty-free/mp3-royaltyfree/Easy%20Lemon.mp3 | CC BY 4.0 |

(`src/` is not kept in git.)

## Credit for the caption or pinned comment (copy exactly)

```
Music: "Pixel Peeker Polka - faster" and "Easy Lemon" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
```
