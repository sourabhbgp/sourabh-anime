# Brief: find the RIGHT method for the S7 kitchen action (worker "fable7", Fable 5.2). Never call the advisor.
# Read and think first; you may run SMALL pilots (a few frames, one H100 clip under $2) to prove a method. Do not commit.

Sourabh is out of patience with this one shot and asked for YOUR approach (Fable 5.2), "completely different", maybe
the video model used in a different way. Find what will actually work, prove it on a pilot, then write the plan.

## The shot
Anime reel, 9:16, 1080x1920. Kitchen evening. The son (denim jacket, navy tee, black shorts) sits ON the counter top
beside a two-burner stove (kadhai with potatoes + a saucepan); Mother (yellow blouse, sage saree, braid) stands on the
floor right of the stove, stirring. ~9.0-12.6 s of Scene 6+7: P1 hold through his line "Dho liye!" (9.4-10.37), his
RIGHT hand reaches into the kadhai and pinches a potato (10.4), her ladle taps the back of his right wrist (~10.9),
she says "Chal hat!" (11.0-11.99, teasing, smiling), the same right hand lifts the potato to his mouth (bite 11.7),
then his laugh. Approved keys (final, he likes them): `anim/S6-S7/kitchen/frames/P1.png`, `P2.png`, `P3.png`
(+ `P4-P6` for after). Audio approved: `audio/S6-S7/` (timing.json / timing-v4.json; mix END_V=E1).

## What failed (read the notes + look at the outputs; each has a REPORT or READY file)
1. v2: separate board drawings (S7-01a/b): her head tilted, hand swaps, hands vanish. `anim/S6-S7/S6S7-v2.mp4` 9-12.6.
2. Video model (AniSora V3.2, Wan 2.2 i2v A14B, first/last frame, H100) on a CROP incl. both heads + face pastes +
   room swap: misaligned, faces off. `anim/S6-S7/moves/kitchen/` (REPORT.md, raw/ clips: Sourabh said the RAW clips
   looked better than our composite).
3. Video model, Scene 3 handover method (registered plates, crop head-to-feet, fixed mask): "lip sync off, video
   vibrating too much". Same folder, "aligned" section.
4. Drawn in-betweens (Codex edits of each key): counter/cabinet bends, "comes out", environment shakes.
   `anim/S6-S7/kitchen/ib/` (IB-READY.md), `kitchen-ib-preview.mp4`.
5. One 6-panel grid from P1 + lock of the room/legs to P1: rejected too ("not working"). `anim/S6-S7/kitchen/grid/`,
   `kitchen-grid-preview.mp4`.
His notes on all of this: `anim/S6-S7/NOTES-SOURABH-v2.md`. What WORKED elsewhere: the S6-01 walk + gate from the
video model, raw, unmasked (`anim/S6-S7/moves/walk/`, approved); the Scene 3 chai handover (`anim/S3/handover-video/
REPORT.md`, approved). Memories: no-video-models, wave2-learnings, inbetween-method, gif-approach,
switch-approach-key-frame-sequence, closeup-same-set-scale, cut-before-redraw, head-locked-features-only,
mouths-frame-by-frame, fluid-inbetweens, video model tools: `anim/S6-S7/moves/moves_i2v.py` (Modal), `scripts/codex_image.py`.

## Questions to answer
- WHY each attempt failed at the root (not the symptom). Note P1/P2/P3 are three separately drawn images whose
  bodies/scale differ: is that the real root?
- Options to consider (or better ones): video model on the FULL frame from P1 only (first frame only, prompt the
  action, no last frame) and then cut to P3 on the bite; a key frame P2'/P3' redrawn as strict edits of P1 so all keys
  share one body and one room, then the video model or in-betweens between them; restaging the shot so the action is
  read with fewer moving parts (e.g. a closer insert of the hand + ladle tap as its own cut, faces held in the wide);
  a different video model or settings (more frames, lower motion, higher res, an anime-tuned model) on Modal H100;
  cutting the action into 2-3 shots instead of one continuous move. Lip sync: the mouths for "Dho liye!"/"Chal hat!"
  must stay in sync (held faces + mouth states worked elsewhere).
- Pilot the top idea cheaply (a few frames or one H100 clip <= $2) and look at it frame by frame.
Write `anim/S6-S7/FABLE-KITCHEN-APPROACH.md`: root cause (5 lines), your recommended method step by step, the pilot
result with file paths, the time and cost to finish, and the fallback. Report in 4 lines.
