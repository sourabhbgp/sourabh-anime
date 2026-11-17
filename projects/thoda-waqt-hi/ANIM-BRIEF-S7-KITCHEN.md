# Brief: Scene 7 kitchen: a NEW SEQUENCE from scratch, then the reach > tap > bite with the video model on H100
# (worker "kitchen67", Opus). Never call the advisor. Do not commit. THIS REPLACES the earlier version of this brief.

Sourabh (2026-11-17 19:50): "In the kitchen, when both are together, create a new sequence altogether, and do not use
the wrong reference: many frames are off." His notes: `anim/S6-S7/NOTES-SOURABH-v2.md` items 2-7. What is off in the
current S7 frames (S7-01a/b, S7-02a/b, S7-03a): Mother's head bent sideways (S7-01b, S7-02), her left hand vanishing,
his hand swapping (reaches with one, bites with the other), both eyes closed in S7-03a.
DO NOT use any current S7-* frame as a reference. Use ONLY the approved refs: Characters and places in Studio
(`board/`, the Step 1 refs: the lead in his denim jacket/navy tee/black shorts, Mother in the yellow blouse + sage saree
with the braid, the home's kitchen place ref), `refs/style-reel8`, `refs/reel8-home`, `brand/characters/lead/`.
The kitchen SET (layout, stove right of him, window, shelves, fridge right, door left) stays as the approved place.

Read: skills reel-direction, reel-art, reel-expression, continuity-check, studio; memories sequence-sheet-first,
describe-frame-before-drawing, eyes-open-laughing, body-turns-with-head, hand-thumb-side-rule, face-size-benchmark,
fixed-set-move-camera. Audio is APPROVED and fixed: `audio/S6-S7/timing.json` (S7 lines: "Dho liye!" 9.4-10.37,
reach 10.4, "Chal hat!" 11.0-11.99 (sarcastic-fond, smiling), bite 11.7, his laugh 12.3, her laugh 12.75-15.05,
then the wide and the pull-back to the house, end 20.99). Picture must fit these times.

## The beats (same story, drawn right)
1. Wide: he sits on the counter by the stove, palms up: "Dho liye!" (washed my hands). She stirs, looks at him.
2. He reaches with his RIGHT hand (Indians eat with the right) and pinches a potato from the kadhai; her ladle taps his
   wrist: "Chal hat!" smiling, teasing.
3. The SAME right hand brings the potato to his mouth; he grins, bursts laughing.
4. Closer two-shot: both laughing openly, mouths wide, EYES OPEN, heads UPRIGHT (no sideways bend on her).
5. She rests her head on his shoulder (a gentle lean, head stays natural, not bent), both happy, eyes open.
6. Wide hold of the two, then the existing pull-back outside (S7-03x stays unless its eyes are closed).
Rules on every frame: Mother's head upright and natural, her left hand always visible where it was, one hand for him
from reach to bite, five fingers, thumbs on the right side, eyes open, ~half-frame framing, same clothes.

## Step 1: sequence sheet (STOP for his yes)
Write each frame in one line (shot, camera, who does what, hands, faces) in `anim/S6-S7/kitchen/SEQUENCE.md`, then draw
ONE 6-panel sequence image (9:16 panels) with `scripts/codex_image.py` from the approved refs. Put it on Studio or
`anim/S6-S7/kitchen/keys.html` (:8771). Write `kitchen/KEYS-READY.md`, report "sequence ready" in one line, STOP.

## Step 2 (after his yes): full frames, one per panel, full quality 1080x1920 from the refs + the approved panel. His
approve/reject per frame. Then STOP again.

## Step 3 (after his yes): motion. Video model AniSora V3.2 on **H100** only (never A100 or slower), parallel
containers, 2 seeds, clips saved as they finish: beat 2 > 3 (reach, tap, bite) and the lean (beat 4 > 5) if the frames
allow it without touching faces. Faces NEVER from the model (from the approved frames; her "Chal hat" mouth and the
laughs as v2's charts). Composite, frame-by-frame check, `compare-kitchen.mp4` (v2 vs new), `moves/kitchen/REPORT.md`.
Do NOT render the full scene or the film. Budget $6 Modal. Report in 4 lines at each STOP.
