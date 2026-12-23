# Brief: build the finished video (reel 17, 22.80 s, 684 frames, 1080 x 1920, 30 fps)

You are a worker agent. Work alone: start no other agents, never call an advisor; if stuck, report and stop.
Read `PLAN.md`, `DIRECTOR-R2.md`, `ART-KEYS-REPORT.md`, `SCREEN-REPORT.md`, `ART-REFS-REPORT.md`, `audio/timing-r2.json`. Skills: `reel-direction`, `cinematic`, and the
safe zone and watermark parts of `reel`. Work in `build/`. Audio `audio/reel17-audio-r2.wav` is locked: use the wav unchanged.
**Start now** with what exists: camera, monitor picture, room, light, rain, address line, using the still keys (`board/work/*-him.png`). Agent art17 is making his
movement, mouths and better faces: `board/work/him/frames.json` (format on top). Read it when `ART-MOTION-REPORT.md` says `MOTION done`, then finish.
- **0.00 to 3.95:** film full screen, then ONE smooth unbroken pull back: film > our editor > monitor (`S1-01`) > room with him from behind. No visible swap, no
  soft patch the eye catches, no speed jump. This is the shot that sells the reel: check it frame by frame.
- **3.95 to 21.67:** slow push, room to 1.10 at most; numbers in the reports. His layer moves separately; hair never covers the page while he shows it.
- **21.67 to 22.80:** past his shoulder into the screen, ending exactly on the film, so the last frame runs into the first. Test the loop three times over.
- **Light:** the screen lights his cheek and the desk and changes when the website opens (soft, cool, small). Lamp steady. Rain streaks only on the glass, behind
  him, in the big window; never still. A little dust or steam only if it helps. No glow around him.
- **Address:** `screen/address.png`, soft fade in at 18.36, out as he turns at 21.67. Never over his face or hair.
- **Watermark:** make the final WITHOUT it, and 2 stills with a small see-through white "Sourabh Anime" at two places. He has not approved a design.
- Render only what changed; previews at half size; keep the Mac responsive. Final: H.264, high quality, plus a copy near 6 Mbps for posting.
Deliver `build/reel17-v1.mp4`, `build/reel17-v1-post.mp4`. Check: frame count, sound identical to the wav, black or frozen or flashing frames, safe zones, every
join as a strip, address readable at phone size. `BUILD-REPORT.md`: first 4 lines verdict, files, worst weakness, `BUILD done`. Commit nothing. No em-dashes.
