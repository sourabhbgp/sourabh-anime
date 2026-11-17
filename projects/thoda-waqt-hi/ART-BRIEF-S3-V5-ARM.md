# Art brief: Scene 3 v5, Friend A's ARM on S3-07a/b/c (worker "arm", Opus). Never call the advisor. Do not commit.

Load the `reel-art`, `continuity-check` and `studio` skills; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).

Sourabh (v4, 0:25): the hand by the glass "looks a little off". Cause: Friend A (red tee, out-of-focus foreground at the
right edge, back to camera) reaches with a BARE arm that comes out of his chest: no red sleeve, no shoulder, so it reads
as a hand from nowhere. His line goes with the gesture, so it must be HIS arm (no third friend).

## The fix: the arm only, everything else pixel-locked
- Target: the arm starts at A's near shoulder IN A RED SHORT SLEEVE (the same red tee), upper arm visible, elbow bent,
  forearm along the bench to the glass; natural length; slightly out of focus like the rest of him (he is the
  foreground). The hand at the glass may stay as drawn if it joins the new arm well.
- Work: edit S3-07a with `scripts/codex_image.py` (edit mode, the plate as input, a prompt about the arm only), then
  COMPOSITE: take only the arm/sleeve region from the edit through a soft mask onto the approved plate. Assert the
  pixel diff outside the mask = 0 (his face, the bench, the glass, the background never change: the blink at 26.20
  and the face fits depend on them).
- S3-07b, 07c: A's hand differs per frame (07c it lifts off the glass). Paste the SAME sleeve + upper arm + forearm
  where it registers, and keep each frame's own hand; check the join at the wrist at full size.
- Full-size zoom on the hand and the sleeve join before writing anything (memory: hands at full size).
- If two tries do not read right, STOP and report: the fallback is a new insert (a close-up of the bench), the
  orchestrator decides.
## Output
Write the three as new versions in their Studio slots (`board/frames/S3-07a.png` etc., tmp + rename, a .json note
"arm only: red sleeve from A's shoulder"). Also save the masks to `anim/S3/work/arm-v5/` (mask png per frame) and update
the people mask for those plates in `anim/S3/layers_s3.py` ONLY if the new sleeve falls outside it (leaf shadows must not
crawl over the sleeve). Report in 3 lines, stop.
