# s5 report (r14m, scene 5 office)
1. Fixed M6 (r14l 1343-1351): no more dissolves of two arms, phones, watches. One locked plate; the phone comes down ear > jaw > chest > low (thumb on screen) as in-place arm drawings on twos, 1346-1350; the colleague turns and walks off with his own drawings, no ghost.
2. Office stills alive: wide 1138-1230 (blink, glance at the knock, mouse slide, colleague knocks on the two knock sounds then taps his watch, monitor light); close 1231-1363 (blink, glance at the colleague before "meeting shuru", watch taps, eyes drop at the end, monitor light).
3. Lip sync re-charted per frame on stems-r14k-voice.wav with a new mid mouth (closed / mid / open); checked every frame at 360 px and full size (`mouths.png`).
4. Clips: `s5-wide-1138-1231.mkv` (93) and `s5-close-1231-1364.mkv` (133), r14l frames [1138, 1364). Length change: 0 frames. Audio: unchanged.
5. Step 0: chain reproduces the shots structurally, but r14l's office is ~3.6 levels darker than the chain; a fixed per-channel match grade (in render_s5.py) brings the plain render to mean 1.88 (max 2.11). All new frames carry that grade.
6. NEEDS HIS YES: nothing (no new key frame, face or body pose; features, arm and background only). Orchestrator: full-size check of `before-after.png`.
7. Not done: no typing hand (his free hand is out of frame in the close; in the wide it is on the mouse, so a mouse slide instead). The headphone cup on his left collarbone is revealed and drawn fully as the arm comes down (it was hidden behind the arm).
8. Weak spots to look at: the glance (1213-1222 wide, 1282-1300 close) shows white of the eye at 360 px, a sidelong look, not an eye roll by my read; the mouse slide at 1184 is one small swap.
