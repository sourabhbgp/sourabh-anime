I made all eight mouth sets and built `out/draft-4.mp4`; I stopped there. No plate was skipped. I can't see images, so every visual judgement below comes from `claude_review.py`. Nobody has watched the film or looked at a frame yet.

## Part 1: mouths
- **Output:** `media/art/v3/mouths/<plate>/` for D-v1, G-v2, H-v2, I-v2, I2-v2, F-v1, J-v1 and K-v2, in the F03 layout. Each folder has the face crop, `prompt.txt`, the Codex `grid.png`, `mouth0..3.png`, `box.json`, `check.png`, `check-zoom.png` and a `NOTES.md` with its rebuild command.
- **Codex:** I ran it one plate at a time with your command. All eight runs finished cleanly and used Codex's built-in image tool.
- **Patch tool:** I wrote `mouths/tools/fit.py`. It finds the lips automatically, fits the patch, and for Papa leaves the moustache as the plate's own pixels.
- **Review, first round:** D, I2, F and K passed. G and I had jagged lip lines, H showed the plate's open "O" below the patch, and J's closed mouth had a gap at one corner.
- **Fixes:** I fixed the jagged lines in the tool and made the patches for H and J bigger. All eight then passed review, with Papa's moustache untouched. No plate needed a second Codex image.

## Part 2: the build
- **Script:** `video/build_v3.py`, copied from `build_film.py` and reworked.
- **Edit:** hard cuts on frame boundaries, with your plate for each shot.
  - Paper swaps are wipes along the paper's top edge on the sound: 3 frames at 21.37, 6 frames at 22.73, 2 frames at 26.47.
  - The pushes in shots 1 and 3 and the shot 2 tilt (1.5x, 2.3 to 3.1 s) are the only moves. Everything else is locked.
  - No stickers, overlays or vignette. Shots 1, 3 and 4 are lifted a little in the grade.
- **Cuts in Mummy's line,** snapped to the measured word starts: 11.700 ("Maaf" at 11.74), 13.100 ("bhaisaab" at 13.14), 14.233 ("Din" at 14.26).
- **Lip flap:** one state list over Mummy's whole line covers shots 8, 9 and 11, each using its own plate's mouths. Shot 10 has none.
- **Checks:**

| Check | Result |
|---|---|
| Format | 1080x1920, 30 fps, 813 frames, 27.100 s |
| Loudness after mux | -14.0 LUFS, true peak -2.0 dBFS |
| Black frames | 0 |
| `flicker_scan.py` / `dropout_scan.py` | 0 / 0 |
| Still frames | Only the locked shots, as designed |
| Mouth changes | Every talking shot changes on exactly the frames its state list says |

**To rebuild:** `cd projects/everyday-ai-anjaan-aadmi-hi && ../../.venv-parler/bin/python video/build_v3.py`. It takes about 3 minutes. `--still <t>` writes PNG stills and `--frames a:b` makes a quick preview. It picks up changed mouths or plates without any code change.

## Choices I made that differ from the table
- **Shot 1 push:** it now goes straight in at the door's height. Drifting left toward the door pushed Mummy's face onto the right edge.
- **Shot 5:** I pushed in to 6x on one flip-flop, using a 4x upscale for that shot only. At 2.2x the reviewer read it as a pair of legs, not a big flip-flop.

## Weak points
1. **Shot 6/7 timing:** the son's "Mummy" starts at 8.77, but I kept the table's 9.25 cut as you asked. So "Mumm-" plays over the yawn frame for about half a second. The director's note asked for this cut to be snapped too; moving it to 8.73 is a one-number change.
2. **Shot 5** is a black-silhouette foot filling about 55% of the width, not quite "big, cut by the frame edge". It's soft from the 6x push and has a slight bright edge along the leg.
3. **No blink in shot 12:** there is no closed-eye version of F-v1, so I left it out.
4. **Shot 10 eyes:** the reviewer saw the hero's two eyes in different colours in G2-v2. That's in the art, not the build.
5. **Small mouths:** the mouths on G, I and J are only 13 to 20 px on the plate, so the flap will read small. H's closed mouth sits on the plate's dropped jaw.
6. **Shot 2** is left exactly as it was, very dark (mean brightness about 30 out of 255), as you asked.

Nothing was committed, pushed or posted.