# Scene 2 slideshow v6 (2026-11-17)

v5 with Scene 1 v10's longer last shot and the morning without rain. Builder `build_slideshow_v6.py`. Scene 2 time 0
is still the cut, now Scene 1's 36.42.

- **The cut.** It uses the same registered S2-10 framing as v5: Scene 1's end framing is unchanged, and the overlay
  at v10's frame 874 was rechecked (`work/r6/ov1.jpg`). The turn now starts from Scene 1's slower 5.5% a second; the
  zoom out is about 8.2% a second.
- **Audio: `audio/S2/S2-FINAL-norain.wav`** (my `audio/S2/mix_s2_norain.py`; the audio agent's mix scripts are
  untouched).
  - The room is rebuilt from mix_s2.py's own code; with the drizzle kept it matches stems-A/room.wav (residual
    -92 dB).
  - The drizzle bed is dropped. The after-rain drips are 3 dB lower to 4 s, then thin to none by 12 s.
  - Room air and the far crow are unchanged. Voice and fx are stems-A unchanged.
  - There is no scooter in the approved mix, so none was added.
  - Scene 1's music ring-out is picked up at 36.42 (no repeat across the cut) and fades over 3 s.
  - No windows under -70 dBFS; the peak is -1.9 dBFS. The quiet stretches are now about -53 to -56 dBFS (the drizzle
    was about -39).
- **The join.** `S1S2-join.mp4` takes v10's frames 731 to 874, then v6's first 8 s. Its audio is S1-FINAL-space-cut3642
  to 36.42, then norain.
  - Across the cut the level is steady (-18 dB on both sides) and there is no click (the largest sample step there is
    below the file's 99.9th percentile).
  - Picture: hair on hair. The tear is falling in the last two Scene 1 frames.
- **Checks.** No frozen stretch over 1 s and no black in any file.
- **Pending.** Re-render from the rain-free frames (S2-10's Real-ESRGAN plate is redone then). The door move becomes
  hard swaps 13a, a1, a2, 13b once the in-betweens land.
