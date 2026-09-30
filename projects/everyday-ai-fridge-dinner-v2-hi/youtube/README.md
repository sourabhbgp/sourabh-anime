# YouTube Shorts version (made 2026-09-30, after the Instagram reel was approved and posted)

The Instagram version (`../out/final.mp4` and every source outside this folder) is unchanged.
Only the ending differs: the narrator says "Comment karo, aur subscribe karo" and the end sticker
reads "Subscribe karo" with a bell (was "Follow karo" with a plus).

| File | What it is |
|---|---|
| `script-ending-hi.txt` | the take's script: line 16 for context, the new line 17, a Beta guard line (cut off) |
| `take-ending.mp3` | ElevenLabs take 2 of 3 (all three said it right; take 2 was nearest the original length) |
| `17-comment.wav` | beat 17 from that take, padded to 7.042 s (the Instagram beat's length) |
| `timing.json` | the reel's full timing with beat 17's new word times ("subscribe" 4.96, "karo" 5.30) |
| `17-comment.html`, `17-comment.sfx.json` | the end scene: "Subscribe karo" pops at 4.80, tap and click on "karo" at 5.30 |

Output: `../out/final-youtube.mp4` (local). Upload text: `../publish-youtube.md`.

## Rebuild

Copy the reel to a work folder (scratchpad), drop these files in place of their twins
(`media/voice/17-comment.wav`, `media/voice/timing.json`, `video/compositions/17-comment.*`), then
`collect_sfx.mjs`, `build_mix.py --music media/music/music-kuchbhi.mp3`, `build_video.py` and
`npx hyperframes render --quality high --output ../out/final-youtube.mp4`.
