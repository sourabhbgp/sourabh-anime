# Scene 2 slideshow v4: the match cut on his hair (2026-11-17)

Sourabh's new design; it replaces Round 3. Builder `build_slideshow_v4.py`, numbers in `timing-shots-v4.json`. Only
shot 1 and the audio change; shots 2 to 7 are v3's.

- **The cut.** Scene 1 v8 zooms in to his hair (1.65 at 34.67). The cut lands on S2-10 at the same hair framing: box
  (18.23, 5.36, 53.40), zoom 1.873.
  - It was registered on v8's frame 832 by edge correlation over the hair (`work/r4/ov1.jpg`,
    `work/r4/ov1-edges-zoom.jpg`).
  - The crown whorl, the hair outline and the ear lie within about 1% of the frame.
  - The collar mismatch of Round 3 is now mostly out of frame.
  - The overlay at the cut is `work/match-overlay.png`; 6 frames each side are in `work/r4/match-strip.jpg`, and the
    pair is in `work/r4/cut-pair.jpg`.
- **Sharp.** S2-10 is a Real-ESRGAN x2 plate (`plates/S2-10-x2.png`).
- **Motion.**
  - Scene 1 moves in at 23% a second, with its zoom focus at the top centre of the screen.
  - Shot 1 keeps that focus and turns the zoom round with a cosine over 0 to 0.5 s (peak zoom 1.95 at 0.25 s), then
    zooms out to the room at about 19% a second.
  - Over its last second it eases to about 4% a second, reaching zoom 1.10 at the soft cut into S2-11a (3.55). Shot 2
    continues 1.10 to 1.00.
  - The drift toward the room is one straight move. There is no still frame and no hard reversal.
- **Audio.** `audio/S2/S2-FINAL-R2-fade3.wav` comes from my `audio/S2/mix_s2_fade3.py`; the audio agent's
  `mix_s2_r2.py` is untouched.
  - It uses the same stems-A and master chain as R2. Scene 1's ring-out fades over 3 s from the cut with a cos² shape:
    it leaves slowly, then thins into the morning.
  - It is identical to R2 from 3.2 s.
- **Files.** `S2-slideshow-v4.mp4` and `-30fps`, with the audio checked against the wav (correlation 0.9996).
- **The join.** `S1S2-join.mp4` takes v8's frames 689 to 832 (frame 832 is the registered frame) and v4's first 8 s.
  The audio is S1-FINAL-space.wav to 34.67, then R2-fade3, with a 10 ms de-click.
- **Checks.** None of the three files has a frozen stretch over 1 s or any black.
