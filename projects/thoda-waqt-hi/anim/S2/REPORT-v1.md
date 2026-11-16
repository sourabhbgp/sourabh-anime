# Scene 2 slideshow v1 (Step 1), 2026-11-16

Scope: Sourabh's change in `ANIM-BRIEF-S2.md` (Step 1 only, like Scene 1's version A slideshow). No lip sync, no
in-betweens, no window rain, shadows or layers.

## Outputs

- `S2-slideshow-v1.mp4` (24 fps, 738 frames, audio `S2-FINAL-A.wav`) and `S2-slideshow-v1-30fps.mp4`.
- `S1S2-join.mp4`: Scene 1 v4's last 6 s (frames 688 to 831, cut at 34.67) into Scene 2's first 8 s. Audio: Scene 1's
  final wav 28.67 to 34.67, then Scene 2's from 0, with a 10 ms de-click.
- `S2-TIMING.md` (one line per shot), `timing-shots-v1.json`, `watch.html` (v1 on top, shot table, join check).
- Builder `build_slideshow_v1.py` (version A's method: sRGB mixing, soft cuts, swaps clear of joins, steady moves).

## Checks done

- **Match cut:** head on head. S2-10's box (7, 7, 83.3) against S1-08c4q at 1.019: crown and hair sides within about
  2% of the frame. Checked frame by frame in the join file (`work/check/0-match.jpg`). Night to morning light is by design.
- **No frozen stretch over 1 s and no black** in all three files. The only still moment is shot 1's first 0.4 s.
- **Every join and swap checked frame by frame** (`work/check/`). Two problems were found and fixed:
  - 14c to 16a doubled her face. My head positions were off by 6%. It is now registered by correlation and the
    join is shorter (6 fr).
  - The body-move swaps showed a double head and a ghost hand for 3 to 4 frames. They are now short: head lift
    2 fr, hand 4 fr, fingers 4 fr, lean 6 fr then 4 fr.
- **Numbers:** one change per 2.56 s; mid-blend 10.6%; eye-trace jumps up to 18%; pushes 1.9 to 2.8% a second.

## Known, for Sourabh or the next step

1. **Her steps (14.76 to 16.34) play over S2-13b, where she stands still in the door.** The 0.6 s dissolve
   (time passing) carries her to the bed. A walk needs drawn frames, or the steps could start under the dissolve
   (an audio change).
2. **The zoom out from his eyes (shot 3) is fast:** 3.0 to 1.25 in 4.6 s, about 18% a second (the rule is 2 to 3.5,
   with one deliberate move up to 6). That is what the frames were made for (12a = the box of 12b). If it feels
   rushed, end it at 1.5 or hold the eyes longer.
3. **Pose swaps are still blends, the Step 1 method.** The lean (16a to b to c), her hand and his fingers each show
   1 to 3 ghost frames. These are the places for in-betweens in the next step, about 3 to 4 drawings each, eased into
   the key: the lean a to b to c, her hand rising and landing, his fingers letting go, and the two door moves.
4. **The crying shoulders at the end (S2-16c, 25.11 and 25.91)** need drawn frames in the next step. Plan: 2 to 3
   drawings of 16c with the shoulders a little up and forward on each catch (head locked to her shoulder, her hands
   locked), held 2 to 3 frames each, then easing back.
