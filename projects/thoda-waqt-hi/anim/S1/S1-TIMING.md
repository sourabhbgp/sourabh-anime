# Thoda Waqt S1: slideshow timing (animation Step 1)

Video: `S1-slideshow-v1.mp4` (1080x1920, 24 fps, 41.67 s = the final audio; the scene cuts at 36.67 s, the last frame
holds under the music ring-out). Cut starts come from `audio/S1/timing.json` (made on the final mix). Board total 47.7 s,
now 36.67 s. A shortened cut keeps the board's camera SPEED, so its push travels only part of the board's amount.
Rebuild: `build_slideshow.py` (writes `timing-cuts.json` and the MP4).

One line per cut: id, start, length (board length), what changed, flags.

- **S1-00w** 0.00 s, 2.00 s (board 2.0 s, same length). Very slow push 1.00 to 1.04 (camera note). Her first line starts at 0.35.
- **S1-01** 2.00 s, 1.09 s (board 2.4 s, 1.31 s shorter). Her line 1 runs on over it; cut moved to the hand-tightens beat 3.087. Push goes only part way (about 1.00 to 1.045, same speed as the board). Her shoulder parallax needs layers: later.
- **S1-01f** 3.09 s, 0.70 s (board 1.6 s, 0.90 s shorter). Her hand on the umbrella; ia to ib (fingers tighten) at 0.20 s, 6 frames (the board gives no time; its motion line still describes the old feet shot). **DROP CANDIDATE (0.70 s)**
- **S1-02** 3.79 s, 2.71 s (board 4.4 s, 1.69 s shorter). 'Bhool jao mujhe' at 3.87; a to b on 'mujhe' (4.40); b to c proportional (board 3.2 s) at 5.76, before his breath and line. Pause before his line shortened by the audio.
- **S1-03c** 6.50 s, 3.80 s (board 5.0 s, 1.20 s shorter). His line 6.71 to about 9.6. c to d starts as 'jaogi' ends (9.62) instead of 4.1 s in, so d holds only about 0.35 s. The board's after-line wait is gone with the shortened gap.
- **S1-03f** 10.30 s, 0.31 s (board 1.2 s, 0.89 s shorter). Feet, his half step: a 0.08 s then b. Only 0.31 s left between his line and her answer. **DROP CANDIDATE (0.31 s)**
- **S1-03h** 10.61 s, 0.73 s (board 2.8 s, 2.07 s shorter). The reach: hand lifts at 0.10 s; the board's 1.9 s wait is now about 0.35 s (gap 9.9 to 11.4 cut to 1.5 s by him). **NEAR DROP (0.73 s)**
- **S1-04s** 11.34 s, 1.78 s (board 2.0 s, 0.22 s shorter). 'Kaha tha to?' from 11.42; a to b centred on the shrug beat 12.02; b to c proportional at 12.59.
- **S1-04e** 13.12 s, 4.00 s (board 4.0 s, same length). Cut 0.10 s before 'Ab' (13.22). Push 1.00 to 1.06 by 1.4 s ('gaya' ends 14.45), a to b at 1.4 s, then the push eases to a stop at 1.08. Hard cut out on her exit 17.12.
- **S1-05t** 17.12 s, 1.80 s (board 1.8 s, same length). hard cut in on her exit 17.12. Push 1.15 to 1.18. The umbrella's slide is a cut-out layer job (later); here a to b is a 0.5 s dissolve at 0.8 s.
- **S1-05j** 18.92 s, 1.10 s (board 1.1 s, same length). Hard swap a to b on the puddle step 19.27.
- **S1-05p** 20.02 s, 1.81 s (board 2.3 s, 0.49 s shorter). Starts on 'colder' 20.02. a to b proportional (20.49); b to c centred on 'her gone' 21.32 so the hand-closed plate gets about 0.3 s alone.
- **S1-06** 21.83 s, 0.81 s (board 1.6 s, 0.79 s shorter). Halved by the cut gap (her gone to his knees: 2.85 s). Gaze drops (b) at 0.46 s.
- **S1-06w** 22.64 s, 0.81 s (board 1.6 s, 0.79 s shorter). Halved by the same gap. Held still (board).
- **S1-07** 23.46 s, 1.11 s (board 1.8 s, 0.69 s shorter). Hold on a, b (knees give) from the knees-give beat 24.17, fully in at the impact cut. Creeping push, faster at the end (part way, board speed).
- **S1-07i1** 24.57 s, 0.80 s (board 0.8 s, same length). Hard cut on the knee splash 24.57.
- **S1-07t** 25.37 s, 2.40 s (board 2.4 s, same length). Starts on S1-05t's last box, pulls back to full.
- **S1-08a** 27.77 s, 1.60 s (board 1.6 s, same length). Held still (board gives no move).
- **S1-08d** 29.37 s, 1.80 s (board 1.8 s, same length). Locked camera. The drop lands at 1.0 s = 30.37 (the drop is the motion layer, later).
- **S1-08g** 31.17 s, 1.60 s (board 1.6 s, same length). still. The grip (b) at 0.5 s (the board gives no time).
- **S1-08i2** 32.77 s, 0.90 s (board 0.9 s, same length). still. The puddle drop at 0.3 s (33.07).
- **S1-08r** 33.67 s, 3.00 s (board 3.0 s, same length) (3.0 s; its motion line's 4.8 s is from before the retime). Push 1.12 to 1.35 over 2.5 s, dissolving into the drawn match frame c as it lands; c still for the last 0.5 s and held under the music ring-out to the end of the audio.

Drop candidates (his call): S1-03f (0.31 s, the feet half step) and S1-01f (0.70 s, her hand tightens).
Near: S1-03h (0.73 s; the reach's 1.9 s wait is gone).

Not in this step (later layers): rain, the umbrella slide in S1-05t, the falling drop in S1-08d, her shoulder and his
hand parallax, blinks, lip flap, shoulder tremble.
