# Darwaza Scene 1, video step 2 v1 (S1-step2-v1.mp4, HS1-step2-joined-v1.mp4)

Same 35.4 s (reel 5.50 to 40.91), same cut, joins, camera pushes and audio as the approved step 1
(`S1-slideshow-v1.mp4`, `S1-TIMING.md`): `build_step2.py` imports `build_slideshow.py` and only replaces what is drawn
inside shots S1-02 to S1-08 (H-04 and S1-01 are unchanged). The joined file = the Hook step 2 frames (rendered by
`anim/H/build_step2.py`) then this, one encode. Run everything with `../H/py`.

Prep: `s1prep.py` (registers each Codex edit on its key frame, cuts a difference matte inside the action zone),
`prep7.py` (lane shot: his mattes, walk fit, her pose layers, her eyes-open face patches), `lipsync/make_states.py`
(mouth chart). Images: `work/jobs-b1.json` (29) + `jobs-b2.json` (1), Codex, weekly quota 6% before and after.
Rule used everywhere (hand-action skill): one key plate per shot, only the moving part pasted, outside a matte every
pixel is the key's own.

## Lip sync (4 mouths per face, head locked, pasted on the plate before the push)
- Faces: `lipsync/m02a` (her, S1-02a, "Wahan ki thand..."), `b02b` (him, S1-02b, laugh + "Mummy, wahan heater
  hai..."), `m04` (her close-up, "Jao, beta..."), `b06` (him, S1-06a and b, "Bas two-three saal..."), `m07a`/`m07b`
  (her in the doorway, "Mudna nahi!...").
- Chart: `scripts/lipflap.py` on `audio/S1/stems/voice.wav` (starts at reel 5.50), gated to each line, "o" on Sau-like
  rounded vowels (hoti, Mummy, kaun, Jao, Khoob, two, jaunga, Mudna), never open more than 4 frames, closed in pauses.
  The two laughs (11.69 to 12.45, 32.71 to 33.58) pulse open-open-open-slight-slight.
- Not charted: "Haan... ekdum naap ka bana hai" (over S1-01, no face) and "Yahin rehne do..." (his back to camera).

## Hand moves and motion
- **S1-02 naap pats:** her right hand lifts and pats on both pat sounds (9.23, 10.51): lift1, lift2, lift2, lift1,
  contact on the sound (f270 to f277, f308 to f315).
- **S1-02 a to b:** a 7-frame dissolve from 11.30 is kept as a time skip (she is standing in a and kneeling at the
  suitcase in b; no in-between can do that in 0.4 s). It lands on low1 (his hand at belt height, the sweater's hem in
  the suitcase lid), then low2, then S1-02b on the lift sound (f346 to f351, 11.70).
- **S1-03 the chair:** the sweater hangs from his hand above the chair (`p03a-pre`) until the chair sound 17.78, then
  drops into the approved drape. 20.73: his hand lifts off (i1, 3 fr), then he turns away in one step to the 03b pose
  (no body blend: one clean switch). Only the sweater settles from the 03a drape to the 03b drape over 4 frames (the
  approved frames drape it differently). Her face goes hurt, softening (i1), almost smiling (i2), small smile (03b).
- **S1-04 collar fix:** hands reach the collar (e1) until the bangle clink 22.54, grip (the plate), then smooth it down
  after "beta." (em at 23.97, e2 from 24.10) and rest on his shoulder through "Meri chinta mat karna".
- **S1-05 feet:** his hands slide the last few cm onto her feet (back until 27.37), her hand comes down (high, then
  mid from 27.83) and lands on his head on the clink 27.97.
- **S1-06:** her hand slips off his head: 06a to 29.65, g1 (lifting off, hair springing back, 4 fr), g2b (beside his
  head at the edge, 4 fr), 06b from 29.93. g2 (first try) came back with no hand and was redrawn.
- **S1-07 the walk (GIF approach, legs below the crop):** W1 (left leg forward), W2 (passing), W3 (right leg forward),
  edits of 07a, each fitted to the 07a figure by ORB on head and upper body (`walk/fit.json`), cycled W1 W2 W3 W2 on
  6s from 32.62, moved along the path 07a to 07b (scale 1.00 to 1.05, head centre 367,990 to 592,972, eased; the end was set on the R1 head after QA) while
  the wheels roll. 34.25: R1 (hand leaves the strap), R2 (past the shoulder), 07b, then a wave (07b and R3 on 5s) to
  35.5, then he holds. 36.60 to 37.00 his layer fades out (he has gone to the taxi; a time skip, as in step 1).
  Her: 07a pose, Mab (arm higher) at 34.25, 07b, Mbc (arm coming down, smile closing) at 36.60, 07c from 36.80.
  Plate under them = 07c (the lane without him), so nothing of the lane moves.
- **Eyes open on her laugh (Sourabh's rule):** her face in 07a, Mab and 07b is the eyes-open face sheet
  (`m07a`/`m07b` face0..3, eyes and mouth patch, aligned on hair and outline). No shake: same head, patch only.
- **S1-08 the door:** S1-08b's door with S1-08a's lit gap: the gap closes from right of a moving edge over 10 frames,
  faster at the end, shut on 39.61; the light wedge on the floor fades with it.
- Blinks: none added (no change point that needed one). No camera shake anywhere.

## Known and accepted
- S1-02 a to b and S1-07 b to c keep their step 1 dissolves: both are time skips, not moves.
- S1-03: the sweater's 4-frame settle is a cloth dissolve (the two approved frames drape it differently).
- S1-02b (approved frame): a folded yellow garment stays under her hands in the suitcase while he holds the sweater.
- The walk drawings are up to 5% to 8% upscaled near the end of the path (slightly softer than 07b for those frames).
- 34.23 (f1027): the walk hands over to R1 with a head turn to the front as the arm starts to lift, and her arm
  rises the same frame: the largest single change in the shot, read as one action.
- Her laugh face in 07b (from 34.37) looks a little more to the front than in 07a: changes on her arm-raise.
