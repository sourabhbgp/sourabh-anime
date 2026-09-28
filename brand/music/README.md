# Music

Carried over from the Scrapemill project; a stand-in until the brand picks its own sound. On Instagram, trending audio from the app's library is an alternative that the pipeline cannot add: decide per reel. The credit below goes in the reel's caption. `scripts/build_mix.py`
uses it by default; `--music <file>` swaps it for one video.

| File | Track | Licence |
|---|---|---|
| `wallpaper-kevinmacleod.mp3` | "Wallpaper" by Kevin MacLeod | CC BY 4.0 |

Caption credit (copy exactly):

```
Music: "Wallpaper" by Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
```

## How the mix uses it

- Matched to the voice's loudness, then 20 dB under the voice while anyone speaks, 13 dB under in
  pauses of 2 s or more, 10 dB under before the first and after the last word. It dips in
  0.25 s, just before a word, and comes back over 0.8 s. The curve is drawn from the word
  timings, not a compressor, so it never pumps on syllables.
- Looped with 3 s crossfades after its silent tail is cut, and trimmed from the front so the
  track plays out to the video's last second, with a 3 s fade.
- A `music-drop` scene cue cuts it for about a second before a reveal.
- Finished mix about -14 LUFS (YouTube's reference), peaks under -1 dB.

## Why Wallpaper

Chosen 2026-09-27 from 16 Kevin MacLeod tracks by measurement: the least energy in the speech
band (it leaves room for the voice) and the steadiest level of the shortlist. Runners-up, if a
video needs a different mood: "Airport Lounge" (lounge, 5:08) and "Late Night Radio" (lo-fi,
4:24), both at incompetech.com under the same licence. Video two used "Inspired" (still credited
in its description; it is not in this folder).
