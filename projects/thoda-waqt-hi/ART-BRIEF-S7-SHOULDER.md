# Brief: OPTIONAL polish: steady his shoulder in the kitchen reach/bite (worker "shoulder", Opus). Never call the advisor. Do not commit.
Sourabh (00:11): Scenes 6+7 v5 is APPROVED (`anim/S6-S7/S6S7-v5.mp4`); the film can go out as it is. But in the kitchen
(v5 ~7.4-11.6 s; the GIF v2 move: `anim/S6-S7/kitchen/gif2/`, READY.md, build_gif2.py, chart.json, masks/, draw/)
his SHOULDER moves too much while he reaches into the kadhai and lifts the potato. Make it steadier and, if possible,
the arm motion smoother. If it is not clearly better, say so; no harm.
Root (likely): each GIF drawing brings its own shoulder/upper-arm, so the joint jumps between drawings.
Try (pick what works, measure it):
- Lock his torso + shoulder to P1 (or to one drawing) and move ONLY the arm from a fixed shoulder pivot: per drawing,
  cut the arm (upper arm + forearm + hand) from the drawing, align it so its shoulder joint sits on the fixed pivot,
  and composite over the locked torso, soft seam inside the sleeve; or warp-free shifts only (no part warps: memory
  no-part-warps forbids rotating/skewing part of a still; check that memory, a rigid shift/rotation of the WHOLE arm
  layer about the joint is the method to test, and stop if it reads as a cutout).
- Smoother: add 1-2 drawn in-betweens where the arm jumps most (Codex in-place edit of the locked plate, only the arm),
  or retime the holds so steps are even (on twos/threes), contacts still on the sounds (reach, tap, bite).
- Track the shoulder point per frame before/after and plot it (pixels of movement); target: the shoulder moves only as
  much as a real lean needs, smoothly, no jitter.
No Modal. Keep: room = P1 (diff 0), faces + lip sync from gif2 (FACES-FIXED.md), her ladle, timing, audio.
Deliver a SIDE-BY-SIDE `anim/S6-S7/kitchen/shoulder/compare-shoulder.mp4` (v5 | steadier) with sound, + phone size, the
shoulder plot, and a drop-in (frames + hook) that the builder could swap in. Do NOT touch S6S7-v5 or gif2 files.
Time box 40 min. RENDER LOCK (anim/RENDER.lock) for heavy renders. Report in 2 lines.
