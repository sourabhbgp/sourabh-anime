# Scene 2 slideshow v3 (Round 3: the match cut), 2026-11-17

v2 with only shot 1 changed. Builder `build_slideshow_v3.py`, numbers in `timing-shots-v3.json`.

## Outputs

- `S2-slideshow-v3.mp4` (24 fps) and `-30fps`, audio `S2-FINAL-R2-nomusic.wav`.
- No M2/M3 copies: the music now waits for Sourabh's track.
- `S1S2-join.mp4` is rebuilt from Scene 1 **v6**: frames 688 to 831, then S2 v3. Its audio is Scene 1's final wav to
  34.67, then R2-nomusic, with a 10 ms de-click.
- `work/match-overlay.png` is the 50% blend at the cut. `work/r3/match-strip.jpg` shows 6 frames each side.

## The match

- **Registration.** S2-10's first box is (5.73, 5.46, 86.14), zoom 1.161 (it was 7, 7, 83.3). It was fitted on
  landmarks (`work/r3/landmarks.jpg`) and checked on an edge overlay (`work/r3/ov_head-edges.png`).
  - Hair sides: within about 0.5% of the frame.
  - Fringe and ear: about 1%.
  - Crown: about 2% (S2-10's hair is drawn taller).
- **Not fixable by the camera.** In S2-10 the collar V and the shoulder line sit about 4 to 5% lower, because its
  neck is drawn longer and its head higher on the shoulders. Matching them would move the head off by the same
  amount. Fixing it needs an art edit of S2-10: neck shorter, collar and shoulders up about 4% of the frame, head
  unchanged. Today the head reads as one outline across the cut, and only the collar and sleeves double in the overlay.
- **Motion.**
  - Scene 1 ends on a creep in of 0.0075 zoom a second at 1.0189 (0.74% a second). Its box is clamped to the plate's
    top-left corner, so the picture grows away from the screen's top-left.
  - Shot 1 carries exactly that across the cut: same anchor, same rate, from 1.161 to 1.171 by 1.2 s.
  - The speed then eases through zero (cosine, 1.2 to 2.4 s) into the pull back, about 5% a second, to 1.07 at the
    soft cut (3.55). Shot 2 then pulls back 1.10 to 1.00.
  - There are no still frames: one frame pair at the turn (about 1.5 s) is nearly still, the bottom of the ease.
- **Cut on the drop.**
  - In Scene 1 v6, tear 1 leaves his chin at 34.45 and falls 34.45 to 34.70, fading. At the cut (34.67) it is in its
    last frames (about 12% opacity), so the cut lands at the END of the fall, not on it.
  - To cut ON the drop, Scene 1 needs a tiny retime, which I did not make: start tear 1 about 0.12 s later
    (`build_motion_v6.py` TEAR1 32.78 to 32.90). It then leaves the chin at about 34.57 and is mid-fall at the cut.
  - The audio and the cut stay where they are.

## Checks

- No frozen stretch over 1 s and no black in all three files.
- The 6 frames each side of the cut were checked: Scene 1's creep then S2-10's continue with no jump in size or place
  of the head.
- Shots 2 to 7 are unchanged from v2.

## Update 2026-11-17: Scene 1 v7, the cut lands on the drop

- Scene 1 v7 (`anim/S1/motion/REPORT-v7.md`) starts tear 1 0.12 s later: it leaves his chin at 34.58 and is falling at
  34.625 and 34.667. `S1S2-join.mp4` is rebuilt from v7 (frames 688 to 831), with audio from Scene 1's final wav, then
  R2-nomusic.
- v3's audio was checked against the wavs. Both the 24 and 30 fps files correlate 0.9996 with S2-FINAL-R2-nomusic
  (0.80 with M1 and 0.83 with A), so no re-mux was needed.
- `work/match-overlay.png` is remade from the v7 join. `work/r3/match-strip-v7-chin.jpg` shows 6 frames each side,
  close on the chin.
