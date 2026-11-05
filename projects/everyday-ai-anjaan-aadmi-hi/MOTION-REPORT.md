I've added all five overlays to `video/build_film.py` and rendered `out/draft-2.mp4`. I can't see images, so nobody has looked at it yet: every position comes from the face boxes and from pixel maps of the plates. I edited only `build_film.py`, left `mouths/` alone, kept `out/audio-v8.wav` unchanged, and did not commit, push or post.

## Where each overlay sits (screen pixels, 1080×1920)
The F06, F08 and F11 overlays are placed on the plate and moved by the same camera as the plate, so they follow the pushes. Nothing on the plate is warped.

1. **"9 PM"**: now on from frame 0, already at full size with no pop (a pop would make frame 0 transparent). Same box as before: x 382–698, y 330–470, fading out at 2.80 s.
2. **Three "Z"s, frame 6**: white Baloo 2 letters with brown outlines. They start at 8.43, 8.93 and 9.43 s and each lasts 0.8 s, ending at 10.17 s. Each one rises about 170 px, grows from 0.55× to 1.2× and fades in and out.
   - They start just right of the son's face box (from `mouths/F06-v4`), at temple height, so they stay on screen-right. That keeps them away from the hand behind his head (screen-left) and the "Good morning" card (x ≤ 582).
   - Extent: x 692–791, y 294–533.
3. **Sweat drop, frame 8 (16.43–17.17 s)**: a pale-blue teardrop with a darker blue outline and a white highlight. It pops in, slides down about 30 px and fades. Extent: x 618–671, y 535–672.
   - **There is no F08 face box in `mouths/`**, so I located his face from a pixel map: skin at plate x 430–525, y 515–590, eye line about y 550.
   - The drop sits on the right side of his hair, and its left edge is about 15 px right of the face edge, so it should clear his eyes. What's under it reads near-black, which fits hair.
4. **Impact lines, frame 11**: 8 white tapered lines with dark edges. They show on frames 665–671 (22.17–22.37 s): two frames growing in (50 %, 100 %), then two fading out (67 %, 33 %).
   - I found the paper by comparing F11 with F12: x 235–670, top edge at about y 680.
   - A bright floor lamp sits just left of the paper, so the left-corner lines point upward. Sideways lines would have lain 60–90 % on the lamp and vanished. Extent: x 239–844, y 679–779.
5. **Follow button, frame 13**: fixed on screen, centred at (580, 1405), box x 435–726, y 1355–1456.
   - It pops in at 25.6 s. A tap dot glides in and lands at 26.30 s; the button presses in and a ring spreads out.
   - It flips from a pink "Follow" to a white "Following" with pink text over two frames, done by 26.43 s, just before the 26.45 snap. It fades out from 26.62 to 26.90 s.
   - Papa's face box lands at screen x 384–686, y 796–1112. What I took to be his raised hand lands at x 345–484, y 1084–1313. The button sits below both, over his lap.

## Checks on draft 2
- **File:** 1080×1920, 30 fps, 813 frames, 27.10 s. The audio stream is identical to draft 1 (md5 matched): −14.0 LUFS, peak −2.0 dBFS.
- **Scans:** no black frames, no frozen frames, no flash frames, no dropouts.
- **Safe-zone gate:** the sticker check is unchanged. I added a frame-by-frame check that fails the build if any visible overlay pixel leaves x 60–940, y 230–1500. I tested that both checks stop the build.
- **Windows that must stay clean:** comparing frames at 14.3 s ("bhaisaab") and 18.3 s ("kitne din rukenge") with draft 1 shows essentially no change. The only thing in the opening is "9 PM". Papa's face area on frame 13 is unchanged.
- **Lip flap:** draft 2 has mouths on F03, F07 and F09. F10 was missing `mouth3.png` when I rendered, so it is still closed-mouthed. F06 and F13 have no mouths yet.

## What I could not verify
- How any overlay actually looks.
- The F08 head position. A dark window behind his head blends into his black hair, so the hair edge is an estimate; this is the weakest placement.
- That the skin patch I used on F13 really is his raised hand. If the hand is somewhere else, the button could overlap it.
- Whether the left impact lines read well against the room.
- The F09 mouths at full size.
- The Z's play over "Mummy... main hoon", as the brief asked. The sweat drop starts at 16.43 s, after Mummy's line ends at about 16.17 s.

## How to rebuild
```bash
cd projects/everyday-ai-anjaan-aadmi-hi
../../.venv-parler/bin/python video/build_film.py --out out/draft-2.mp4    # about 1.5 min; prints each overlay's box
../../.venv-parler/bin/python video/build_film.py --still 0 9.2 16.7 22.2 26.32 26.45
```
- **Always pass `--out`:** without it the script still writes `out/draft-1.mp4` and overwrites draft 1.
- **When the remaining mouths land**, run the same command again; no code change is needed.
- **To move an overlay**, edit the constants just above the overlay code in the script (`Z_ANCHOR`, `DROP_FROM`/`DROP_TO`, `SNAP_RAYS`, `BTN_C`).
- **Leftovers:** the draft-1 version of the script is backed up at `/tmp/build_film.draft1.py` (`build_film.py` isn't tracked in git). Test stills are in the cache folder `video/build/stills`.