# Film 02 audio v5: checks

## 1. Line loudness: ours vs the posted reel (same words, short integrated, LUFS)

| line | starts on | ours | posted | diff |
|---|---|---|---|---|
| L01 Aaj Sourabh ki Mummy ka birthday hai.. | S1-01 | -10.7 | -12.0 | +1.3 |
| L02 Beta! Dekho na... kaisi lag rahi hoon? | S1-03 | -11.4 | -13.3 | +1.9 |
| L03 Haan haan... theek lag rahi ho. | S1-03 | -12.6 | -12.8 | +0.2 |
| L04a Beta, | S1-06 | -9.6 | -11.2 | +1.7 |
| L04b mujhe mandir tak le... (muffled, from  | S1-07 | -16.2 | -10.7 | -5.5 |
| L05 Lo beta, mandir ka prasad. Tumhari pas | S3-02 | -10.0 | -11.1 | +1.1 |
| L06 Mummy, baad mein! Rakh do wahin. | S3-03 | -11.2 | -12.9 | +1.7 |
| L07a Beta! Aaj kheer banaun ya gajar ka | S5-01 | -9.0 | -10.8 | +1.7 |
| L07b halwa? Aaj toh... (far, through his do | S5-03 | -18.1 | -15.0 | -3.1 |
| L08a Kya hai yaar Mummy! | S5-03 | -9.6 | -10.5 | +1.0 |
| L08b Subah se dimaag kha rahi ho! Jo banana | S5-05 | -10.5 | -11.7 | +1.2 |
| L09 Khaana rakh diya hai, beta... jab time | S5-16 | -9.6 | -11.7 | +2.1 |
| L10a Bhaiya! Mummy ko birthday wish kiya na | S7-03 | -12.4 | -13.0 | +0.6 |
| L10b Kya gift diya? (phone speaker) | S7-04 | -12.8 | -13.8 | +1.0 |
| L11 kaisi lag rahi hoon? (echo) | S7-06 | -14.4 | -17.0 | +2.7 |
| L12 kaju katli bhi laayi hoon (echo) | S7-07 | -15.4 | -17.9 | +2.5 |
| L13 dimaag kha rahi ho! (echo, louder) | S7-08 | -11.8 | -13.5 | +1.7 |
| L14 Gyarah baj chuke hain... dukaanein bhi | S8-01 | -11.0 | -12.1 | +1.1 |

Hook: the posted hook raised by the film gain (+3.00 dB); the limiters take its loudest peaks down by at most 3.3 dB

## 2. Her call: hook -9.8 vs S5 body -9.0 LUFS: difference +0.8 LU (target within 1)

## 3. Music vs room bed, 300 Hz to 4 kHz (2 s windows with no speech)

Lowest margins (music minus room+foley, dB): 142s -96.8, 44s -96.8, 50s -89.1, 46s -83.7, 48s -82.5, 52s -43.6, 140s -12.6, 100s -3.1, 42s -2.7, 104s -0.9

Windows where room+foley is louder than the music in the band: 10 of 47 (expected only on the loud game S5-03/S7-01, the temple bell, the clang, foley hits)

## 4. Master: integrated -14.2 LUFS, true peak -1.8 dBTP, loudest 3 s window -9.8 LUFS at 0.0 s

| scene | start | short-term median | max |
|---|---|---|---|
| HOOK | 0.00 | -22.0 | -9.8 |
| S1 | 13.90 | -13.1 | -11.5 |
| S2 | 33.75 | -16.8 | -14.1 |
| S3 | 54.75 | -11.7 | -10.5 |
| S4 | 69.75 | -16.8 | -15.7 |
| S5 | 84.75 | -15.2 | -10.1 |
| S6 | 117.74 | -17.2 | -14.9 |
| S7 | 141.24 | -16.5 | -13.0 |
| S8 | 172.17 | -13.8 | -10.4 |

## 5. Phone sim (mono, 300 Hz to 6 kHz): dialogue over everything else, per line (dB, want 10 or more)

LA3 -3.5, LA2 3.1, LA1 5.0, L04b 9.0, L07b 13.2, L01 13.4, L12 14.3, L09 14.7, L14 14.8, L02 14.8, L13 15.2, L05 15.3, L11 16.7, L10b 16.7, L10a 20.0, L06 20.1, L03 22.0, L08a 23.5, L08b 27.0, L04a 28.1, L07a 28.3

Mono fold-down: integrated stereo -14.2 vs mono -14.8 LUFS

## 6. timeline.json total 189.670 s, wav 189.670 s (OK)
last cut ends 187.670 (picture end 187.67), tail 2.0 s
em-dash check: none

## 7. Body limiter: largest gain reductions (dB at time): -2.1 at 156.45, -2.0 at 57.20, -1.9 at 35.80, -1.9 at 15.10, -1.9 at 179.45, -1.9 at 14.05, -1.9 at 15.60, -1.8 at 156.50
