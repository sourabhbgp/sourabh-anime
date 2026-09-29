# YouTube Shorts version (made 2026-09-29)

The Instagram version (`../out/final.mp4` and every source outside this folder) is unchanged.
This folder holds only what differs for YouTube: the ending says "subscribe karo" instead of
"follow karo", and the last sticker reads "Subscribe karo".

| File | What it is |
|---|---|
| `script-ending-hi.txt` | the take's script: line 15 for context, the new line 16, a Beta guard line (cut off) |
| `take-ending.mp3` | ElevenLabs take 2 of 3 (Whisper heard it word for word; take 3 heard "subscription") |
| `16-comment.wav` | beat 16 cut from that take, 0.8 dB down to match the original, padded to 5.496 s |
| `timing.json` | the reel's timing with beat 16's new word times (same start, same length, 68.377 s) |
| `16-comment.html`, `16-comment.sfx.json` | the end-card scene: new sticker text, tap and click moved to the new "karo" (4.12 s) |

Output: `../out/final-youtube.mp4` (local, like every render).

## Rebuild

Copy the reel to a work folder, drop these files in place of their Instagram twins
(`media/voice/16-comment.wav`, `media/voice/timing.json`, `video/compositions/16-comment.*`),
then run the usual `collect_sfx.mjs`, `build_mix.py --music media/music/music-ab-weasel-cheerymonday.mp3`,
`build_video.py` and `npx hyperframes render --quality high`.

Upload text: `../publish-youtube.md`.
