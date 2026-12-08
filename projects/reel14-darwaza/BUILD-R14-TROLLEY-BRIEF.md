# Reel 14 Darwaza r14: fix ONE shot only (the trolley), and the shot-splice tool, then STOP

Never call the advisor. Time box 90 min. Do not touch r8-r13 files or any other shot.

## Why (Sourabh, 2026-12-08)
"When you fix one thing you break another. Why re-render everything instead of only the selected thing?" He is right:
every round (build_r13 imports build_r12 ... back to r8) re-renders all 4981 frames, so a change can leak into shots
nobody meant to touch. New rule: r13 is the MASTER; a fix replaces only that shot's frames; everything else stays
byte-identical; a checker proves it.

## 1. The tool: `projects/reel14-darwaza/video/shot_splice.py` (reusable for every later fix)
- Input: the master MP4, a frame range [a, b) and a folder of replacement PNG frames (or a render callback), output a
  new MP4 (new name per render, never overwrite).
- Preferred: GOP splice. Find the master's keyframes (ffprobe), widen [a, b) to whole GOPs [k0, k1), re-encode ONLY that
  span with the master's exact x264 settings (crf 16, preset slow, yuv420p, same SPS/PPS; check build_r13.py main()),
  frames in the span outside [a, b) re-rendered by the same build (deterministic) so they match, then concat with
  stream copy; audio stream copied untouched. If concat does not decode cleanly, fall back to decode-all, replace,
  encode once, and say so.
- Checker (`--verify`): decode master and new frame by frame; every frame outside [a, b) must be identical (GOP path:
  bit-identical packets outside [k0, k1); pixel-identical outside [a, b)); list every frame that differs; fail loudly if
  any differ outside the range. Also the audio stream hash must equal the master's. Write `video/r14/SPLICE-<name>.md`.
- Strip: before | after of the changed shot (every 4th frame, 240 px) to `reviews/r14/<name>-strip.png`.

## 2. The trolley fix (his note: "you broke the trolley", r13 at 0:19)
r13 added art13's step (`S3-01a-st`) and tug (`S3-01a-tg`) as region patches on S3-01a (`video/r13/build_r13.py`
`plate3_13`, the `name == "01a"` branch). The tug moves the trolley but the old trolley is not erased: a ghost edge and
doubled ridges on its right side. Revert to the shot he approved before r13: render the S3-01a frames WITHOUT that branch
(r12 behaviour; keep the cab wave branch and everything else), via a tiny `video/r14/render_r14.py` that imports
build_r13 and removes only that override. First find the exact r13 frame range of S3-01a's override (cam json /
`--frames`), then check the reverted frames frame by frame yourself: no ghost, no double trolley, no jump at the shot's
start and end cuts. If r12 itself has a ghost there, report it with frames; do not fix it.
Splice into `video/r13/darwaza-r13.mp4` > `video/r14/darwaza-r14a.mp4`, run --verify, copy to `~/Desktop/darwaza-r14a.mp4`.
Reply in 5 lines: output path, frame range changed, verify result (frames differing outside range = must be 0, audio
hash equal), strip path, anything odd. STOP. (The shoe shot is redrawn by another agent; it is spliced later with the
same tool after Sourabh approves the drawings.)
