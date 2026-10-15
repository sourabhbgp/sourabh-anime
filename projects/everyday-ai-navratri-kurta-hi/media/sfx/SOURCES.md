# Reel five sound sources (S1 rough bed, v5.2 bed retimed for the v5.3 voice)

Built by `make/bed.py` into `s1-bed.wav` (bed only) and `../voice/s1-mix.wav` (S1 voice + bed). Only CC0, public
domain or our own synthesized sound. No ElevenLabs sound effects, no BigSoundBank, no song (the garba song from the
pandal in SCENES.md is left out: no free, uncopyrighted garba recording was found). No music track in S1.
CC0 and public domain need no credit; the caption needs no line for these.

## Downloaded (Wikimedia Commons), in `src/`

| File | Page | Author | Licence | Used for |
|---|---|---|---|---|
| Sunday_in_the_city_street_noise1.ogg | https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise1.ogg | cori (pdsounds.org) | Public domain | street through the open shop front (19.0 s onward: a vehicle swells); copied from the fridge reel's `media/sfx/make/commons/` |
| Sunday_in_the_city_street_noise2.ogg | https://commons.wikimedia.org/wiki/File:Sunday_in_the_city_street_noise2.ogg | cori (pdsounds.org) | Public domain | second street layer (145.0 s onward), channels swapped for width |
| 442697-SBssa-Crowd_Talking_003.wav | https://commons.wikimedia.org/wiki/File:442697-SBssa-Crowd_Talking_003.wav | SoundSnap (uploader SBssa) | CC0 | indistinct shop crowd chatter (41 s and 77 s, two layers; Whisper finds no words in it) |
| Car_Horn.wav | https://commons.wikimedia.org/wiki/File:Car_Horn.wav | 15HPanska_Ruttner_Jan | CC0 | scooter horns: pitched up 1.3x and 1.35x, cut into short beeps (far horn at 0.55 s; the pause horn) |
| Bicycle-bell-1.wav | https://commons.wikimedia.org/wiki/File:Bicycle-bell-1.wav | Soundscape_Leuphana | CC0 | cycle rickshaw bell at 1.0 s |

## Synthesized in `make/bed.py` (our own code, no licence needed; treat as CC0)

| Sound | Function | Made from |
|---|---|---|
| Trial-room curtain SRRRK at 0 s | `curtain()` | a run of metal ring clicks (decaying inharmonic sines 2.4 to 6.8 kHz) slowing along the rod, plus a cloth swish (pink noise 0.9 to 6 kHz), small-room tail |
| Scooter engine revving past, 2.4 to 6.0 s | `engine()` | two-stroke pulse train 28 to 50 Hz (rev up, ease off), noise-burst exhaust, panned across |
| Plastic packets rustling (3 one-shots: 1.15, 3.5, 5.3 s) | `packet()` | random short crackle bursts 2 to 9 kHz, small-room tail |
| Dhol far away at the pandal (2.9 s and 7.12 s) | `dhol()` | bass head (pitch-dropping 95 Hz thump) and treble slaps (420 Hz + noise), low-passed, long open-air tail |

Helper functions (pink noise, smooth random drift, band filters, BS.1770 loudness) are adapted from
`projects/everyday-ai-mummy-birthday-2-hi/video-p2/sound-v3/room.py` and `lib.py` (our own code).

## Not used

- `projects/everyday-ai-ac-16-hi/media/sfx/amb-street-heat.mp3`: band-limited to sound distant and has a horn baked in
  at 2.2 s; the raw public-domain street recordings fit an open shop front better.
- Commons dhol recordings (DHOL BEAT.wav CC BY 3.0, Dhol Thap Punjab Folk CC BY-SA 4.0), the Indic hackathon chatter
  and the Cebu market (CC BY-SA 4.0): not CC0 or public domain.

## Draft 5 (2026-10-12): real recordings replace the synthesized curtain and garba (Sourabh heard clicking at 0:02 to 0:03)

Built by `make/s1_opener_mix.py` into `video/assets/audio/mix.wav` (opener + shop bed `s1-shop-bed-v4.wav` + voice).
Freesound files are the site's HQ previews (CC0 sounds), fetched with a generic User-Agent, in `src/freesound/`.
Each checked with the AST classifier (`make/ast_check.py`, MIT/ast-finetuned-audioset-10-10-0.4593); AudioSet has no
"curtain" class, so the curtain is judged on its metal-sliding labels.

| File | Page | Author | Licence | Used for | AST top labels (segment) |
|---|---|---|---|---|---|
| fs-344363_6128004.mp3 | https://freesound.org/people/amholma/sounds/344363/ | amholma ("Shower Curtain Slide") | CC0 | the trial-room curtain SRRRK on the cut: one pull, file 0.58 to 1.75 s, 4th-order top cut at 5 kHz, small room | Mechanisms 0.19, Gears 0.06, Ratchet/pawl 0.05, Creak 0.04 (0.3 to 2.4 s) |
| fs-172446_166333.mp3 | https://freesound.org/people/makbulchowdhury/sounds/172446/ | makbulchowdhury ("Dhol outside") | CC0 | the pandal dhol in the opener: file 4.0 s on, mono, top cut 4 kHz, open-air room, panned left | Music 0.76, Drum 0.64, Percussion 0.48, Bass drum 0.22 (4 to 8 s) |

Fetched and rejected (all CC0): curtain candidates 202014, 272436, 345102, 106132, 521218 (labels camera, coin, cash
register, shuffling cards), 466304 (one continuous noise, "Sliding door / Train"), 168006 (weak labels); dhol 418780
(wood-block and tubular-bell labels), 712286 (dhol-tasha, sharp tasha). Dandiya: no clean CC0 rhythm found (331476 is
one stick hit), so the dandiya clicks are dropped. Commons dhol files are CC BY-SA (not used).

Removed: the synthesized `curtain()` (impulse ring clicks; a sample-step scan found a click at 2.05 s in draft 4) and
`garba()` (dandiya/manjira click bursts). Kept synthesized: the cloth whoosh (filtered pink noise, smooth envelope,
now a 60 ms tail fade) and the scooter engine (opener only, 0 to 1.5 s). Click scan (`make/click_scan.py`, first 4 s):
draft 4 had 1 event over 8x local step (2.05 s); draft 5 has 0 (the softest flags at 5x are the real ring scrape at
2.0 to 2.3 s and the rickshaw bell at 0.5 s).

## S2 and S3, draft 1 (2026-10-12): `make/s2s3_mix.py`

Shop bed: the S1 draft 7 layers rebuilt as one continuous bed (same files and offsets, S1's normalizations), so S2
continues the same street and crowd recordings where S1 stops (its S1 stretch matches `s1-shop-bed-v7.wav` to 0.08 LU).

| File | Page | Author | Licence | Used for | AST top labels |
|---|---|---|---|---|---|
| `../music/fluffing-a-duck.mp3` | https://incompetech.com/music/royalty-free/index.html?isrc=USUAN1100593 | Kevin MacLeod | CC BY 4.0 | light playful music from S2's first frame, 17 LU under speech (picked over "Carefree" and "Monkeys Spinning Monkeys": least energy in the 1 to 4 kHz speech band, 4 % vs 9 % and 22 %) | - |
| `src/freesound/fs-819602_9141240.mp3` | https://freesound.org/people/EvilMania/sounds/819602/ | EvilMania ("Nikon D750 Shutter Sound") | CC0 | phone camera shutter on the tag photo (file 0.57 to 0.95 s) | Single-lens reflex camera 0.82, Camera 0.33 |
| `src/Plastic_bag.ogg` | https://commons.wikimedia.org/wiki/File:Plastic_bag.ogg | soerena | Public domain | soft packet crinkle as Mummy leans in (file 10.6 to 10.95 s) | Crunch, Crumpling/crinkling (weak, 0.1) |

Rejected (CC0): Freesound 636540 (android shutter: labels Crunch), 824848 (good labels, long noisy pre-roll), 831761,
738231 (Coin dropping). Commons "Canon T50 shutter noise" and "Holga shutter" are CC BY-SA (not used).

Caption credit for the music (last line):
Music: "Fluffing a Duck" by Kevin MacLeod (incompetech.com), licensed under CC BY 4.0, http://creativecommons.org/licenses/by/4.0/
