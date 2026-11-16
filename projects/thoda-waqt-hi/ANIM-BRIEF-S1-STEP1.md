# Brief: Scene 1 animation, Step 1: the timed slideshow on the final audio

You are a worker agent. Never call the advisor; if stuck, report and stop. Do not commit.

## Goal

Sourabh's control point for TIMING: the 39 approved Scene 1 frames cut to the FINAL audio, with only the slow camera
moves and plate dissolves already written in the board. No new drawing, no in-betweens, no lip sync, no effects. He
watches it and locks how long each cut is (and whether any frame drops). This is the plan's Step 1 (he approved the
6-step plan 2026-11-16; the old "no animatic of the board" rule was for rough boards, not this).

## Inputs

- Frames and cut sheet: `projects/thoda-waqt-hi/board/konte.json` (cuts S1-00w ... S1-08r, each `secs`, `panels`
  with `img`, and a `motion` note: push-in amounts, which plate a/b/c and when it dissolves) and `board/frames/`.
  Skip the refs cut (`"refs": true`). Do NOT edit konte.json or any frame (approved; Studio reads them).
- Audio: `projects/thoda-waqt-hi/audio/S1/S1-FINAL-snehithane.wav` (the approved final, about 41.7 s with the music
  ring-out; scene cut at 36.67 s) and `audio/S1/timing.json` (every line start/end and beat: her lines, his line
  6.71 to 10.14, shrug 12.02, exit 17.12, puddle step 19.27, gone 21.32, knees give 24.17, splash 24.57, drop lands
  30.37, his cry 30.52, scene end 36.67).
- Context: `board/S1-PLAN.md`, `board/DETAILS.md`, `projects/thoda-waqt-hi/LEARNINGS.md`. The audio got 11 s shorter
  than the board's timing (47.7 to 36.7 s): pauses were cut by Sourabh (dialogue gaps, the gap between her leaving
  and his knees). Retime to the audio, never stretch the audio.

## Do

1. **Retime**: give every cut a new start and length so each lands on its sound: her lines on the cuts that carry
   them (S1-01, S1-02 "Bhool jao mujhe" blow, S1-04s on "Kaha tha to?", S1-04e cut on her word "Ab"), his line over
   S1-03c, the shrug, her exit and puddle step (S1-05j on 19.27), the knee impact S1-07i1 on the splash 24.57, the
   drop S1-08d on 30.37, S1-08r holding to 36.67. Keep the board's order. Shorten proportionally where pauses were
   cut. A cut that would fall under about 0.7 s: keep it but flag it as a DROP CANDIDATE (his decision, not yours).
   Write `projects/thoda-waqt-hi/anim/S1/timing-cuts.json` (cut id, start, length, plates and dissolve times) and
   `S1-TIMING.md` (one plain line per cut: id, start, length, what you shortened and why, flags).
2. **Render** `projects/thoda-waqt-hi/anim/S1/S1-slideshow-v1.mp4`: 1080x1920, 24 fps, H.264 + AAC, the final audio
   from 0 to its end (last frame held under the music ring-out). Each cut: its plates with the board's push or pull
   (eased, the amounts in the `motion` note scaled to the new length) and its a/b dissolves at the noted moments
   (retimed). Hard cuts between cuts unless the board says otherwise. No rain, no effects, no text burned in.
   Use ffmpeg (or a small Python + ffmpeg script you keep in `anim/S1/`); smooth sub-pixel moves (no jitter: scale
   up the source first or use a high-quality zoom), no black edges.
3. **Check**: ffprobe length = audio length; frames at each cut boundary look right (no black, no wrong plate);
   moves smooth (strip a few frames); audio in sync (a line starts within one frame of its cut where the board ties
   them).
4. **Page**: `projects/thoda-waqt-hi/anim/S1/watch.html`: the video player on top (served by
   `scripts/serve_listen.py`, which supports seeking; start it on port 8771 for `projects/thoda-waqt-hi/anim/S1` in a
   new herdr pane... no: just run it in the background with nohup and print the URL), and below it the cut list from
   S1-TIMING.md where clicking a cut id jumps the video to that cut. Drop candidates marked.

Report in under 10 lines: the URL, total length, which cuts got shorter and by how much, the drop candidates, anything
you were unsure of. Then stop.
