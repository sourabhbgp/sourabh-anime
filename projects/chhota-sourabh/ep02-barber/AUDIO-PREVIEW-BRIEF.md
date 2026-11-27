# Audio brief: a private preview mix with "Sar Jo Tera Chakraye"

Sourabh picked "Sar Jo Tera Chakraye" (Pyaasa, 1957, Mohammed Rafi) and wants to HEAR how it feels on our video.
- This is a PRIVATE listening preview only (licensed song): never in a posted file. The posted Instagram version gets
  the song inside Edits; our own files keep a free track.
- Get the song audio: yt-dlp is installed in the venv
  `/private/tmp/claude-501/-Users-sourabh-Desktop-sourabh-anime/5cf3247d-1d2e-4f73-b9a2-047b7046b2a6/scratchpad/ytv/bin/yt-dlp`
  (use `-x --audio-format wav`, search `ytsearch1:Sar Jo Tera Chakraye Pyaasa Mohammed Rafi`), save to
  `final/music/preview/` (git-ignored media; not committed).
- Placement (your judgement, write it down): the comic song carries the itch and the hope; find the best entry (the
  intro or "Sar jo tera chakraye, ya dil dooba jaaye" from frame 0 or from the brush shot), let "aaja pyare paas
  hamare, kaahe ghabraye" land near the barber's pickup (the comfort line as he picks up the brush), and decide what
  happens on the first stroke (`music_in` frame 330, 11.0 s in `final/timing.json`): a dead stop so the strokes play
  in room tone, or the song keeps going (judge which is funnier, and say why). End clean into the loop.
- Mix onto `final/out/final-v3-nomusic.mp4` (keep our room tone and SFX under it; the snips still audible), about
  -14 to -16 LUFS. Output `final/out/preview-sarjo-v3.mp4`. If `final/out/final-v4-nomusic.mp4` exists by then, make
  `preview-sarjo-v4.mp4` from it too. Note the exact song timestamps you used in `final/MUSIC-PREVIEW.md` (the same
  placement is then copied in Edits). Reply with one line.
