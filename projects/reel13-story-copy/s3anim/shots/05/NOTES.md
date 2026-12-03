# 05 he takes the tiffin (17.25-19.05, retimed scene), Agent B
Built by `work-b/tools/s05.py build`. Eyes DRY in every drawing (Sourabh: tears only in 04).
- Hands: the shot is 1.8 s and the cloth sound is at 17.3, so it opens on his hands at the bundle's sides (mid12,
  inside the dissolve), grips 17.317 (grip2, her palms still under the bundle holding it out), her palms drop half way
  17.6 (drop), the plate 05a 17.7 = the weight is in his hands (her palms just below, as in the plate). The rise from
  his waist (start2, midA2 in `work-b/out05`) is drawn but no longer has time.
- The bundle is the PLATE's pixels in every drawing (no boil): Codex hands come in only where they changed; on the
  bundle only the two bands where his plate hands lie take start2's cloth (all in-betweens are edits OF start2, so
  that cloth is the same in all of them). His body, head and her arm above stay the plate (assert max diff 1).
- Blink as he grips: half 17.367, closed 17.433, half 17.5, open (with the in-breath) 17.627.
- "Thank you, Mummy." (old chart + take shift -12.173 s, anchor 17.737): in-breath slight -.11, aa .223 (Tha),
  slight .34, o .39 (you), slight .49, closed .557 (M), slight .623, closed .723 (mm), ee .957 (my), slight 1.157,
  closed 1.223.
- Weak: the bundle dip on the weight is not drawn (the bundle stays locked to the plate; the weight reads as her palms
  dropping away). grip2 -> plate: his gripping hands change a little (Codex grip vs the plate's), at the weight beat.
  9 drawings, 15 entries.

## Fix round 1 (2026-12-02, Part BOY; QA HALF1-V1 VISUAL #4 #7, TECH #9)
- No blink at the start: eyes open from the first frame (the half-lid read as a smug side glance). Hands unchanged.
- "Thank you, Mummy." re-charted from the stem (20 ms bands): in-breath slight 17.667, Tha aa 17.867, nk slight 18.033,
  you o2 18.167, M closed 18.367, u aa 18.467, mm closed 18.533, my ee2 18.633, tail slight 18.8, closed 18.867.
- New bigger mouths for phone size: o2 (round 'you') and ee2 (open 'ee'), Codex crop edits `work-b/fix1/m05-*.png`,
  pasted by `s05face.py` on the locked head. Build: `work-b/tools/s05.py build`.
