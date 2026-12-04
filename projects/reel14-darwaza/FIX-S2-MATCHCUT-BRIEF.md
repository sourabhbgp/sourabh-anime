# Reel 14 Darwaza: scene 2 opens as a MATCH CUT of the floor-face shot (r3), lean

Never call the advisor. Time box: 60 minutes. Per drawing: one full-size look, at most ONE fix. No review agents.
Load `studio`, `reel-art`, `continuity-check`; images via `scripts/codex_image.py`. Re-read `board/konte.json` before
writing, only add your ids. Never overwrite r2 files: new names (r3).

## Sourabh's note on `video/s2/hook-plus-s2-r2.mp4` (2026-12-04)
The flashback must be a MATCH CUT: the SAME camera angle as the hook's floor-face shot (`S1-H9fa`: floor-level, front
door at picture left, the flower picture, key hooks and switch on the back wall). Same placement of the door and
everything, but years earlier: fresh, bright, alive. And young Mummy comes in THIS angle, going to the door. The
side view (S2-01e/f) is out: "it does not look good. I want this one, this angle... so that people know that a
transition happened."

## Part A: art
1. `S2-00-plate`: young-era state of the H9f view. Start from `board/frames/S1-H9f-plate.png` (the empty floor
   view; if it is not clean enough, from S1-H9fa with her removed). Same camera, the door, its frame and handle, the
   picture, the key hooks, the switch and the floor tile lines in the SAME places (pixel-close, it is a match cut):
   bright afternoon sun across the floor, fresh cream paint (no damp patches, no stains), the picture bright, the
   old steel trunk replaced by a small wooden shoe rack or a potted plant, clean shining tiles, the door shut.
   Use `S0-hall-young` for the young-era look.
2. **Left edge for the hook:** r2 padded the H9f frames with a mirrored strip (bad: a mirrored door handle shows).
   Instead: outpaint `S1-H9fa` about 80 px (at 941 wide) to the LEFT once (door frame, wall and floor continue
   naturally), and give fb and fc the SAME new strip (it lies entirely left of the old edge, the hand never enters it).
   Do the same 80 px outpaint for `S2-00-plate` so the two still register. Save as new ids `S1-H9fa-w`, `S1-H9fb-w`,
   `S1-H9fc-w`, `S2-00-plate-w` (941+80 wide; the builder crops 9:16 from them).
3. `S2-00a` (on S2-00-plate-w, in-place edit, room pixel-identical): young Mummy (`S0-mummy30` exactly: face,
   clutcher bun, blue flowered nightie, dupatta) hurrying from picture RIGHT toward the door at the left, seen from
   this low floor camera, three-quarter from behind / side, mid-stride, wiping her hands on her dupatta, her face
   turned enough to read a half laugh. Her figure about 55 to 60 % of the frame height, head to feet in frame,
   placed in the middle third (not at the right edge).
4. `S2-00b` (same plate): she has reached the door, hand on the handle/bolt, head half turned back toward camera,
   laughing, figure about 60 %.
Nothing important in the bottom 20 % or the right 13 %. Put all into Studio as needs_approval.

## Part B: build r3
From `build_short_r2.py`, `build_s2_r2.py` and their mixes (copies, new names):
- Hook r3 = r2 but H9f uses the `-w` frames (no mirror pad); fingertips at least 40 px inside every frame.
- Transition: the push toward the door + warm-white bloom from the light under the door as r2, but it opens on the
  SAME framing in the young era: `S2-00-plate` (registered exactly with the H9f framing at that moment of the push,
  same crop). Hold the empty bright floor about 0.4 s while the bright bell rings (first ding on its first clear
  frame), then `S2-00a` (she hurries in, ~0.8 s), hard cut on a step to `S2-00b` (at the door, ~0.7 s, the bolt sound
  on her hand), then hard cut to S2-02a as r2. Camera keeps a slow drift toward the door, eased, never stopping.
- Scene 2 otherwise unchanged from r2 (keep its total about 7.5 s; trim the 02a hold if needed).
- Output `video/s2/hook-plus-s2-r3.mp4` (+ `hook/hook-short-r3.mp4`, `s2/scene2-r3.mp4`).
Self-check: no black or frozen frames, the match frames register (no jump of the door between old and young), bell
stop on S2-03b, loudness as r2. Max 6 lines in `video/s2/NOTES.md` ("r3"). Reply in the pane: path + length.
