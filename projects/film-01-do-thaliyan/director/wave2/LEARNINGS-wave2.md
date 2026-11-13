# Wave 2 learnings (2026-11-13 16:06 to 2026-11-14 01:00)

## Numbers (same measuring script for both waves)
| | Wave 1 (night, 22 cuts) | Wave 2 (morning, 14 cuts) |
|---|---|---|
| Tokens (units) | 54.9 | 52.8 (Opus 31.9, Fable 18.6, Sonnet 2.0) |
| Per cut | 2.5 | 3.8 (includes method discovery: S1-29 6 rounds, walk 6 versions, Modal arm, research) |
| Codex images | 196 for the cuts | 117 (8.4 per cut vs 8.9) |
| Result | 7.5 to 8 | Sourabh: door, birds, pump, faces, lip sync good; walks off (half cycle), S1-39 off |

## What worked
1. **Whole drawings of the moving part, swapped**: GIF approach headless (4x4 sprite-sheet guide from codex_image.py,
   no Chrome, then whole-region in-place edits through one fixed mask). Door, pump, sparrow pose sheets, the wave 1
   hand all approved.
2. **Cut cards + a text-only card check before any image**: 24 fails (10 would have been redraws) caught for free.
3. **Focus rule**: the action the eye goes to must read right; small errors elsewhere may pass.
4. **Model split**: Sonnet for code-only fixes (1 to 3 min each), Opus for builds, Fable only for checks and pilots.
5. **Fresh small sessions per job, closed when done**; one shared library + gate.
6. **A deadline**: "do it in 30 minutes" forced parallel assembly, placeholders, deferred fix rounds, no extra QA:
   done in about 30 minutes against my 1.5 to 2 hour estimate, with one real issue (S1-39).

## What failed, and the rule now
1. **Cutout** (rigid body + pasted legs/heads, or one drawing gliding) for any body action: vibrates or reads as
   paper. Never for walks.
2. **Walks are half a cycle**: the right leg never comes to the front. Rule: L, R, L, R at every contact, labelled in
   the guide, checked before render.
3. **Speed and age**: old Amma opens a door slowly (1.8 s); write the character's pace on the card.
4. **Disconnected parts**: a hand not visibly joined to its arm fails, even if physically possible; arms real length
   from their own shoulder (S1-03 note).
5. **The checker passed things Sourabh saw at once** (stray hand, door opening by itself, alarm face): checkers judge
   the focus first, as a viewer.
6. **Modal (AniSora)**: smooth, cheap ($0.24 a clip, 17 min, 0 images) but softens our detailed character and picks
   its own pace and mood. Try later on simpler characters; separate research track.
7. **Over-estimating and over-polishing**: rounds of small fixes on one cut cost hours. Default: one build, one
   check, one fix, then show Sourabh; park the rest as notes.

## Next time (pipeline v2 in short)
cards + card check -> pick method by focus (body action = GIF headless, face = FACE, camera = CAM, small animals =
pose sheets) -> build in parallel (Opus) -> one Fable check -> one Sonnet/Opus fix -> assemble with placeholders
-> Sourabh -> his notes in one batch.
