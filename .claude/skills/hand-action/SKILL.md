---
name: hand-action
description: Use when a shot needs a hand or arm action with contact between characters or with props (reach into a pot, pinch food, a ladle tap on a wrist, eating, handing over, touching a shoulder) in an anime reel or film, or when such a move shakes, vibrates, bends the set, swaps hands, loses lip sync or the shoulder jumps. The method approved on Thoda Waqt S7 kitchen (2026-11-18) after seven failed approaches.
---

# Hand action between characters (the kitchen method)

Approved by Sourabh on Thoda Waqt Scene 7 (son on the counter steals a potato, Mother's ladle taps his wrist, he bites).
Worked example, every script and note: `projects/thoda-waqt-hi/anim/S6-S7/kitchen/` (`frames/`, `gif/`, `gif2/`,
`shoulder2/`, `PHYSICS-BLOCK.md`, `SEQUENCE.md`) and his notes `anim/S6-S7/NOTES-SOURABH-v2.md` items 2-30.

## What failed (do not repeat)
| Tried | Why it failed |
|---|---|
| Old board frames patched one by one | head tilt, hand swap, vanishing hands were baked into the frames |
| Close-ups drawn from the WIDE place ref | utensils tiny, room stretched (memory closeup-same-set-scale) |
| Video model (AniSora) on a crop with both heads + face pastes + room swap | misaligned, faces off |
| Video model, full frame / Scene 3 method | lip sync off, picture vibrates; the model also changed the action (she offered the food) |
| Drawn in-betweens, each a full image | counter bends, room shakes: every drawing brings its own set |
| One 6-panel grid | soft, still drifted |
| Locking the room with one big mask | the background inside the mask still moved |
Root cause of all: each drawing carried its own body, room and shoulder. The fix: ONE plate, only the limb changes.

## The method (in order)
1. **Keys first, drawn fresh** from the approved character + place refs, never from old frames. Paste a physics block
   into every prompt (`PHYSICS-BLOCK.md`: one set, hands flat ON surfaces, who holds what, one prop of each, true scale,
   eyes open, nothing through anything). Self-check every hand, prop and eye at full size before showing.
   A closer shot = a crop of its approved wide as the first ref.
2. **Motion guide (GIF approach):** one `scripts/codex_image.py` job from the start key: a 4x4 sprite sheet, 16 frames of
   the locked camera doing the action. Pick the clean cells (8-12).
3. **Each drawing = a Codex IN-PLACE edit of the sharp start key** ("change ONLY his right arm/hand and her ladle arm,
   pose as image 2", image 2 = the guide cell). Fresh job per drawing; drop any whose hand doubles back.
4. **Composite with TIGHT per-drawing limb mattes** (difference inside the arm zone, faces excluded). Everything else
   = the key's pixels (prove: diff 0 outside the mattes). Where the arm left, use a cleaned plate of the room.
5. **Lip sync:** chart each vowel onset on the character's own voice stem (open on vowels, closed on consonants and
   silence, 0-1 frame lead). Paint only the mouth strokes on the key's own face (inpaint the old mouth with the face's
   skin, keep jaw/cheek line, 1 px edge); each character's mouth in her/his own lip style. Zoom check at 4x.
6. **One shared shoulder:** measure the shoulder per drawing; redraw any that bob or lean as in-place edits of the ONE
   drawing with the steady shoulder, changing only forearm + hand. Same frame numbers (drop-in, no retiming).
7. **Timing:** held drawings on twos/threes, contacts on the sounds; never retime an approved move.
8. Show a side-by-side (old | new) with sound; he approves.

## Touches between two people facing each other (reel 13, 2026-12-02)
- Use the MIRRORED hand: her LEFT hand on his visible RIGHT cheek. The near arm crossing the body to the far side reads
  twisted and staged (Sourabh rejected it three times). Name the hand from the toucher's side in every brief.
- A gentle touch: elbow bent, arm relaxed, she stands close; palm flat on the cheek, fingers toward the ear, thumb on
  the cheekbone; never a grip under the jaw or chin, never a stiff straight arm.
- After a second rejection, redraw the frame from the reference instead of patching the plate (approved option:
  `projects/reel13-story-copy/art/s3/touch/opt-b.png`, brief `TOUCH-REDO-BRIEF.md`). Memory facing-touch-mirror-hand.

Video model: only for walks (memory no-video-models). Never faces from any model. Related memories:
kitchen-hand-action-method, gif-approach, closeup-same-set-scale, head-locked-features-only, eyes-open-laughing.
