# Brief: Scene 2: make his move onto Mother's shoulder smoother (worker "s2lean", Fable 5.2). Never call the advisor.
# Do not commit. NO Modal / no video model: images only (scripts/codex_image.py).
Sourabh (01:32): in Scene 2 (film ~0:57-0:59, S2 v14 `anim/S2/S2-slideshow-v14.mp4`; builder
`anim/S2/build_slideshow_v14.py` > v13 > v12...; plates 16a/16b/16c..., QA note S11 "her hands jump at 58.21" was fixed
with one in-between) the move where he leans his head onto Mother's shoulder should be SMOOTHER. Same timing, same
length, same audio: a frame-for-frame drop-in. DO NOT touch the shaking of his shoulders while he cries: that is
perfect (leave those frames/layers exactly as they are).
Method = the kitchen method that worked: read `.claude/skills/hand-action/SKILL.md` and the worked example
`anim/S6-S7/kitchen/shoulder2/RESULT.md`: drawings as Codex IN-PLACE edits of ONE locked plate (only the moving parts:
his head/neck/shoulder line on the way down, her hand if it moves), one shared body/room, tight per-drawing mattes,
everything else = the plate's pixels; faces from the approved plates (eyes, tears, expression exactly as now); add
in-betweens only inside the existing move window (no retiming), hold lengths even on twos/threes.
Measure the head path before/after (no jumps, steady arc). Check at 3x zoom: hair, ear, neck, her shoulder/saree, hands.
Deliver `anim/S2/lean-smooth/compare.mp4` (v14 | new, with sound, + phone + zoom), the path plot, and a drop-in
(frames + how to build S2 v15) without touching v14 files. RENDER LOCK (anim/RENDER.lock) for renders. Time box 60 min.
Report in 2 lines.
