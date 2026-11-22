# Brief: the Hook, video step 1 (slideshow on the approved audio)

Worker agent: never call the advisor. Do not commit. Do not edit konte.json or any frame.

Sourabh approved the Hook board (all frames in `projects/darwaza-hi/board/frames/`, H-01a to H-04) and the Hook
audio (`projects/darwaza-hi/audio/H/H-mix.wav`, 6.0 s, `timing.json` has the line and every sound beat).
Step 1 of a scene's video (his rule) = the approved frames with camera moves, joins and timing on the approved audio.
NO lip sync, NO in-betweens, NO motion design yet: those come only after he OKs this step.

## Read first
- `projects/darwaza-hi/board/konte.json` (cuts H-01 to H-04: camera per cut), `H-PLAN.md`, `DETAILS.md`.
- `projects/darwaza-hi/audio/H/timing.json` (line 0.68 to 3.42, chair, run, snag, impact, bell 2, tail).
- Reuse: `projects/thoda-waqt-hi/anim/S1/build_slideshow_v2.py` (sub-pixel LANCZOS zoom boxes) and its brief
  `projects/thoda-waqt-hi/ANIM-BRIEF-S1-STEP1-V2.md` (what Sourabh said about v1: "too much is changing, it pains the
  eye... it looks like it vibrates": every join smooth, always moving, never shaking).
- Skills: `reel-direction` (joins), `reel-qa` (run its checks on your render before reporting).

## Rules
1. Picture follows the audio: H-01a until the bell lands, H-01b (her turn, face lit) under "Sourabh? Aayi beta,
   aayi!", H-02a/b on the run and the snag, H-03a/b on the fall (cut on the glasses clatter), H-04 held from the thud
   to the end (6.0 s), locked, no move.
2. The fall is the one place for quick cuts (it is action): H-02 and H-03 may be short, but no flicker and nothing
   under about 0.5 s; the cut INTO H-03 is hard on the impact sound. Everywhere else joins are soft (a 0.4 s dissolve),
   pose swaps inside a cut a 10 to 14 frame dissolve.
3. Every shot except H-04 a slow, continuous, eased push (about 1.00 to 1.06; konte says H-01 1.00 to 1.06), sub-pixel
   smooth. Check a 1 s strip at full res frame by frame: no jumps, no wobble.
4. Frame 0 is H-01a (her face) with the bell. 1080x1920, 30 fps, the approved audio muxed unchanged.
5. Output in `projects/darwaza-hi/anim/H/`: `H-slideshow-v1.mp4`, `H-TIMING.md` (one line per shot: ids, start,
   length), `build_slideshow.py`, and `watch.html` (the video plus the shot list). Serve with
   `scripts/serve_listen.py` on a free port if it is not already running, and give the URL and the file path.
Report in under 8 lines: shot count, shortest shot, QA result, anything unsure. Then stop.
