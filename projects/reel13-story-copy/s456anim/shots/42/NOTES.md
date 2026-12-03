# 42 S4-02 top view, the lid lifts off (8.2-10.3), Agent B
Built by `work-b/tools/s42.py build`. 4 drawings, 4 entries.
- One background for all: CL = S4-02b with its lid and hand removed (Codex clean, `work-b/out42/clean.png`), used only
  under 02b's lid/hand polygon; everywhere else CL is 02b's pixels. Each drawing = CL + that drawing's lid, hands and
  sleeves (measured polygons, `POLY` in s42.py, feather 3). So the box, food, cloth and desk never change across the
  lift (below y 960 every drawing equals the plate, asserted); the last drawing is S4-02b exactly.
- a0 8.2 (S4-02a's lid and both hands: lid on the box, a crack open), i1 8.467 (lid lifted above the box and tilting,
  both hands), i2 8.633 (lid two thirds up at the top, his right hand (picture left) on its corner, his left hand
  letting go at the top right), b 8.8 (02b, held).
- Weak: a0 shows 02b's food under 02a's lid (the plates' food differs a little; this keeps the food from jumping). The
  desk light stripes behind the lid are the clean plate's, not 02a's (02a's lid and sleeves keep their own stripes).
  Three drawings over 0.6 s: an anime lift, not a smooth video move. i0 (the far edge rising) was dropped when images
  were throttled.
