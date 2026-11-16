# Scene 2 slideshow v8: scratch music (2026-11-17)

v7's picture, unchanged; `S2-slideshow-v8.mp4` and `-30fps` are v7's video stream with new audio (correlation 0.9997
with the wav). The audio is `audio/S2/S2-FINAL-reprise.wav`, from my `audio/S2/mix_s2_reprise.py`.

- **Source.** The reference reel's Snehithane reprise (`audio/S1/music-cands/11-ref-harrykehl-PRIVATE.wav`, 28.68 s).
  It is SCRATCH only: private, not licensed. The final music is done in Edits at the end.
- **On top of `S2-FINAL-norain`.** Voices, room, fx and Scene 1's 3 s ring-out fade are its stems, unchanged. The
  file is identical before 8.3 s.
- **The shape.**
  - Scene 1's music fades over 3 s after the cut, then there is no music in the early morning.
  - The reprise enters very softly on his turn (8.36) from its quieter opening section, not the loud main passage
    Scene 1 ends on. It sits about 27 to 28 dB under speech, low under her face, the door, her steps, the sit and the
    silence.
  - The clip's own drop-out (sound ends at track 13.04, then digital silence) falls after his fingers let go.
  - Its full part re-enters exactly on head_to_shoulder (24.46). To place it there, the silent gap is lengthened by
    0.415 s: silence inserted into true digital silence, so there is no audible join (under 1.4e-6 within 0.25 s).
  - The full part stays low under his two catches and is ducked there (900 to 2400 Hz, -10 dB). His catches sit 5 and
    2 dB over the music. Then it rises to about 22 dB under speech and is still playing at the end (track 21.99).
  - No loop was needed.
- **Checks.**
  - Peak is -1.9 dBFS. There is no new click (the largest sample step is her line, as before), no gap except the
    clip's own drop-out (21.2 to 24.5), and no lift at the end.
  - The join (S1 v10 into v8) is steady across the cut: -18 dB on both sides, no click.
  - No frozen stretch over 1 s and no black in any file.
