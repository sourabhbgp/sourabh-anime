# Reel 14 Darwaza: scene 2 rough build (lean)

Never call the advisor. Time box: 45 minutes. Sourabh: "don't over-engineer". One rough MP4, your own short check,
no QA agents, no judges.

Approved (Sourabh 2026-12-04): plan `director/PLAN-scene2.md` (shot 1 now uses S2-01c 0-23 and S2-01d 24-53), the
frames in `board/frames/` (S2-01c, S2-01d, S2-02a, S2-02b, S2-03-plate, S2-03a, S2-03b, S2-04) and the voice layout
`voice/s2/scene2-voice.wav` (`voice/s2/s2.json`, `make_s2.py`).
Read first: `video/hook/build_short.py` and `sound/hook/mix_hook_short.py` (the approved hook rough, same method).

## Make
1. `video/s2/build_s2.py` -> `video/s2/scene2-r1.mp4` (1080x1920, 30 fps, 7.40 s), every shot moving as the plan
   says (eased push), cuts and dissolves as the plan says. Bottom 20 % and right 13 %: nothing important.
2. Sound `sound/s2/mix_s2.py` -> `sound/s2/scene2-r1.wav`: the voice layout + the same bell recording as the hook
   (bright, close, inside), her quick slipper steps on shot 1 (on the strides), the latch click on the 1>2 cut, the
   bell STOP DEAD + button click on S2-03b (frame 144), the giggle and chuckle moving inside, a bright afternoon bed
   (birds, a far school-time lane), never looped. No music. Loudness like the hook (about -14 LUFS, peaks < -1 dBFS).
3. Joined preview: `video/s2/hook-plus-s2-r1.mp4` = `video/hook/hook-short-r1.mp4` then scene 2 (the hook's black
   last frame, then the bell rings bright on scene 2's frame 0).
## Self-check, then stop
No black or frozen frames (except the hook's last), no pops outside cuts, bell stop exactly on 03b. Contact strip of
the cuts in `video/s2/work/`. Max 8 lines in `video/s2/NOTES.md`. Reply in the pane: the two MP4 paths and lengths.
