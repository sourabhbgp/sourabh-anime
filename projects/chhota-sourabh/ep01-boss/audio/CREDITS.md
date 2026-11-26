# Credits: Chhota Sourabh ep 01 "Ghar Ka Naya Boss" audio (2026-11-27)

Free sources only. Nothing from ElevenLabs except the voices; no Pixabay, no CC BY-SA or NC.

## Voices (ElevenLabs Text to Dialogue, eleven_v4, stability 0.0, about 2,020 characters in total)

| Role | Voice | id |
|---|---|---|
| Papa | cast PAPA (our Voice Design voice) | cxcIb9XWNl2qKGZzAhga |
| Mummy | cast MUMMY (Kahani) | ZthnDvLLxYzM9qeFVSJe |
| Sourabh, version A | Bholu - Cute, Innocent Kids Character (library) | 5krdMTA5HonvWAlY2vSx |
| Sourabh, version B | Mini - Lively Cute Little female (cast BOY) | nUX4UWK0Tf1qh5zvFZWR |

## Music (CC BY 4.0: credit required)

| Track | Artist | Where | File |
|---|---|---|---|
| Hand Trolley | Kevin MacLeod (incompetech.com) | day: enters on the sunglasses reveal, out at the night cut | `src/music/hand-trolley.mp3` (from `projects/everyday-ai-mummy-birthday-hi/media/music/`) |
| Reunited | Kevin MacLeod (incompetech.com) | the hand grip, to the end | `src/music/reunited.mp3` (same folder, `candidates/`) |

Neither track is in any posted reel (checked `projects/*/publish*.md`). Caption credit (last line of the caption):

```
Music: "Hand Trolley" and "Reunited" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
```

## Sounds (Freesound, Creative Commons 0; licence read on each page 2026-11-27; no credit required)

Files are the HQ previews already in the repo (`projects/darwaza-hi/audio/*/sfx/src/`), copied to `src/sfx/`.

| id | Title | Author | Used for |
|---|---|---|---|
| 803447 | Ceiling fan in silent room | Valerie-Vivegnis | day room tone, faint fan |
| 752071 | Dubai Birds Common Myna and House Sparrow | qubodup | day birds outside the window |
| 612272 | AMBTraf Distant Traffic Ambience, Kids, Birds, 7 am, Mumbai | thesfxcompany | far traffic wash (low-passed 1.8 kHz) |
| 450702 | scooters pass by slow and medium speed | kyles | one far scooter in the long gap after the hook |
| 451946 | crickets night urban park or residential backyard ... India | kyles | night crickets |
| 635732 | room tone quiet apartment kitchen night ... ambient hum | kyles | night room tone, the fridge-like hum far off |
| 434841 | Kitchen Wall Clock Ticking 2 | giddster | the hall clock at night |
| 232932 | Sliding Wooden Chair | bmusic92 | he slides off the chair |
| 552615 | Small_Hard_Lay_Down_Wood_Table_01 | Joao_Janz | phone set down |
| 275584 | plate slide over table | hinzebeat | biscuit plate |
| 481075 | Foley - Cotton clothes rustling - Fabric movement | khenshom | the night step and retreat, Mummy coming to the door |

## Ours

- The sunglasses "ting-ting" glint: two soft bell tones synthesized in `tools/build.py` (`glint()`).
- Room reverbs: synthesized impulse responses in `tools/build.py` (`ir()`).
