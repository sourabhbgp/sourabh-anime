# Job 4 result: fantasy plate, wide (2026-11-11)

Not wired in. `public/shot/plate.jpg` and all code are untouched.

- **Plate:** `public/shot/plate-fantasy.jpg`, 4096 x 2048 (2:1), JPG quality 92.
- **Source:** `shots/anime-walk/work/plate-fantasy-a.png`, 1774 x 887, Codex image tool (`scripts/codex_image.py`,
  `--aspect none`, no reference image). One generation only; the weekly Codex limit read 98.0% after it.
  Prompt word for word: `work/plate-fantasy-prompt.txt`. Log line: `work/codex-images.jsonl` (id `plate-fantasy-a`).
- **Upscale:** Real-ESRGAN `realesr-animevideov3` 4x (7096 x 3548), then Lanczos down to 4096 x 2048 (2.31x the source).
  `scripts/upscale_art.sh` itself was not used: it always resizes to 1440 px wide.
- **Picture:** edge of a small medieval village. Four stone and timber cottages (red and slate roofs), dry-stone wall,
  a well, two round trees, two floating blue crystals and a few small lights, pale castle on a hill at far right, blue
  layered mountains, soft sky with flat clouds. No people, animals, text or logos. Sun glow at upper left; painted
  shadows are cool violet and fall to the right and toward the camera.

## Numbers (in the 4096 x 2048 plate, y from the top)

- **Horizon** (far edge of the grass against the hills): y = 1122 px, 54.8% down. This is lower in the picture than the
  40 to 45% asked for, so frame it with the window instead of the whole plate (below).
- **Ground path:** pale cobbles, running at a gentle 3/4 angle from bottom left up to the right edge.
  - Far edge: y 1566 at x 139, 1395 at x 2032, 1339 at x 2863, 1258 at x 4018.
  - Near edge: leaves the bottom of the plate at x about 1290, then y 1840 at x 2032, 1697 at x 2863, 1478 at x 4018.
  - Left of x 1290 the path fills everything from its far edge to the bottom.
  - Nothing stands on the path or on the grass in front of it. Lowest objects behind it: well base y about 1190,
    tree feet about 1150, cottage feet about 1150, the left cottage foot about 1240 (x 0 to 420).
- Nearest painted shadows end at about y 1320 (left tree, x 230 to 1380), so they stay off the path.

## Framing it suits

- **16:9 window, horizon at 43%:** a window 2888 x 1624 with its top at y 424 puts the horizon at 43% and its bottom on
  the plate's bottom edge. That leaves 1208 px of sideways travel (x 0 to 1208) and is a 1.5x downsample to 1920 x 1080.
  A smaller window (down to 1920 x 1080, 1:1 pixels) gives more travel but shows less sky.
- **Lens:** drawn as a normal to slightly wide view, not the long telephoto of the Bengaluru plate (vertical fov 13.8
  degrees, square). Nothing was matched to a 3D guide, so the fov is a judgement: treat the full plate width as roughly
  60 degrees and the 2888 px window as roughly 40 to 45 degrees horizontal, then tune by eye against door height.
- **Scale check:** cottage doors are about 140 px tall (about 2 m at cottage depth, around y 1150). On the path the hero
  stands nearer, so he should read clearly taller than a door: roughly 350 to 500 px in plate pixels where the path
  crosses the middle of the frame. Judged, not measured.
- **His walk:** along the path, toward the camera, entering from the far right (small) and coming down to the lower
  left (large), or the reverse. Camera follow = slide the 16:9 window sideways over the plate.
- **Open:** the plate's ground line is not a single flat plane edge for `window.__shot.ground()`; the feet check has to be
  redone for this plate. The sun glow at top left (x 0 to 200, y 300 to 500) is the brightest area: keep it out of frame
  or grade it if it pulls the eye.
