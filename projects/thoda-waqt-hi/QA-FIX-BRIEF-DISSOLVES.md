# Brief: fix the 6 face/body-over-body dissolves in Scenes 1-3 (worker "qafix", Opus). Never call the advisor. Do not commit.
Sourabh (21:2x) approved fixing QA blockers B1-B6 from `anim/JOIN/QA-S1-S5.md` (read their rows, proofs in
`anim/JOIN/work/qa15/`). Film times are in the S1-S5 join; map them to each scene's own clock with
`anim/JOIN/plan-s5-24.json` / `JOINS.md`.
- B1 S1 12.83-12.96 (shot 6 > 7 eye close-up): hard cut at 12.875 (f309).
- B2 S1 22.63-22.88 (06a > 06b): a hard swap as the eyes drop, or keep 06a's head and change only eyes/brows/mouth.
- B3 S1 23.92-24.08 and 24.38-24.50 (the fall): hard steps of 3-4 frames, no ghosting.
- B4 S2 55.33-55.63 (14b > 16a): hard cut on the touch (14b to f1332, 16a from f1333).
- B5 S3 74.33-74.46 (03 > 03c): hard cut at frame 1786 (eyes shut in both).
- B6 S3 86.92-87.21 (shot 8 > 9, walking > seated): hard cut on the last step (or hold the wide to the turn-to-sit).
Rules: change ONLY these transitions (a hard cut or a 2-3 frame blend, no ghost face/body in any frame); NO length
change, audio untouched (null test vs the old scene file), everything else byte-identical in picture outside +-6 frames
of each fix. Use each scene's own builder (S1 `anim/S1/` for v10, S2 `anim/S2/` for v12, S3 `anim/S3/` for v5c);
write NEW versions S1 v11, S2 v13, S3 v5d (keep the old files). Then rebuild the S1-S5 join (`anim/JOIN/join_s1_s5.py`,
24 + 30 fps) with them. Proof per fix: a before/after frame strip in `anim/JOIN/work/qafix/`. One heavy render at a
time (16 GB Mac). Report in 3 lines.
