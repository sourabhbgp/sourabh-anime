# Brief: cut the last 2 s of Scene 1 (picture and audio)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or any frame.

Sourabh: "cut the last 2 seconds." The scene now ends (cut to Scene 2) at 36.67 s; make it **34.67 s**. The director
already planned this (`anim/S1/RECUT-PLAN.md` section 4: nothing is redrawn, the push is re-timed to land earlier).

1. **Audio** (`projects/thoda-waqt-hi/audio/S1/`; read `FINAL.md`, `timing.json`, `mix_s1.py`; stems of the final are in
   `stems-music-06-ref-snehithane-PRIVATE/`): build the new final by removing the last 2 s of the SCENE (34.67 to
   36.67) from voice, rain and fx (rain stays continuous: crossfade 0.3 s, no seam; nothing important is lost there:
   check that his cry and the puddle drop at 33.07 stay whole), and keep the music stem untouched in time, so its
   ring-out simply starts 2 s earlier; end the file at 39.67 s with a smooth 2.5 s music fade (no mid-note chop: end on
   a phrase if one falls near). Keep the old final as `S1-FINAL-snehithane-r6.wav` until he approves; overwrite
   `S1-FINAL-snehithane.wav/.mp3` and `S1-FINAL-nomusic.wav` (nomusic: just the trimmed scene). Update `timing.json`
   (`scene_end` 34.67, hold_on_knees end) and FINAL.md (one line). Gates (clicks, dropouts, loudness).
2. **Picture**: version A (`anim/S1/build_slideshow_vA.py`, `S1-TIMING-vA.md`): the last shot (S1-08b to S1-08c push)
   now lands on the match frame at about 34.17 and holds to 34.67, then holds under the ring-out to the audio's end.
   Keep the shot's push as one smooth ease (shorter, so slightly faster; if it feels rushed, shorten the shot before
   it by up to 1 s instead). Re-render `S1-slideshow-vA.mp4` with the new audio; update the timing file. Another agent
   is building version B at the same time: touch only vA files and the audio; watch.html stays as it is.
Report in 4 lines. Then stop.
