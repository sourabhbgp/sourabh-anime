# Scene 2 slideshow v2 (Step 1), 2026-11-16

v1 plus the orchestrator's three notes. Builder: `build_slideshow_v2.py` (writes `timing-shots-v2.json`).

## Changes

1. **Calm zoom out from his eyes (shot 3, 8.36 to 12.90).** It is one steady move, 3.00 to 2.30 in S2-12b's frame, at
   5.5% a second (v1 was 18%). It goes from his eyes out to his brows and nose, and his eyes drift up to 45% of the
   screen so the cut to her face stays near the 25% eye-trace limit (25.3). His full face now comes in shot 5. The
   sharp S2-12a still covers the middle; S2-12b's edge is only a little softer at the mouth, and no seam shows.
2. **Her steps no longer play over her standing still.**
   - Shot 4 (her face, 12.90 to 15.06): the door swap is 14.06 to 14.39, on the hinge.
   - A soft cut at 15.06 (8 frames) goes back to HIS face (S2-12b) as her steps come: he hears her coming, with a
     slow push from 1.25 to 1.30. This shot is 1.64 s long.
   - A soft cut at 16.70 (8 frames) brings in S2-14a, fully in on she_sits (16.87).
   - v1's 0.6 s dissolve is gone.
   - The head lift S2-11c stays (the peak Sourabh named; a first v2 dropped it, the orchestrator reversed that):
     b to c 7.80 to 7.88 (2 frames, one faint mid frame, no double head), c held 0.36 s, then the cut on the action.
   - Count: 13 changes (6 joins and 7 swaps), one every 2.37 s, a little over the 2.5 s guide by choice. Mid-blend
     is 10.8%. The shortest shot is 1.64 s.
3. **Audio.**
   - `S2-slideshow-v2.mp4` and the `-30fps` copy use the music proposal M1.
   - `S2-slideshow-v2-M2.mp4` and `-M3.mp4` are the same video stream with only the audio swapped. The three
     audio tracks were checked as different by md5.
   - `S1S2-join.mp4` is rebuilt from Scene 1 **v5**: frames 688 to 831, cut at 34.67. Its audio is Scene 1's final
     wav, then S2-FINAL-M1, with a 10 ms de-click.

## Checks

- No frozen stretch over 1 s and no black in all five files.
- Frame by frame (`work/check2/`): the match cut (head on head), the head lift and the cut on his turn (24 and 30 fps), the 12.90 join, the door swap
  and the 15.06 join, and the 16.70 join. No double faces outside the 6 to 8 frame soft cuts.
- Unchanged from v1: the hand, finger and lean swaps (1 to 3 ghost frames each, for the in-betweens step).
