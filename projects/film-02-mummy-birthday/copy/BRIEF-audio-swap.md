# Brief: audio + AI-scene swap (Sonnet, mechanical)

Run from the repo root. Work only in `projects/film-02-mummy-birthday/copy/` (plus reading other folders). Do not commit.

## Context
Film 02 = a frame-by-frame copy of the posted reel `copy/orig/posted.mp4` (2:20.8, 1080x1920, 30 fps), remade at
1920x1080, with ONE scene swapped: the posted reel's "Ask Maps" scene (S2, Mummy asking the phone app, then walking out
of the metro) is replaced by film 02's temple-trip struggle (rough-v2 cuts S2-06 to S2-10).

Posted reel layout (version C): hook 417 frames (13.90 s), then version B's scenes cut to frame counts computed in
`projects/everyday-ai-mummy-birthday-hi/video-v9c/join-c.sh` and `video-v9b/join-b.sh` (scene starts from
`video-v9b/voice/assembly-b.json`: S1 0.00, S2 19.17, S3 33.41 ... B time; add 13.90 for C time). Compute the exact
frame boundaries of S2 in the posted file the same way the join scripts do, and verify by looking at frames either side.

Struggle source: `projects/film-02-mummy-birthday/render/rough-v2.mp4` (16:9) with its audio
`projects/film-02-mummy-birthday/audio/film-audio-v5.wav`; cut ids and times in
`projects/film-02-mummy-birthday/audio/timeline.json` (S2-06 to S2-10, about 40.75 to 54.75 s). Use timeline.json for
the exact in and out (the struggle starts as she steps out alone and ends at her front door, S2-10).

## Deliver
1. `copy/audio/copy-audio.wav` (48 kHz stereo): posted audio up to the S2 start, the struggle's audio (voice + its sound
   + music), posted audio from S3 on. Seams: music must not jump. Use short equal-power crossfades (0.3 to 1.0 s) at
   the seams, landing on silence or a music phrase end where possible; no clicks; loudness of the struggle matched to
   the posted mix around it (measure with ffmpeg ebur128, match within 1 LU). Keep the posted audio otherwise untouched.
2. `copy/audio/timing.json`: every scene's start and end in the NEW film (frames at 30 fps and seconds): hook, S1,
   STRUGGLE, S3 ... S8, and the offset to apply to the posted times for every scene after the swap.
3. `copy/render/preview-timing.mp4` (1920x1080): a quick preview to check timing: the posted video centred and scaled
   to fit the height, sides filled with a blurred zoomed copy of itself; the struggle section from rough-v2 at full
   frame; the new audio under it. One encode, crf 23, preset fast.
4. A 6-line summary in `copy/audio/NOTES.md` (seams, crossfade lengths, loudness numbers, anything odd) and reply with it.

Mac is 16 GB and image jobs are running: one ffmpeg at a time, `-threads 4`.
