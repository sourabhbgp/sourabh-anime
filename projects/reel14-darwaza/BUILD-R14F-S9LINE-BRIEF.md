# Reel 14 Darwaza r14f: Beta 45's new scene 9 line (sound + his lip flap), spliced, then STOP

Never call the advisor. Time box 90 min. Touch only this line's sound window and his S9 standing shot's mouth frames.
Master: `video/r14/darwaza-r14e.mp4` (the chair shot, being made by build14e now: WAIT until it exists and its SPLICE md
says PASS; prepare meanwhile). Tool `video/shot_splice.py` (`--verify`), render pattern `video/r14/render_r14b.py`.

Sourabh APPROVED (2026-12-09 00:14) the line "Mummy, office mein hoon. Kaisi ho?", take `r14v4-s09b-a` ([flat],
2.31 s, tempo 1.00): `sound/r14/s9-line/s9-line-v4.json` (pick1: file, start/end on the r13 sound clock and the
flight clock = picture clock), made by `make_s9_v3.py`-style scripts there. It replaces "Mummy, two minute hain bas."
(r13 take `r13-s09b2-b`).
1. SOUND: the reel's sound is `sound/r13/reel-r13-flight.wav` (+ stems `sound/r13/stems-flight/`, `video/r13/mix_flight_r13.py`).
   Make `sound/r14/reel-r14f.wav`: the old line out of the dialogue stem, the new take in at its start/end, same
   perspective chain as the old line (office room, `sound/r13/PERSPECTIVE.md`), same level (match loudness of the old
   take within 0.5 dB), music/bed ducking re-timed to the new line if the mix ducks per line. Everything outside
   [new start - 0.3 s, old end + 0.3 s] must be sample-identical to reel-r13-flight.wav: prove it (max abs diff = 0).
   Whisper the new window (mono, phone): every word right.
2. PICTURE: his S9 standing shot (S9-01s, `video/r13/build_r13.py` scene 9 / CHECK.md note 3): his mouth flap (m1
   open, m2 half, closed = plate) re-timed to the new take's syllables (amplitude envelope, on twos as before); his
   face before and after as now (smile, then the faded smile on her "Seedha ghar aana", brows up later). Only the
   frames whose mouth changes are re-rendered.
3. Mux: video via shot_splice (only those frames), audio = reel-r14f.wav encoded once (AAC 256k 48k as the build).
   `--verify` video (0 frames / packets differ outside the mouth range); for audio report the PCM proof from step 1.
   Out: `video/r14/darwaza-r14f.mp4`, copy `~/Desktop/darwaza-r14f.mp4`, strip `reviews/r14/r14f-s9-strip.png`,
   loudness of the whole file (-14 LUFS target as r13, -1 dBTP). Reply in 5 lines: path, ranges, verify + audio proof,
   Whisper, anything odd. STOP.
