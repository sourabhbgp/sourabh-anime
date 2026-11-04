# Reel 8 hook (S1) sound sources (2026-11-02)

All **CC0** (licence read on each Freesound page, Kenney's `License.txt`): no caption credit needed. No ElevenLabs
SFX, no BigSoundBank, nothing synthesized (a real recording existed for every layer). Freesound HQ previews (Ogg) in
`src/`, Kenney Impact Sounds in `kenney-impact/` (both git-ignored media). `make_stems.sh` cuts every stem below from
them: trims, mono fold, fixed filters, pitch, edge fades only; all time-varying moves are the mix's job
(`hook-test/SOUND-PLAN.md`). AST = MIT AST AudioSet top labels on the stem (loudness-normalised); short foley under
0.3 s always scores weak, as on earlier reels.

## Used in the v1 plan

| Stem | Source (title, author) | Page | Licence | Edits | AST (stem) |
|---|---|---|---|---|---|
| `amb-street-base.wav` | "Exterior Residential Area Ambiance Bangalore India", seventhsamurai | https://freesound.org/s/404900/ | CC0 | 24.0 to 38.0 s, stereo, highpass 50 Hz | Bird 0.41, Crow 0.32, Chirp 0.18 |
| `amb-mainroad-far.wav` | "Evening traffic at JP Nagar", bkowshik | https://freesound.org/s/439218/ | CC0 | 192.0 to 198.0 s (fewest horns), mono | Vehicle 0.48, Motorcycle 0.29, Rumble 0.08 |
| `amb-crows.wav` | "Crows of Calcutta", Calcuttan (house crows) | https://freesound.org/s/249567/ | CC0 | 2.93 to 8.93 s (first caw at 0.85 s), stereo, highpass 200 Hz | Crow 0.91, Caw 0.83 |
| `fan-air.wav` | "ceiling fan high speed smooth.flac", kyles | https://freesound.org/s/455671/ | CC0 | 3.0 to 19.0 s, mono, 70 Hz to 7 kHz | Vehicle 0.22, Field recording 0.16 (broadband air; see plan, open question 4) |
| `fan-tick.wav` | "Ceiling Fan.WAV", omardesigner | https://freesound.org/s/651321/ | CC0 | 1.0 to 17.0 s, mono, highpass 400 Hz | Rattle 0.25, Mechanisms 0.06 |
| `sp-scooter.wav` | "scooters pass by slow and medium speed.flac", kyles | https://freesound.org/s/450702/ | CC0 | 21.33 to 24.53 s (pass peak at 0.97 s), mono | Motorcycle 0.27, Vehicle 0.25 |
| `sp-dog.wav` | "Dog Barking Distance - 2.wav", SpaceJoe | https://freesound.org/s/485961/ | CC0 | 0.40 to 1.05 s (bark onset 0.04 s), mono | Bow-wow 0.18, Bark 0.15, Dog 0.15 |
| `fx-catch-cloth.wav` | "Blanket Movement 6", OwlStorm | https://freesound.org/s/320144/ | CC0 | 0.30 to 0.70 s, lowpass 6 kHz | weak (source window: Zipper (clothing) 0.11, i.e. fabric) |
| `fx-thumb-1.wav`, `fx-thumb-2.wav` | "Human_Rubbing-Skin-to-Skin.wav", LamaMakesMusic | https://freesound.org/s/403602/ | CC0 | 10.35 to 10.62 s; 12.33 to 12.62 s | weak (too short) |
| `fx-pull-slide.wav` | same file | https://freesound.org/s/403602/ | CC0 | 6.70 to 7.60 s, pitched -1 semitone (no time stretch), 0.95 s | Spray 0.40, Rub 0.04 (hissy: keep it low, see plan) |
| `fx-cord-tap-1.wav`, `fx-cord-tap-2.wav` | "Toe Nail Clipper on Bed Frame.m4a", norehouse1230 (small metal on a metal bed frame) | https://freesound.org/s/627027/ | CC0 | 6.48 to 6.60 s, lowpass 4 kHz; 11.36 to 11.48 s, lowpass 3.2 kHz | Scrape 0.13 / 0.08 |
| `fx-cord-rattle.wav` | same file | https://freesound.org/s/627027/ | CC0 | 13.70 to 14.15 s (clink cluster), lowpass 3.5 kHz | Coin (dropping) 0.26, Cutlery 0.10, Chink 0.03 |
| `fx-clip-off.wav` | "hair dryer clip onto plastic wall mount thud pull off.flac", kyles | https://freesound.org/s/454040/ | CC0 | 20.62 to 20.85 s (the pull off, before the 20.88 s thud), highpass 250 Hz | Knock 0.08 (weak) |
| `fx-click.wav` | "buttons click pastic.wav", rsellick | https://freesound.org/s/545527/ | CC0 | 16.46 to 16.62 s, highpass 150 Hz (the 1.09 s click clips in the source: rejected) | Finger snapping 0.05 (no button class in AudioSet; source window Chopping 0.25, Knock 0.07: a dry plastic knock) |
| `fx-click-rail.wav` | Toe Nail Clipper on Bed Frame, norehouse1230 | https://freesound.org/s/627027/ | CC0 | 9.34 to 9.46 s, lowpass 6 kHz | source window Crack 0.25, Chink 0.04 |

Voices are not here: `media/voice/hook/` (ElevenLabs cast, see its `NOTES.md`).

## Alternates (built, not in v1)

| Stem | Source | Page | Licence | Why held |
|---|---|---|---|---|
| `alt-cooker-whistle.wav` | "Pressure cooker whistle .m4a", Jibanshil | https://freesound.org/s/536520/ | CC0 | AST Hiss 0.76, Steam 0.58 (real); one specific too many under her calls |
| `alt-temple-bell.wav` | "2HinduTemplesBells2.wav", LoopUdu | https://freesound.org/s/271627/ | CC0 | Bell 0.50; tonal, competes with her pitch; used on reel seven |
| `alt-rail-tap-kenney.wav` | Kenney Impact Sounds `impactMetal_light_000` | https://kenney.nl/assets/impact-sounds | CC0 | Ding 0.62, Clang 0.43: rings too long for a cord tap |
| `alt-cord-rattle-vacuum.wav` | "Vacuum Chord Being Pulled Out 03 - Rattle", swiftoid | https://freesound.org/s/184311/ | CC0 | reads Engine 0.10; the bed-frame clinks read truer |

## Rejected

- 470591 "Old Ceiling Fan Running" (mrrap4food, CC0, used on reel seven S5): strong 85 ms periodic buzz
  (autocorrelation 0.56), AST Engine / Idling: the "machine" Sourabh rejected.
- 343793 (zmadyun) reads Vehicle / Motorboat; 572941 (zach_ramirez) reads Wind noise; 345230 (liferecorded) has a
  0.3 s ratchet beat (autocorrelation 0.26): all CC0, all kept in `src/` only.
- 136259 kaak.wav (Calcuttan): crows too close and loud for a sky shot. 843416 dog: AST Hoot / Owl.
- 151778 Clip In, 615059 remote button, 760624 small switch (AST Scissors 0.77), 69658 skin3 (Meow), 184305,
  856380, 856388: weaker or wrong reads.
