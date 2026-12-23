**Verdict:** the monitor's picture is ready for the build: 684 frames, 30 fps, 22.80 s, 3840 x 2090, on the locked audio. My own check, not an independent one.
**Files:** `screen/screen.mp4` (109 MB), `screen/film-full.mp4` (film alone, 1080 x 1920), `screen/film-frame-17.png`, `screen/address.png` + `address.html`, `screen/stills/` (with `phone-test.png`).
**Worst weakness:** at phone size only the address, his face and the step names read; the small text under them does not. The page also passes steps 3 and 4 fast (about 0.5 s) to reach "Pictures" on "tasveerein".
**SCREEN done**

## What is on the screen (reel frame = seconds x 30)
| Frames | Time | Screen |
|---|---|---|
| 0 to 101 | 0.00 | our editor, Darwaza playing from film frame 17; playhead, clock and level lights move |
| 102 to 318 | 3.40 | stopped dead on film frame 119, play button back at 105 |
| 319 to 324 | 10.63 | website slides in over 6 frames (first frame after the key at 10.62) |
| 325 to 371 | 10.83 | home page: his face, "Hi, main Sourabh..." |
| 372 to 375 | 12.40 | on the music's lift, blends to "Kaise banta hai" |
| 376 to 495 | 12.53 | page moves down (table below), then almost rests on steps 7 and 8, drifting slowly |
| 654 to 659 | 21.80 | with the chair, back to the editor over 6 frames |
| 660 to 674 | 22.00 | Darwaza paused on film frame 17 |
| 675 to 683 | 22.50 | space bar: button changes, picture still on frame 17; reel frame 0 is the same film frame |

| Word | Said at (about) | Step in place at |
|---|---|---|
| Kahani | 12.98 | 1 Kahani, 13.1 |
| awaaz | 13.66 | 2 Awaazein, 13.8 |
| tasveerein | 14.42 | 5 Pictures, 14.7 |
| sab step by step | 15.18 to 16.3 | 6, 7, 8, at rest 16.45 |

**Space bar:** the brief says 22.47, but the locked audio has the tap at 22.50 (`timing-r2.json`), so I followed the audio.

## Where the film sits
The film keeps **one place in all phases**. While the website is up (325 to 653) it is not visible.

| Measured on | x | y | width | height |
|---|---|---|---|---|
| `screen.mp4`, pixels | 1524 | 60 | 792 | 1408 |
| share of the screen | 0.39688 | 0.02871 | 0.20625 | 0.67368 |
| 1080 x 1920 frame, room push 1.00 | 212.1 | 662.4 | 93.5 | 166.2 |
| 1080 x 1920 frame, room push 1.10 | 233.3 | 655.6 | 102.9 | 182.9 |

- **Dark glass on `S0-room.png`** (941 x 1672), measured from its pixels: x 28 to 423, y 571 to 786. On the 1080 frame: x 32 to 485, y 655 to 902. Same shape as `screen.mp4`.
- **Film exactly fills the frame** (reel frame 0 and frame 683) when the screen is drawn at x -2078.2, y -81.8, 5236.4 wide, 2850.0 high.
- There `screen.mp4` is enlarged 1.36 times. For a sharp start and end, lay `film-full.mp4` (its frame n = reel frame n; frames 0 to 102) and `film-frame-17.png` over the film's place.
- Filling the frame enlarges the room picture about 11.6 times: the room needs the close monitor drawing from the art report.

## Address line
White Baloo 2, extra bold, soft dark shadow. Letters measure x 78 to 920, y 231 to 301. The PNG is a full 1080 x 1920 layer: place at 0, 0. It crosses wall, window and a little curtain and stays readable (`stills/address-on-room.png`, room at push 1.00; at 1.10 the leaf moves further away). Not tested with him in the picture.

## Checks
- **Film sync:** the player at frames 0, 30, 60, 110, 674 and 683 matches film frames 17, 47, 77, 119, 17 and 17.
- **Phone test:** screen 454 px wide in the dark room, seen at 390 px phone width: address reads clearly, both pages recognisable.
- **Website is real:** every frame is a picture of the live sourabhanime.com on 2026-12-23, its own Hinglish and night versions, in a hidden browser. Google Analytics was blocked, so his visit numbers are untouched. His idle movement on the home page and the page's small animations are the site's own.
- **"Kitne aaye?":** I looked through the parts of both pages that are shown: it does not appear. The editor shows Darwaza only.
- **Ours, not the site's:** the browser frame. The bar shows only the domain on both pages; the second page's full address is `/how-its-made/`.
- The "Awaaz" track is empty until film time 1.5, because her first words are cut from the reel's sound.

## To know
- The home page's biggest button is "Saath kaam karein" (work with me). It is on screen for about 1.6 s.
- Rebuild from `screen/work/`: `node render.mjs` (70 s). New site pictures: `node site.mjs home`, then `node site.mjs how 372 653`. Stills: `node render.mjs 0,60`.
- `work/node_modules` is a link to `~/Desktop/sourabh-anime-code-scene/kit`; do not add it to git. `work/site` and `work/film` are pictures that can be made again.
- The whole Darwaza film was fetched to `audio/src/darwaza-r14p.mp4`. Nothing committed, nothing opened on his screen.
