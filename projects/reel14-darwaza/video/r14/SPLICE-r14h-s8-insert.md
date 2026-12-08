# Insert r14h-s8 (scene 8 shoe beat): PASS

- master `video/r14/darwaza-r14h-c.mp4` (4924 frames), new `video/r14/darwaza-r14h.mp4` (5059 frames, 168.633 s)
- old beat [2578, 2677) (99 f) replaced by the new beat [2578, 2812) (234 f, render_r14h_s8.py): +135 frames, everything after shifted +4.5 s; packets [0, 2578) and [2677, end) stream-copied
- video packets outside the beat not bit-identical (new f vs master f or f - 135): **0**
- decoded frames outside the beat compared 4825, differing: **0**
- the beat vs its PNGs (x264 crf 16): mean abs 2.004, worst frame 2.327
- sound: `sound/r14/reel-r14h.wav` (mix_r14h.py, reel-r14h.json) AAC 256k; mp4 -14.2 LUFS, true peak -1.8 dBTP, LRA 9.9 LU
- strip: `reviews/r14/r14h-s8-insert-strip.png`
