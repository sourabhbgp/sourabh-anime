# r14m integrator report

1. Length: 2:21.03 (4231 frames), was 2:21.43. The only cut is scene 6's echo: 85 frames became 73 (-0.4 s), and its audio was cut at r14l 56.93-57.33 s.
2. Picture: 0:37.9-0:45.5 office (s5); 0:54.5-0:56.9 echo re-cut (s6 a); 1:17.7-1:34.8 scene 9 (s9); 1:36.8-1:38.3 bell v2 (s10b); 1:54.4-1:59.1 two-shot; 1:59.1-2:04.0 her close; 2:05.2-2:08.6 bow; 2:16.0-2:21.0 last picture (s10).
3. Approvals: all four s10 clips that needed his yes are spliced per S10-YES.md. The bell is the s10b v2 clip; s10's rejected bell clip was not used.
4. Picture proof: outside the nine ranges every r14l frame equals its r14m frame, except 3 codec-only frames (2340-2342, the s9 GOP lead-in, mean diff 1.67). Every video packet outside the re-encoded GOPs is bit-identical. Inside the ranges r14m matches the clips at codec level (mean 1.7 to 1.9).
5. Stems fixed: the last 1.9 s were restored from the r13 stems. The chain on the fixed stems now reproduces r14l to 2 LSB, the ending included. One spot at 80.8-81.3 s differs by up to -65 dBFS (an old compressor-state trace); it is outside every edit window, so r14l's own samples stay there.
6. Sound changes: a soft swell (the score's opening Sa phrase) blooms right after "Ji... aap kaun?" (1:48.0) and ducks under his line. Before "Ghar jaiye" (2:07.6) the score swells +4 dB in the sob gap, ducks under her line, then opens into the last picture. Lines keep 28 dB or more over the score: medians 28.8 and 28.2 ("Ghar jaiye" was 14.2 before).
7. QA minors fixed: the echo exit now glides over 2.3 s (0:51.8 to 0:54.1). The scene 8 exit ramps from 1:15.5 and the score is gone before the flash ends. The last note (ga) now decays on its own: 0.94 s of its sustain was removed inside the note, and only the breath and room floor fade over the last 0.4 s.
8. Proof: outside the 5 sound windows and the s6 join the PCM is identical to r14l (max diff 0, 24-bit). No new clicks. -13.8 LUFS, -1.8 dBTP after AAC, the same as r14l, kept so the PCM outside the windows stays unchanged. Whisper lost no line.
9. Skipped: QA minors 3 to 7 (not in this brief), and changing loudness to exactly -14.0, which would change every sample.
10. Where to look first: the swell after "aap kaun" (1:48-1:50), the scene 9 faces (1:20-1:35), the new bell (1:37), and the ending note (2:19-2:21).

Files: `video/r14m/darwaza-r14m.mp4` (copy at `~/Desktop/darwaza-r14m.mp4`); picture lock before the s10 clips: `video/r14m/darwaza-r14m-pic.mp4`.
Proof per step: `video/r14m/SPLICE-r14m.md`, `check-final.json`.
Sound: `sound/r14m/mix_r14m.py`, `reel-r14m.json`, `stems-r14m-*.wav`, `whisper-r14m.json`.
Strips: `reviews/r14m/changed.png` and `p1` to `p5-strip.png`.
