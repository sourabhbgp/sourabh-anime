# Scene 3 frames: report (2026-12-02)

Page: `scene3.html` (reference left, ours right, approved lines). Pair sheets: `art/s3/pairs/S3-0x.jpg`.
Jobs: `art/s3/build_jobs.py` writes `jobs-copy-s3.json` (base frames), `-b` (05a, 06a, first 03b/04b), `-fix1` to `-fix3`.
Codex use: 18 calls; the weekly limit reads 0.0% after them (7% before this run, so it has reset).

## Frames drawn (all 10)
S3-01a, S3-01b, S3-02a, S3-03a, S3-03b, S3-04a, S3-04b, S3-05a, S3-06a, S3-07a in `board/frames/`.
The b frames of each shot (01b, 03b, 04b) are registered on their a frame: only the changed box (the door and boy, or
the face features) comes from the edit, every other pixel is the a frame's (`art/s3/register_b.py`).

## Redraws and why
- S3-01a: first draw had the door in the same back wall as the window (that clashes with S3-07a, which looks through the
  door at that wall), the flame only medium and her eyes on the tawa. Edit: door moved to the left side wall, flame high,
  paratha darkening, eyes lowered to the counter edge.
- S3-01b: the small boy in the doorway had a faint smile; second edit gives him a flat, quiet mouth.
- S3-02a: burn mark was drawn on her LEFT wrist (the hand under the tiffin); removed. Her right wrist is hidden in this shot.
- S3-03b, S3-04b: the first edits attached the reference too and Codex redrew the whole frame (head and framing moved).
  Redone as in-place edits of the a frame only, then registered.
- S3-05a: he looked at the camera, not at her; the burn mark was on her left wrist; then only one of his hands held the
  tiffin. Two edits: eyes up at her, mark removed, both his hands on the sides, her two hands under it, letting go.
- S3-06a: her cloudy eyes looked straight at his face; edit aims them past him, over his head.

## Checked frame by frame (full size)
Who is in frame, eye-lines (Maa never meets his eyes; he looks up at her in 04, 05, 06), hands (four hands in 05a; her
RIGHT hand with the burn mark on his LEFT cheek in 06a), gold eye on the picture left (01b, 04a/b, 05a; his far side in
06a's profile), Maa's cloudy eyes visible in every face shot, no boy smiles except 04b, nothing shiny, the same bulb,
window, shelf and curtains in every shot, the gamchha knot the same in 02a, 05a, 06a, no text or watermark.

## Round 4 (the three weak items, fixed in place)
Each edit (`art/s3/edits/`, jobs `jobs-copy-s3-fix4.json`) was pasted back only inside its box (`apply_fix4.py`);
a and b of shots 03 and 04 share the same stove box and differ only inside the face box (checked: diff 0 elsewhere).
- Pan: 02a to 06a now have the same flat iron tawa with the long handle on the left burner as 01a and 07a, low blue flame.
- S3-03b: lowered eyes are cloudy milky white, no pupil spot, as blind as 03a.
- 05a, 06a: matte faded navy cotton school shorts (pleated, worn patches, no denim seams); width unchanged. In 05a the hem
  shows above the counter; 06a is cropped above the hem.

## Still weak (your call)
- 06a and 05a are a little wider than the reference (waist-up vs chest-up), to keep the room visible.

## Tears in the boy's eyes (S3-TEARS-BRIEF, 2026-12-02)
Reference 73 to 92 s, every 0.5 s: dry until 74.0; at 74.5 a thin wet line appears on both lower lids; by 76 it is a
clear pool on the lid rim over the bottom of the iris, catching the bulb; he shuts his eyes at 77 (the swallow); from
77.5 through the forced smile and "It's okay / It was good / Really" (to 81.5) the pool stays full and glossy, never
spills, nothing on the cheeks. 84 to 85.5 (taking the tiffin): a thinner wet line looking up at her. 86 to 91
(profile, her hand on his cheek): barely visible wetness, eyes close at 90.
Ours (jobs `jobs_tears.py`, paste `apply_tears.py`, untouched bases in `edits/pre-tears/`): S3-04a and S3-04b share one
eye edit (04-tears-v2: pools on both lower lid rims over the iris bottom, extra sparkle; the old bead under each eye
became part of the rim), so the a to b dissolve does not jump. S3-05a and S3-06a: the full-frame edits did not read at
phone size (small eyes), so a square face crop was edited (r2v2) and registered back (offset 0, scale 1). Every frame
changes only inside its eye box plus a 5 px feather; gold eye stays picture-left; no tear spills (the reference has none).
Codex: 10 calls, weekly limit 2.0%.
Possible later: the reference fills over 1.5 s, so 04a could dissolve from its pre-tears eyes to the wet eyes in the animation step.
