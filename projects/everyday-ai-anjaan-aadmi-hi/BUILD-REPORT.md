Draft 1 is built: `out/draft-1.mp4` is 1080x1920, 30 fps, 27.10 s, with `audio-v8.wav` muxed in unchanged. The technical checks pass, but I couldn't view images in this session, so no one has looked at the actual frames yet. All framing was set from pixel analysis and the face boxes in the mouths folders.

**What I built:** one Python script, `video/build_film.py`, that renders the 13 plates on your timeline.
- **Camera:** each plate is sharpened 2x once (Real-ESRGAN), then moved as a whole with a slow eased push or pull. No shake, no part warps, never above 1.10 except frame 6.
- **Holds:** F05, F11 and F12 creep 1 to 1.6% so no frame freezes. F13 picks up from F12's last scale and carries on pushing.
- **Frame 6:** pushes 1.00 to 1.45, aimed at the son; by my estimate he grows from about 36% to about 51% of the frame height.
- **Dissolves:** 0.25 s at every cut, with two exceptions. F05 is fully in by the step sound (7.48 s) and F06 is fully in on the yawn (8.06 s).
- **Vignette:** on frames 1 to 5, lifting from 8.06 to 10.66 s, the same window as the music's crossfade.
- **Stickers:** "9 PM" from 0.5 to 2.8 s, and "Good morning" from 8.3 to 9.8 s, above his hair. Both are Baloo 2 800, and the script won't build if either leaves the safe box.
- **Lip flap:** the script reads `media/art/final/mouths/<frame>/` and `scripts/lipflap.py` automatically. F03's mouths were already finished, so **F03 already has lip flap**. The other five talking frames will pick theirs up on the next run.

**Checks after mux:**
- Duration is 27.100 s, 813 frames.
- Loudness is -14.0 LUFS, true peak -2.0 dBFS.
- No black, frozen or flashing frames, and no dropouts. Every frame moves.
- Frame 0 is F01 and no edge goes black.
- Stickers are inside the safe zones. A safe-zone sheet and a 2 fps contact sheet are in `video/build/qa/`.

**To rebuild:** from the project folder, run `../../.venv-parler/bin/python video/build_film.py` (about 1.5 min). Add `--out` for a new draft name or `--still <times>` for PNG stills. All timings, moves and stickers are in the tables at the top of the script.

**What is weak:**
1. **No one has looked at it.** Someone needs to watch it, check the sheets and full-size frames, and run an independent reel-qa pass.
2. **Frame 0 has no text.** Your timing starts "9 PM" at 0.5 s, but the reel skill wants text on frame 0 for the feed preview. Moving it to 0.0 is a one-number change.
3. **Five talking frames have closed mouths** (F06, F07, F09, F10, F13) until their mouths arrive. I haven't checked F03's mouths at full size. Its closed mouth looks noticeably different from the plate's own mouth, so check `mouths/F03/check.png`.
4. **The end of frame 6 is softer** than the rest because of the 1.45 push on a 941-px plate.
5. **The sharpening slightly crisps the approved art.** Compare against the originals before the final.
6. **F05 is clean for only 0.32 s** between two short dissolves.
7. **Pushes on the non-talking frames aim near the centre.** At 1.08 the drift is small, so even F02's push toward Mummy at the door is subtle.

Full notes are in `BUILD-NOTES.md`. Nothing was committed, pushed or posted. `video/build/` (238 MB) is only a cache and can be deleted.