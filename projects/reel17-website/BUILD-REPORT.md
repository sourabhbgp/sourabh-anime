**Verdict:** the video is built and ready for a fresh QA: 684 frames, 22.80 s, 1080 x 1920, 30 fps, on the locked wav. My own check, from strips, full-size frames and measurements; I cannot hear it or watch it at speed.
**Files:** `build/reel17-v1.mp4` (15 Mbps), `build/reel17-v1-post.mp4` (6 Mbps, for posting), `build/reel17-v1-nowatermark.mp4`.
**Worst weakness:** the turn to us (3.93 to 4.63 s). Between frames 117 and 118 his head goes from the back of the head to a side view in one drawing. It is quick, but it is the first place to look for a jump.
**BUILD done**

## Watermark: moved from the suggested place
- **Final place:** x 296 to 486, y 400 to 501, 190 px wide, 62 %, the same on every frame. In the room this is the empty wall between the lamp and the window.
- **Why not under the desk (x 66, y 1440):** with his real movement, skin or feet touch it in frames 0 to 29, 90 to 121, 125 to 126, 129 to 131, 277 to 314, 322 to 325 and 672 to 683 (Mummy's foot, his elbow, his palm).
- **Test, all 684 frames, 12 px margin:** his face, hands and arms, the website page, the address line, Mummy's skin. Hits: only frames 21 to 24. There the test takes the orange sunset in her window for skin; frame 23 at full size is clear of her face.
- **It does lie over** Mummy's hair and sari in the film shots, and over the film and the editor for some frames of the two big camera moves. No face or hand is covered.

## Camera
| Time | What happens |
|---|---|
| 0.00 to 1.18 | film, full screen |
| 1.18 to 3.98 | one pull back around one fixed point; speed rises and falls smoothly |
| 3.98 to 21.6 | slow push, room 1.00 to 1.10; he slides and grows a little on his own layer |
| 21.60 to 22.77 | past him into the screen; the last frame has the same framing and film picture as the first |

- `S1-01` was bent slightly to fit the plate, so the change between the two drawings happens on the same lines while the camera moves.
- He is nearer than the screen, so he comes in from the lower right on the way out and leaves to the right on the way in. He is a little soft only while very close.
- **Changed from art17's timeline:** from frame 660 I hold his drawing of frame 659. The next drawings raise his hand, which popped in as a blur for 2 frames. So we do not see him finish the turn back or tap the space bar at 22.50; we only hear it, and the player's button changes.
- Light: the lamp is steady; the screen's light on the desk and his cheek follows the screen's picture. Rain runs only inside the window panes. No dust or steam: not needed.

## Checks
| Check | Result |
|---|---|
| Frames | 684 in all three files, even spacing |
| Sound | the wav, unchanged, no shift. MP4 needs AAC (320 kbps), so it is not bit-identical: difference 38.8 dB below the sound. -14.0 LUFS, peak -1.8 dB |
| Black or flashing frames | none |
| Frozen frames | none in the main file; in the 6 Mbps copy frame 121 is almost the same as 120 (compression in a still moment) |
| Picture jumps | only the film's own cuts and his changes of drawing |
| Loop | played three times over as one file; first join looked at frame by frame: no step in picture, size or watermark. Heard by nobody yet |
| Address line | readable at 390 px phone width; none of his pixels touch the letters, smallest gap to his hair 15 px |
| Hair over the website | 2 px or less while his thumb is up; about 30 px at the right edge in the lean (16.5 to 19.6 s), after he has shown it |
| Safe zones | address, watermark and his face inside; from the lean on, his hair passes the right margin |
| Strips looked at | pull back, turn, lean in and back, end move, loop, line 4a. The palm, the thumb and the other lines I took from art17's checks |

## To know
- Hands and lap are in the lower zone the app covers with its caption. That comes from the approved framing.
- In the lean his lips make a round "o" at 19.0 s that looks a bit surprised as a still. Look at it with sound.
- Rebuild from the project folder: `build/work/prep.py <any folder>`, `build/work/all.sh build/work/master.mp4 0 684` (about 2 min), then `build/work/finish.py 430:228:7:9` (about 30 s). Python goes through `build/work/py.sh`. `build/work/master.mp4` is an intermediate and can be deleted once v1 is approved.

Nothing committed. Audio, approved references and art17's files are untouched.
