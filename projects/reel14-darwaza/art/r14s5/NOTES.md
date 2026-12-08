# r14 scene 5 at 55b > 62 (ART-R14-S5-AGE-BRIEF.md), 2026-12-08

Codex jobs `jobs-1..6.json` (prompts in `prompts.py`), registration `reg.py`, mouth / limb pastes `../r14/paste.py`,
S5-06-62 composite `comp62.py`. Finals in `board/frames/` and `video/r14/art/` (941x1672). Rejected tries `rejected/`.

- Whole new drawings (no old face pasted): S5-01 (refs: S0-mummy55b + the old frame with her head, hand and phone
  greyed out, `refs/S5-01-guide.png`), S5-06 (same, `refs/S5-06-blank.png`), S5-05 (braid and thick bangle greyed out).
- S5-04 is the S5-01 camera (konte): S5-04b = a 55b whole-frame expression edit of the new S5-01; 04a / half / laugh are
  mouth-only pastes on 04b (box y640-800 x320-468; laugh y530-800 x230-468), 0 px changed outside; ECC <= 0.6 px.
  04c = hand, arm and eyes pasted on 04b (room locked, 0.68 px).
- S5-01-open: mouth-only paste on S5-01 (0.23 px).
- S5-06-62: the 62 edit of S5-06 pasted inside a person mask (`masks`: her head, body, saree, hands); chair, stool,
  tumbler, photo and room are S5-06's own pixels (ECC 0.0 px outside the mask, chair 0.5 px).
- S5-05: phone screen in the same place as before (r9 `screenmask` box should still find it; check on build).
- Build ids: S5-04 mouths were 04a (open) / 04b (closed); now also S5-04-half (lip state 1) and S5-04-laugh.
  S5-01 now has S5-01-open (the old build holds S5-01 still).
