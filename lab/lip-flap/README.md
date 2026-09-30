# Lip flap test (2026-09-30)

Anime-style talking mouth: not word-exact, the mouth moves while the voice is loud and closes in
pauses. Beta on reel two's panel p21 with his real line (`06-escape.wav`, "Ek minute! ChatGPT pe
daalta hoon...").

## How

1. Crop the face from the panel (512 px box at 494,794 in p21), upload it to the art chat, ask for
   a 2x2 grid of the same face with only the mouth changed: closed smile, slightly open, open, wide.
   One extra ChatGPT image per talking panel.
2. `scripts/crop_grid.py` cuts the grid; `scripts/align_mouths.py` (was here) lines each face up with the original
   (scale and shift search on eyes and nose), matches the skin tone and cuts a soft mouth ellipse.
3. `scripts/lipflap.py <wav>`: loudness per frame to mouth state 0..3: open on syllable peaks, half in the
   dips, never open longer than 4 frames, held on twos, closed in pauses, one frame ahead.
4. `build_clip.py` fills `clip/template.tpl`; render with `npx hyperframes render` in `clip/`.

Output: `out/lip-flap-test.mp4` (local only). The art, the clip assets and the MP4 are gitignored;
the grid is kept in `art/` locally.
