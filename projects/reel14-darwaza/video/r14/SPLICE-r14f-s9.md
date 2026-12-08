# Splice r14f-s9: PASS

- master `projects/reel14-darwaza/video/r14/darwaza-r14e.mp4` (4981 frames), new `projects/reel14-darwaza/video/r14/darwaza-r14f-video.mp4`
- replaced frames [2943, 3021) (78 frames, 98.10-100.70 s); re-encoded GOP span [2943, 3021) (GOP splice: packets outside the span stream-copied)
- frames that differ from the master: 78 (2943-3020)
- frames that differ OUTSIDE [2943, 3021): **0** 
- video packets outside [2943, 3021) not bit-identical: **0**
- audio: stream md5 master `MD5=a2b59b9ee4861f5db4b79f82a58de49c` new `MD5=a2b59b9ee4861f5db4b79f82a58de49c`; packet list (pts, size, md5) md5 master `3d8013c83ae1f7d6570e20c081129785` new `3d8013c83ae1f7d6570e20c081129785`: **equal**
- strip (before top, after bottom, every 4th frame of the range, the cut frames either side marked): `/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/reviews/r14/r14f-s9-strip.png`


## Final mux (BUILD-R14F-S9LINE-BRIEF.md)

- `darwaza-r14f.mp4` = this file's video stream copied (video stream md5 `8e015d96e47ed235f2d0c2480e497aee` in both) + `sound/r14/reel-r14f.wav` encoded once (AAC 256k, 48 kHz, as build_r13.py).
- Mouth frames (new lip flap): 2950-3015. 2943-2949 and 3016-3020 are re-rendered only because x264 re-encodes the whole GOP span; their picture is unchanged (closed mouth in both; r14e master's PNG chain), codec-level difference only.
- Audio PCM proof (`sound/r14/reel-r14f.json`, `sound/r14/mix_r14f.py`): reel-r14f.wav vs reel-r13-flight.wav, max abs diff 0 (24-bit ints) outside [98.037, 100.947] s. The AAC re-encode of the whole track drifts after the window at codec level (decoded r14e vs r14f: -67 dB at 101-110 s, -103 dB after 110 s; identical before 98.03 s).
- Loudness of the file: -14.1 LUFS integrated, true peak -1.8 dBTP.
