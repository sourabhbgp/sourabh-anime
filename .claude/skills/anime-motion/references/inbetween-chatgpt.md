# ChatGPT in-betweens over a fixed plate (the method in the film)

Used for the look-back turn (opening v8, `art/graded3/S1-02n-turn/`). Full method and checks:
`projects/youtube-01-intro/final/art/wip/inbetween-gpt/NOTES.md`; builder `final/tools/turnC_build.py`
(runs under `~/Desktop/blender-experiments/.venv/bin/python`, needs cv2).

1. Send ChatGPT our start key, end key and (for big moves) a middle key; ask for ~8 in-betweens in ONE image.
   Two keys only gave a jump; the middle key fixed it.
2. Crop panels, Real-ESRGAN x4 anime upscale.
3. Register each panel to our key on the ROOM only (hero masked), ECC affine.
4. Fit the hero scale between the anchors, matte the hero, grade to the keys (one colour matrix).
5. Composite every drawing over ONE fixed plate: background diff 0 frame to frame.
6. Speed: the turn's 8 drawings in 0.5 s (holds alternating 1 and 2 frames at 24 fps). Sourabh: "this is better".

Walk-in attempt (S1-02d, opening v9) was REMOVED: ChatGPT drew huge strides and a running back-kick, the planted
foot slid, and the matte left smudges. For walks toward camera, ask for small steps and check foot contact per
panel before assembling. PLAY.txt holds: "hold", "N frames", "x N" (x N on the last drawing extends the cut).
