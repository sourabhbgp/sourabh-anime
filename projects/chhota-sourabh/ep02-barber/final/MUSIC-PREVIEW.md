# Ep 02: "Sar Jo Tera Chakraye" preview (PRIVATE, never posted)

Brief: `../AUDIO-PREVIEW-BRIEF.md`, fix `../AUDIO-PREVIEW-FIX.md`. Why this song: `MUSIC-4-funny.md`.

**Current: `out/preview-sarjo-v3b.mp4`** (from `out/final-v3-nomusic.mp4`, 19.23 s, -15.0 LUFS, peak -2.7 dBFS),
built by `mix_preview.py v3 v3b -1`. **Also `out/preview-sarjo-v4.mp4`** (from `out/final-v4-nomusic.mp4`, same
19.23 s and shot times, -15.0 LUFS, peak -3.0 dBFS), built by `mix_preview.py v4 v4 -1`: identical song placement.
Superseded: `out/preview-sarjo-v3.mp4` (two clips, a hard pop-in, a jump into "are beta sun" and a cut-off end:
Sourabh "feels very off").

Song source: `music/preview/sarjo.wav` (git-ignored), YouTube "Sar Jo Tera Chakraye [4K] Color Song : Johnny Walker |
Mohd Rafi | Pyaasa (1957)" (https://www.youtube.com/watch?v=FPmJzFCHoUw, 4:44). That upload opens with an 8 s spoken
channel promo, so its seconds are NOT Edits' seconds: line it up in Edits by the WORDS and bars below.

## The song as music (beat analysis, librosa, `sarjo.wav`)

- **Tempo about 91 BPM** (beat 0.66 s; 0.65 to 0.67 through the mukhda, slight live drift), **4/4, bar about 2.64 s**.
  Meter: bass accents repeat every 4 beats (autocorrelation 0.42 at lag 4, 0.13 at lag 2, 0.0 at lag 3); eighth notes
  between beats (swing feel), no triplet grid.
- **Bar lines** (beat 1 = where "Sar" starts each mukhda and where the interlude's big hit lands): 43.49, 46.10,
  48.75, 51.37, 54.01, 56.63, 59.26, 61.89, 64.53, 67.16, 69.76, 72.38, 75.05 (interlude hit), 77.69.
- **Form:** each mukhda is 6 bars: bar 1 "Sar jo tera chakraaye", bar 2 "ya dil dooba jaaye", bar 3 "aaja pyaare",
  bar 4 "paas hamaare, kaahe ghabraaye", bars 5 to 6 the held "ghabraaye" and a fill. Mukhda 1 = bars from 43.49,
  mukhda 2 = bars from 59.26 (mukhda 2 adds a second "kaahe ghabraaye" in bar 5 and holds it through bar 6), then the
  interlude from 75.05.

## The edit: one contiguous stretch, no internal cut

The fix rule allowed dropping the second clip if no clean join exists. There is no "are beta sun" join on the same
beat position that keeps the mukhda landings in a 19 s reel, so v3b uses **one unbroken run of the song: the fill bar
before mukhda 2 through mukhda 2's held last "ghabraaye"**. The ear hears one continuous song, no edit inside it.

| Reel time | Picture | Song (source s, bar) |
|---|---|---|
| 0 to 0.81 | First snip, itch | Room tone only (the reel loops in here) |
| **0.81** | Itch | **Entry on the bar line 56.63** (the fill bar after mukhda 1, no voice), 0.5 s equal-power fade-in, so the band is "already playing". 3 dB under while the snips run (to 3.98) |
| 3.44 | Hair on his face, the puff 4.73 | **"Sar jo tera chakraaye"** (bar 59.26, mukhda 2 bar 1) |
| 6.07 | Brush close-up (5.87), he stares | **"ya dil dooba jaaye"** (bar 61.89) |
| **8.70 / ~9.1** | **Pickup cut 9.07** | Bar 64.53, **"aaja pyaare"** sung from about 9.1 (whisper word start 65.08 → 9.26) |
| **11.0 to 12.07** | **Three strokes on the barber's arm** | **"paas hamaare"** (11.4 / 11.8: "come close to us", while the brush goes to the barber himself). Song rides 3 dB under across the three strokes as one dip |
| 12.58 | Last stroke, set-down 13.07 to 14.27 | **"kaahe ghabraaye"** (68.40), knock at 13.37 under a 3 dB ride |
| **15.00** | He looks up at the barber, then back at the brush | **"kaahe ghabraaye"** again (70.82), "ghabraaye" held from 16.1 |
| 16.37 to 17.78 | Wet eyes | The held "ghabraaye" |
| 17.78 to 19.18 | Wet eyes, last frame | 1.4 s qsin fade on the held note, silent by 19.18 (source 75.00) |
| 19.23 | Loop frame | Where the next bar line (75.05, the interlude hit) would fall: the loop lands on the downbeat, unheard |

Rides: 120 ms linear ramps in and out, close hits merged into one window (snips 0 to 3.98, soft snips 7.0 to 8.9 at
-2 dB, strokes 10.9 to 12.37, knock 13.27 to 13.67), so nothing pumps. Song gain -1 dB, then two-pass loudnorm.

**Lines vs the plan:** "aaja" lands on the pickup (within 0.2 s), "paas hamaare" on the strokes, and the comfort line
"kaahe ghabraaye" now falls twice: on the set-down and on the boy's wet eyes ("why are you upset?"), which is the
ending joke. "Are beta sun" is dropped for a clean song.

## In Edits (Instagram post)

1. Load the final no-music MP4. Add "Sar Jo Tera Chakraye" (Pyaasa).
2. Find the SECOND "Sar jo tera chakraaye" (the repeat right after the first "kaahe ghabraaye"). Start the clip one
   bar (about 2.6 s, the little instrumental fill) before it, at 0.8 s on the timeline, so "Sar" falls at about 3.4 s
   and "aaja" on the pickup cut (9.07 s in v3). Add a short fade-in.
3. Let it run, uncut, through "kaahe ghabraaye, kaahe ghabraaye". End the clip at the last frame (19.23 s), before the
   band's big hit starts the instrumental, with a fade-out of about 1.4 s on the held "ghabraaye".
4. Keep it a little under the snips at the start (Edits volume about 80 to 85%).
