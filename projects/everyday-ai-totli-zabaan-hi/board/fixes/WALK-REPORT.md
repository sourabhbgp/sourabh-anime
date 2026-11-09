I've re-rendered the two Scene 5 walking stretches so the picture now moves with his footsteps, and spliced them into a copy of FINAL5. The audio is FINAL5's track copied unchanged. I checked everything as stills and by measurement; nobody has watched it in real time yet.

**What I did**
- **Foot shot:** at 87.567 s the hall wide now cuts to a tight crop on his shoes, taken from the N5-02 frame. The whole picture drops 16 px so the foot lands on the 87.70 footfall. No new drawing: it's a sharper copy of the same frame, from the same Real-ESRGAN x4 output the existing plate was made from.
- **The move on him:** then N5-02. The whole image settles down 9 px on each footfall and rises between them. The push-in grows in two steps (850 to 740 px wide), quick mid-stride and almost still on each footfall.
- **N5-03:** same pan to her door as before, with a settle on 89.62 and a half-size one on 90.27 as his shoe leaves the frame. The bob stops by frame 2718 and the door holds still, so the room never moves on its own.
- **N5-08 (his own door, 96–97.4 s):** this was the same static picture under footsteps, so it got the same bob and a two-step push. The dip to black on top is as before.
- Every frame is one crop of one still: no rotation, skew or warp. I measured the output frames and the drift from a pure crop is effectively zero (shear up to 0.0002, stretch up to 0.0004).

**Footfall → picture beat**

| Footfall (s) | Frame | Picture | Fastest settle (frame) |
|---|---|---|---|
| 87.062 | 2612 | Hall wide, unchanged (he's tiny in the far doorway, so no bob) | – |
| 87.702 | 2631 | Feet crop, the foot lands | 2630.5 |
| 88.340 | 2650 | N5-02 settle, push step 1 | 2650.5 |
| 88.984 | 2670 | N5-02 settle, push step 2 | 2669.5 |
| 89.622 | 2689 | N5-03 settle during the pan | 2688.5 |
| 90.267 | 2708 | N5-03 half settle, shoe leaves the frame | 2707.5 |
| 96.173 | 2885 | N5-08 settle, push step 1 | 2884.5 |
| 96.817 | 2905 | N5-08 settle, push step 2, then the dip to black | 2904.5 |

**Replaced frames**
- **A:** 2627–2736 (87.567–91.233 s), 110 frames.
- **B:** 2883–2921 (96.100–97.367 s), 39 frames.
- Both are 1080x1920, 30 fps. All other frames are bit-for-bit identical to FINAL5, except a few hundred unchanged frames next to the stretches that had to be re-encoded. Those are visually identical to FINAL5 (at least 45.9 dB PSNR).

**Checks**
- **Footfall vs bob alignment:** all within 1 frame (largest gap 0.69 frames). I measured this back from the output frames, not just from the plan.
- **Flicker scan:** no flash frames, and no frame-to-frame jumps beyond FINAL5's own except the intended cuts.
- **Joins:**
  - The cuts at 2627, 2643 and 2686 are clean, and the cut to black at 2737 is unchanged.
  - Into N5-08 at 2883–2884, the new frames start from FINAL5's exact pixels and blend over 12 frames, so there's no colour step. Brightness matches FINAL5's within 0.2 levels there.
- **File:** same frame count and timestamps as FINAL5; audio identical.

**Not possible / worth knowing**
- **Footstep count:** only six steps are heard in the 86–91 s walk (four were cut in earlier edits), plus two in N5-08. There is no audible step at 90.8.
- **Colour:** FINAL5's Scene 5 is darker than what the original Scene 5 builder outputs, so I matched it with a fitted colour correction. The match is very close but not exact.
- **Small framing changes:**
  - N5-03 is cropped about 1.6% tighter to leave room for the bob.
  - The small camera jump FINAL5 had at the C4 cut, while the camera is on her door, is now one smooth push.
- **Bob size:** 9 px in the N5-02 shot (8 px in N5-03 and N5-08) is gentle; worth judging when you play it.
- **Files I didn't make or couldn't remove:**
  - `WALK-preview-85-99s.mp4` appeared in `render/fix-walk/` while I was working; I didn't make it and left it alone.
  - The tool blocked my cleanup, so intermediate files are still in `build/fix-walk/`, including about 280 MB of split video pieces in `seg/`. They can be deleted.

Files are in `render/fix-walk/`:
- `film-FINAL5-walk.mp4`
- `walk-f2627-2736.mp4`
- `walk-f2883-2921.mp4`
- `check-footfalls-sheet.png`
- `check-joins-sheet.png`
- `check-bob-graph.png`
- `checks.json`
- `WALK-NOTES.md`