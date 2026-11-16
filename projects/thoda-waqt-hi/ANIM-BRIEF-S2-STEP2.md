# Anim brief: Scene 2 step 2 (fluid): Mom's lip flap + in-betweens

Worker. Never call the advisor. Do not commit. Load `reel-art`, `reel-expression`, `reel-qa`, `continuity-check`.
Base = Scene 2 v8 (`anim/S2/S2-slideshow-v8.mp4`, builder `anim/S2/build_slideshow_v8.py` or the newest, `S2-TIMING.md`,
`REPORT-v7.md`, `REPORT-v8.md`); approved frames `board/frames/S2-*.png`. Work in `anim/S2/step2/` as PATCH modules (like
Scene 1's `anim/S1/lipsync/` and `anim/S1/cryface/`); another agent is doing his crying shoulders in S2-16c with the
video model (do not touch S2-16c's last shot). The S2 builder merges all patches into v9.

## Rules (Sourabh)
No wind indoors: no saree, hair or curtain motion. Silent faces move at most once. Drawn frames for body moves, never
warps of a body part (memory no-part-warps). Same-face picture changes inside a blink (memory cut-inside-blink).
Mother never cries.

## Do
1. Mom's line "Raat bhar soya nahi?" (5.70 to 7.51) on S2-11b (she is at the door in the wide). If her mouth is big
   enough to read on a phone: small lip flap with Codex-drawn mouths off her face crop (closed / slight / open / o),
   exact words, `scripts/lipflap.py`, method of `anim/S1/lipsync/`. If too small to read, say so and skip.
2. In-betweens where a pose now blends or jumps (REPORT-v7/v8 list them): her hand rising to his shoulder (S2-14a to
   14b to 14c), his fingers letting go, his lean onto her shoulder (S2-16a to 16b to 16c), his head lift (S2-11b to 11c).
   For each move: 1 to 3 drawn in-betweens as EDITS of the approved frames (fresh chat per move, only the moving part
   changes), timed in thirds (memory inbetween-method, docs/research/inbetween-thirds-2026-11-16.md), hard swaps on twos.
   Check every drawing at full size (hands, fingers, thumbs, no ghost).
3. A short test per patch and a strip of each move every frame; check yourself. Report in 4 lines (what is done, what
   was skipped and why, files). Stop.
