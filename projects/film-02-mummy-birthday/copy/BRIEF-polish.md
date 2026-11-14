# Brief: polish round (Sonnet)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md` and
`copy/render/FINAL-NOTES.md` (SAFE REBUILD ORDER: patch steps incl. `new/derived/phones/patch.py` and
`new/derived/motion/patch.py`, b-frame0-comp rule) and `copy/render/LIPSYNC-NOTES.md` first.

1. **s1a-beta** (`copy/new/w/s1a-beta.png`) was redrawn: he now says "Haan haan... theek lag rahi ho" looking DOWN at
   his phone, bored. Re-measure its place/origin/earbud overlay if it moved (two-point registration vs the old art),
   remake the s1a-beta mouth set from the NEW face (mouth0 = the art's closed flat mouth; 1 to 3 small bored openings,
   no smile), place it, check at 200% frame by frame.
2. **s3h-wave** (`copy/new/w/s3h-wave.png`) was redrawn (closed white sweets box): re-measure, remake the s3h-wave mouth
   set from the new face, check.
3. **S4 over-the-shoulder phone** (`s4i-ots`, S4 shot 3): Sourabh: "text on phone screen is not aligned". The lock
   screen UI is only scaled flat, so it does not follow the tilted phone. Fit it with a true 4-corner perspective
   (CSS matrix3d / homography) to the screen's four corners in the new art, cut-out front layer keeps her thumb and
   fingers in front, rounded screen corners match, text sits inside the glass with a margin, glow consistent. Check the
   whole shot frame by frame at full size (the push moves it).
4. Rebuild + render s1, s3, s4 (and b-s7 if its memory flash uses s1a-beta/s3h-give/s3h-wave: check) with
   `zsh copy/tools/render.sh <sid>` in the safe order, then ONE join `zsh copy/tools/join_final.sh`. Check the joins,
   decode with 0 errors. Reply with a 5-line summary. Do not use the advisor tool.
