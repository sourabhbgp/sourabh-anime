# Darwaza v3 step 2: the Hook (builder)

Segment `step2/seg-H.mov` (+ `seg-H.json`): reel 0.00 to 10.07, ProRes 422 HQ, silent; H-07 runs on unblended past
6.45 as the handle under the 1.6 s dissolve into Scene 1 (join_step2.py blends it). Built by `build_hook.py` on
`seglib.py` (step 1's shots, cuts, cameras and pushes from `anim/V3/build_v3.py`; only the drawing inside each shot
changes). Prep: `prep_h.py` (registration, mattes, masks). Codex: `jobs-1.json` (14), `jobs-2.json` (8); weekly
quota 9% to 10%.

- H-00 head turn: 4 real in-betweens (turn/guide6.png, then full-size in-place edits e2 to e5), no crossfade, through
  one fixed mask (work/M00.png), room = H-00b. f0-7 H-00a, f8-9 e2 (eyes lead), f10-11 e3, f12-13 e4, f14-15 e5, f16
  H-00b. Lip sync from f16 on 'Sourabh?' (lips/h00b: 4 mouths on H-00b, head locked); f16-20 hold the slightly
  parted 'S' (the turn ends on an opening mouth).
- H-01: H-01b with lip sync on 'Aayi beta,' (lips/h01b).
- H-02 run: c02 to c08 (in-place edits of the current H-02a, posed by the approved old Hook run guide `anim/H/run/h`),
  each figure and reflection matted over one hall (H-02a; Codex's empty hall only where her H-02a figure was, because
  that edit redrew a far-wall cabinet). Twos; contacts H-02a 1.68, c05 1.93, H-02a 2.18, c02 on the cut.
- H-05: held (konte: one key, in the air).
- H-06: contact held 2 frames, then the sink on twos (guide sink/guide6.png, edits s2 to s5), glasses falling through,
  one mask (work/M06.png), room = H-06b.
- H-07: locked; the feet shadows shift weight once (3.55 to 3.75, a soft shadow change inside work/M07-feet.png); a
  slow blink on bell 2 (f130 to f134, eyes only, work/M07-eyes.png).
- Not done: the hair strand breathing and dust motes (motion design; nothing else in the frame moves).

## The final join (builder)
`anim/V3/join_step2.py`: reads every `step2/seg-*.json`, weights each segment by step 1's on-screen weights of its
shots (build_v3.join_k), so every cross-segment join is exactly step 1's; S3-07 is taken from seg-S3 (seg-E1's head
is its step 1 copy); black from bell 8; the v3b mix muxed as AAC 320k (sample-aligned). Any shot no segment covers
falls back to step 1. builder2's S1/S2 were rendered by `render_seg_single.py` (their code, one process per frame
range: their fork pool hung after frame 584). QA sheets: `qa_step2.py`; report `reviews/qa-darwaza-v3-step2.md`.

## Polish round 1 (POLISH-BRIEF-R1.md)
- H-06: drawer2's new H-06a/b (no plaster flakes, the glasses falling straight down by her cheek); the sink
  in-betweens redrawn to match (`sink_r1/guide6.png`, edits s2 to s5 copied into `sink/`, `jobs-sink-r1a/b.json`).
- H-07 (the 5.5 to 12 s hold): a very slow push in 1.00 to 1.05 (build_v3 H-07 cam), the feet shadows shift
  (3.55) and shift back (5.55 to 5.80), the strip of light under the door flickers as they move (4.95, 5.62, 6.70),
  one slow blink on bell 2.
- Cameras in build_v3.py (shared with builder2's S1/S2 and the join): S1-08 into S2-01 is one continuous push toward
  her on PATHS "door-table" (1.00 to 1.10 at the door, 1.22 at the table), so the same-plate dissolve never doubles;
  S3-A1 1.22 and S3-A2 1.10 toward her. seg-S1 and seg-S2 re-rendered by render_seg_single.py (builder2's code).
- S3-A3: S3-A3b (the box alone) held for the whole shot.

## Polish round 2 (QA 8)
- H-06: the glasses no longer hang mid-air at 2.93 to 3.15: cut out of H-06b (`glasses_r1.py`: gold rims by colour
  and local brightness plus the two lens ovals, the wall painted back) and dropped 8, 20, 36 px on f92 to f94.
