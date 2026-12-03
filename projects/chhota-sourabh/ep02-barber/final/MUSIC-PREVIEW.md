# Ep 02: "Sar Jo Tera Chakraye" preview (PRIVATE, never posted)

Brief: `../AUDIO-PREVIEW-BRIEF.md`, fixes `../AUDIO-PREVIEW-FIX.md`, `../AUDIO-PREVIEW-FIX2.md`. Why this song:
`MUSIC-4-funny.md`.

**Current (v3c rules): `out/preview-sarjo-v3c.mp4`** (from `out/final-v3-nomusic.mp4`) **and `out/preview-sarjo-v4.mp4`**
(from `out/final-v4-nomusic.mp4`; same 19.23 s, shots and action cues), both -15.1 LUFS, peak -2.9 dBFS. Built by
`mix_clean.py v4` then `mix_preview.py v3 v3c -1` / `mix_preview.py v4 v4 -1`.
**For Edits: `out/final-v4-nomusic-clean.mp4`**: v4 picture with ONLY the scissors and brush sounds (-21.8 LUFS, peak
-0.4 dBFS; every sound at exactly its level in `final-v4-nomusic.mp4`, just without the bed). Add the song on top of it.
Superseded: `preview-sarjo-v3.mp4` (two clips, pop-in, jump, cut-off end), `preview-sarjo-v3b.mp4` (Sourabh "much
better", but the room/fan bed was "unnecessary noise", the start left a gap and the end could be better).

## Fix 2: what changed (v3c)

1. **No background noise.** `mix_clean.py` rebuilds the action sounds from `mix.py`'s sources and levels with the
   room tone and fan bed deleted, and also drops the 12 hair-landing ticks, the hair-fall ticks after the strokes and
   the lip puff (breath). Kept: the 4 snips, the 4 soft snips (7.13, 7.93, 8.67, 18.43), the pickup grip (9.40), the 3
   strokes (11.00, 11.53, 12.07), the set-down knock (13.37) and its small bounce (13.53). Checked: digital silence
   until the first snip at 0.26 s; silence between sounds.
2. **Start.** The song is in from frame 0 with a 0.4 s fade-in, and the fill bar's downbeat (source 56.63) lands
   exactly ON the first snip (0.267 s): the reel opens on the beat, snip and music together, no empty gap. The song
   moved 0.54 s earlier than v3b (still one contiguous stretch).
3. **Ending.** The song ends on the mukhda's last held "ghabraaye" (the phrase's resolution, bar 72.38): the note is
   heard in full for 0.2 s past its bar line, then a 2.4 s equal-power (qsin) fade from 16.22 to 18.62 over the held
   note ringing out, silent just before the interlude's downbeat (75.05 → reel 18.69), which is never heard. The last
   0.6 s is quiet except the barber's cold soft snip at 18.43, then the loop opens again on snip + downbeat, so the
   restart sounds intentional (the music "starts the next haircut").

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

## The edit (v3c): one contiguous stretch, no internal cut

The fix rule allowed dropping the second clip if no clean join exists. There is no "are beta sun" join on the same
beat position that keeps the mukhda landings in a 19 s reel, so v3b and v3c use **one unbroken run of the song: the fill bar
before mukhda 2 through mukhda 2's held last "ghabraaye"**. The ear hears one continuous song, no edit inside it.

| Reel time | Picture | Song (source s, bar) |
|---|---|---|
| **0** | Clean face, first hair falling | Song in from source 56.36 (the last beat of mukhda 1's held note), 0.4 s qsin fade-in; 3 dB under while the snips run (to 3.98) |
| **0.267** | **First snip** | **Downbeat of the fill bar (56.63)**: snip and beat together |
| 2.90 | Itch, hair on his face (puff 4.73, now silent) | **"Sar jo tera chakraaye"** (bar 59.26, mukhda 2 bar 1; sung from about 3.0 to 3.3) |
| 5.53 | Brush close-up 5.87, he stares | **"ya dil dooba jaaye"** (bar 61.89) |
| **8.17 / ~8.6** | Close stare (03c 8.27); **pickup cut 9.07** | Bar 64.53, **"aaja pyaare"** sung from about 8.6 (word start 64.9 to 65.08): half a beat before the pickup, within the one-beat rule |
| **10.90 / 11.32** | **Stroke 1 at 11.00** | **"paas hamaare"** ("come close to us" as the brush lands on the barber's own arm). Song rides 3 dB under across the three strokes (10.9 to 12.37) as one dip |
| **12.04** | **Stroke 3 at 12.07**, set-down 13.07 | **"kaahe ghabraaye"** (68.40); knock 13.37 under a 3 dB ride |
| **14.46** | **He looks up at the barber (14.27)** | **"kaahe ghabraaye"** again (70.82); "ghabraaye" held from 15.54 |
| 16.02 | Wet eyes 16.37 | Bar 72.38: the held note, the phrase's resolution |
| 16.22 to 18.62 | Wet eyes, last frames | 2.4 s qsin fade over the held note ringing out |
| 18.43 | Barber cuts on | Soft cold snip, almost alone |
| 18.62 to 19.23 | Last frame | Silent song (the interlude downbeat at 18.69 is never heard); the loop restarts on snip + downbeat |

Rides (v3c, under the song only; no bed exists now): 120 ms linear ramps, close hits merged into one window (snips 0 to 3.98, soft snips 7.0 to 8.9 at
-2 dB, strokes 10.9 to 12.37, knock 13.27 to 13.67), so nothing pumps. Song gain -1 dB, then two-pass loudnorm.

**Lines vs the plan (v3c):** "aaja" lands half a beat before the pickup cut, "paas hamaare" on stroke 1, the first
"kaahe ghabraaye" on stroke 3, and the second on the boy looking up at the barber, its held "ghabraaye" over his wet
eyes ("why are you upset?"), the ending joke. "Are beta sun" is dropped for a clean song.

## In Edits (Instagram post)

1. Load **`out/final-v4-nomusic-clean.mp4`** (scissors + brush only). Add "Sar Jo Tera Chakraye" (Pyaasa).
2. Find the SECOND "Sar jo tera chakraaye" (the repeat right after the first "kaahe ghabraaye"). Place the clip so that
   "Sar" starts at about 3.0 s; the instrumental fill bar before it then starts on the first snip (0.27 s), and
   "aaja pyaare" falls just before the pickup cut (9.07 s). Shortest fade-in.
3. Let it run uncut through "kaahe ghabraaye, kaahe ghabraaye" and into the held last note. Start the fade-out about
   16.2 s and end the clip at about 18.6 s (fade about 2.4 s), before the band's big hit starts the instrumental.
4. Keep the song a little under the snips at the start (Edits volume about 80 to 85%).
