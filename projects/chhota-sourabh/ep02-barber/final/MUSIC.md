# Ep 02 music plan (audio agent, 2026-11-28)

Watched: `betrayal-test/out/betrayal-test-v2.mp4` (7.3 s) and `reference/ref-reel.mp4` (27.8 s, sad English love song
from 0, -14.2 LUFS). Cut being built: irritation about 4.3 s, then the betrayal test, then about 2.75 s ending (about
14 to 15 s in all). The first stroke on the barber's arm is `music_in` in `final/timing.json`.

## 1. Where the music starts: a hard drop on the first brush stroke

My pick: **silence (shop room tone + snips, blow, grab) until the brush first touches the barber's own arm, then the
song comes in on that frame, first note or first sung syllable exactly on the contact.**

Why, for this cut:
- **The drop is the punchline.** The stroke is the laugh point (his smile switches to stunned on stroke one). A sad
  song arriving on that frame says "this is a heartbreak" at the exact moment he gets betrayed. The sound skills agree:
  a hard music move belongs on the story turn, and the stop or start is the joke.
- **The first 6 s are a comic set-up, not sadness.** Cross-eyed, the blow, the sealed lips, then a real smile when the
  brush is lifted. A sad song under that tells the ending early and kills the hope, and it covers the small sounds
  (snip, blow, the grab) that sell the gag.
- **Why the reference can start at 0 and we should not:** its whole reel is one quiet sad face with no smile and no
  gag; the song is the mood from frame one. Ours has a smile and a turn. Copy its song, not its placement.
- **The risk:** the first 6 s on the feed have no music. The picture hooks (tuft on the nose, cross-eyes), so I would
  accept it. If he wants to test it: post the drop version, and a trial reel with the same song from 0 (soft intro
  under the irritation, hook still on the stroke). Not proven either way; this is a guess.

## 2. Bollywood options for Edits (not "Achha Sila Diya")

Not checked inside Edits (I did not open his app): Sourabh searches each name. All five are big, widely used reel
songs, so they are likely there. In Edits: put the clip's start so the first syllable of the hook line lands on
`music_in`; use the song's "popular segment" nearest that line to find it fast.

| # | Song (film, year, singer) | Hook line to land on the first stroke | Mood fit |
|---|---|---|---|
| **1 (my pick)** | **Channa Mereya** (Ae Dil Hai Mushkil, 2016, Arijit Singh) | **"Channa mereya mereya"** ("Chan-" on the stroke) | The one-sided love song: the love goes to someone else, here his own arm. The most used heartbreak song on Hindi reels, known in one second by 18 to 34. Sincere, not jokey, so the small stakes make it funny, like the reference |
| 2 | Kya Hua Tera Wada (Hum Kisise Kum Naheen, 1977, Mohammed Rafi) | "Kya hua tera wada, woh kasam, woh irada" | A broken promise: the brush "promised" him. Funniest literal read. Risk: same retro meme family as "Achha Sila Diya", which he rejected |
| 3 | Dil Ke Armaan Aansuon Mein Beh Gaye (Nikaah, 1982, Salma Agha) | "Dil ke armaan aansuon mein beh gaye" ("aansuon" near the wet eyes) | The heart's wish washed out in tears: matches the ending exactly. Same retro-meme risk as 2 |
| 4 | Tujhe Kitna Chahne Lage (Kabir Singh, 2019, Arijit Singh) | "Tujhe kitna chahne lage hum" | Longing for the brush. Softer, fits better if the music starts from 0 (the hope part) than as a drop |
| 5 | Agar Tum Saath Ho (Tamasha, 2015, Alka Yagnik, Arijit Singh) | "Pal bhar thehar jaao, dil ye sambhal jaaye" | "Stay a moment": lands on the brush going back to the counter. Lovely, but the line is slow for a 9 s tail |

Edits caveats (from `docs/research/edits-music-placement-2026-11-17.md`): licensed songs drop out when saved to the
Mac, so checks are by playback in Edits; never boost the reel; YouTube and Facebook get the free-track master below.

## 3. Free fallback in our own file

**"Heartbreaking" by Kevin MacLeod**, solo piano, 72 BPM, 1:36. incompetech's own description of it: *"Disappointment
from hope."* That is this reel in three words. Not used in any posted reel (checked every `projects/*/publish*.md`).

- File: `final/music/heartbreaking-kevinmacleod.mp3` (downloaded 2026-11-28 from
  https://incompetech.com/music/royalty-free/mp3-royaltyfree/Heartbreaking.mp3, ISRC USUAN1100208, sha256 b888fa08...).
- Licence: Creative Commons Attribution 4.0 (CC BY 4.0).
- Shape (measured): 1.25 s of silence, then the first phrase starts on a strong single note at source 1.30 s;
  phrases restart every about 6.25 s (1.30, 7.6, 13.9, 20.1). Two phrases cover our whole tail: phrase one on the
  stroke, phrase two arrives around the wet-eyes ending.
- Runners-up looked at, not downloaded for use: "Stages of Grief" (piano, violin), "Plaint" (bassoon, harp), "The
  Parting" (oboe, strings: starts too slowly), "Memory Lane" (piano), "Dhaka" (sarod, dilruba: mysterious, not sad).

Caption credit (last line of the caption, copy exactly):

```
Music: "Heartbreaking" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
```

## 4. The mix (part 2, done 2026-11-28)

`final/out/final-v1-music.mp4` (video stream copied from `final-v1-nomusic.mp4`, which stays as the Edits base).
Rebuild: `.venv-voice/bin/python final/mix_music.py` (reads `final/timing.json`; args: music gain dB, bed duck dB).

| s | What the music does |
|---|---|
| 0 to 6.23 | None. Room tone, snips, blow, the grab, as the builder mixed them |
| 6.233 (frame 187, `music_in`) | Hard drop: the piano's first note attack lands on the first stroke contact (measured 6.23). Shop bed and foley glide 4 dB down over 0.4 s, never out; strokes 2 and 3 and the set-down knock still read |
| 6.23 to 10.5 | Phrase one under the strokes, set-down, looks up, looks back |
| 10.5 to 11.6 | Phrase one rings out. 0.95 s of its quiet decay tail (source 5.6 to 6.55) is cut with a 0.25 s crossfade, so the piano never drops out under the ending |
| 11.59 | Phrase two's first note on the wet-eyes cut (08r1, 11.60) |
| 13.27 to 14.47 | 1.2 s qsin fade out; the reel loops to S1-01a in room tone |

Levels: the source piano is quiet (about -35 dB RMS) and at first sat 5 to 10 dB UNDER the shop bed in the 300 Hz to
4 kHz band (the reel-eight masking problem). Gain +16 dB and the 4 dB bed duck put it 5 to 15 dB over the bed in that
band while the notes play. Bus: two-pass linear loudnorm to -15, then a 4x-oversampled limiter at -3 dBFS.

Measured on the final MP4 (after AAC): **-15.1 LUFS integrated, true peak -1.9 dBTP, loudest 3 s window -13.1 LUFS,
LRA 3.4 LU.** Mono fold-down -19.6 LUFS (4.6 LU below stereo: the piano is a wide stereo recording; nothing cancels,
every note still there). Not checked on a real phone with a fan on: that is the next check, by ear.
