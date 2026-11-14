# Brief: smoother lip sync on her kitchen call (Sonnet)
Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md` (safe rebuild order,
patch steps: phones, motion, rewind), `copy/video/LIPFLAP.md`, `copy/render/LIPSYNC-NOTES.md`.
Sourabh: the first 2 seconds of the film (hook-c shot a, s5k-call, her call to him) "lip sync can be made smoother".
The same s5k-call panel + mouth set is used in b-s5. Make it smooth:
1. Expand the s5k-call mouth set from 4 to 6-8 shapes (closed, slightly parted, small open, medium open, wide open, an
   "oo" round, an "ee" wide, plus mouth0 = the art's own closed smile), made from the CURRENT approved face
   (`copy/new/w/s5k-call.png`) with `python3 scripts/codex_image.py` (at most 2 jobs), same lips, skin, line weight,
   expression (warm calling smile); check each at 200% on the face (no seam).
2. Drive the shapes from the voice: per-frame loudness + rough vowel class from `copy/audio/copy-audio.wav` over her
   line (or the voice stem if available), pick the shape per frame, never jump more than 2 steps between frames,
   2-frame soft crossfade between shapes (same plate, so no ghosting), closed in gaps.
3. Apply in hook-c and b-s5 (same mapping), rebuild + render both with `zsh copy/tools/render.sh <sid>` in the safe
   order (after a b-s5 render rebuild b-frame0-comp before hook-c, then run rewind patch on hook-c), check frame by
   frame. Do NOT join. Reply with 4 lines. Do not use the advisor tool.
