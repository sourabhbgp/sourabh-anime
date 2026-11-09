Build the picture of Scene 6 of a Hindi animated reel, then join it to the film. Project: projects/everyday-ai-totli-zabaan-hi. You have bash and view_image; look at your own frames. Audio is approved and final: audio-s6/scene6-mix.wav (24.00 s), timing audio-s6/scene6-timing.json (film 112.90 to 136.90). Do not change audio.

Story: at 2 AM he plays an old tape. His mother, young and happy, understood his broken baby word. Now her word is broken and he cannot understand. The last shot is that landing on him.

Frames, all 9:16 about 940x1672, in board/chatgpt/s6-final/: F1-son, F2-screen, T3-toddler, T4-mummy, T5-sits, T6-fist, T7-lean, F8b-face (not F8-face). Mouth sheets, 2x2 grids: mouths-T3 (closed, slight, a, ai), mouths-T4 (closed smile, slight, aa, ee), mouths-T7 (closed soft smile, slight, aa, oo). Upscale plates with Real-ESRGAN if the project's tool is at hand (see how build/up-e1 was made), else Lanczos.

Shots (scene seconds; follow scene6-timing.json for exact line times):
1. 0 to 2: F1-son, slow push.
2. 2 to 3: F2-screen, push toward the bright screen; the glow dissolves into the tape (not a hard cut), about 0.5 s.
3. 3 to 9: T3-toddler, slow push, mouth flap on the baby syllables (toddler_syllable_onsets, closed between tries), still and closed through Nani's laugh line but alive through the push.
4. 9 to 14: T4-mummy, slow push on her face, lip flap on mummy1.
5. 14 to 15.5: T5-sits, slight pull back.
6. 15.5 to 17.1: T6-fist, almost still.
7. 17.1 to 18.5: T7-lean, slow push, lip flap on mummy2b.
8. 18.5 to 24: tape dissolves back to the night; F8b-face, very slow push, long hold, end with a soft fade to dark at 23.4 to 24.
Fix the mummy2a line "Lo, baith gayi" (14.3 to 15.52) on T5: her mouth there is small, a simple small flap is optional; do it only if clean.

Rules from the owner:
- Soft transitions: every shot has a slow push or pull, crossfades of 10 to 18 frames between shots, no instant swaps, no camera shake. Characters stay at most about half the frame, no crop that loses the room.
- Tape look on shots 3 to 7 only, and in the dissolves in and out: near black and white, milky, soft, faint scan lines, grain changing per frame, tracking lines rolling slowly up the frame, slight edge darkening. Recipe: board/chatgpt/s6-story/tape-test (see how the -bw images look) with sat about .08, lift .14. Animate it per frame. A faint date stamp is NOT wanted.
- Lip flap: 4 distinct mouths, closed in every pause, stepped on twos, driven by the loudness of the voice, never a warp of part of the image. Cut mouth patches from the sheets, align on the plate, soft mask limited to mouth and chin, no ghost or doubled lips. If a sheet's "closed" is not closed, use the plate's own mouth for closed. Check a strip of frames per talking shot with view_image before the full render.
- No sticker, no text on screen.

Render simply: a Python script build/make_s6.py (numpy, cv2, subpixel crops, write frames straight into ffmpeg), 1080x1920, 30 fps, 720 frames. Use lab/draw-test/.venv/bin/python, crf 14.

Deliver:
- render/s6-G1.mp4: Scene 6 alone with audio-s6/scene6-mix.wav.
- render/s1-s6-G1.mp4: render/s1-s5-F2.mp4 then Scene 6, one file, re-encode picture only as needed, audio joined exactly end to end, total 136.90 s. Check the join frame and that no black flash or audio click appears.
- render/G1-NOTES.md, short.
Do not touch Scenes 1 to 5 files. Do not hunt for perfection: one clean pass, fix only visible faults you find, then stop. Final reply under 8 lines, with known weak spots.
