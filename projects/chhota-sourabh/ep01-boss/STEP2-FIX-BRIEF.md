# Step 2 fix brief (from QA round 1 on step2-v1), 2026-11-27

Do not call the advisor. Read `reviews/qa-tech-step2-v1.md` and `reviews/qa-visual-step2-v1.md` (evidence frames in
`reviews/qa-tech-step2-v1/`), `STEP2-BRIEF.md` (the method and output contract), and each shot's `NOTES.md`.
Fix ONLY your shots below, in `step2/shots/<id>/` (keep file names where possible; update `seq.json`, times rounded to
whole frames at 30 fps, every drawing held at least 2 frames). The orchestrator already fixed the build's one-frame bug
and shifts shot 05 by +0.25 s to its measured sound: do not re-time 05 for that.
THE RULE most fixes come from: a drawing may change ONLY the moving part; paste it onto the plate so everything else
(hair outline, clothes print, room) is the plate's own pixels. A head turn or tilt is never one hard swap of a new head:
do it inside a blink or with an in-between. One mouth set per shot at one scale. Check every drawing at full size and
diff it against its neighbour before writing it into seq.json.

- **Day agent:** 01 (blink moved to 0.35-0.55 on "beta"; the hand-lift drawing keeps the plate's hair outside the hand),
  03 (chin-up face and glasses pasted inside the plate's hair outline; chin-slight and chin-aa redrawn at the pre-chin
  mouth set's size and shape; the feet-up kick redrawn as both feet tipping up from the heels, toes up, soles flat to
  camera, five toes in the right place, or drop the kick), 05 (slide drawings s03 to s11 redrawn from the 05 plate's
  head: same face design, size within 10 %, soft face, small "oof" o mouth, no teeth; paste only the boy so the radio,
  slats and crest never change), 06 (his head tilt via an in-between or a blink, no jump; Mummy's eyes clearly lifted to
  him 8.70-9.20, then down to the phone), 11 (open on a closed mouth from the shot's own mouth set, not the plate's own
  open mouth; her hand visibly pulls back on "biscuit"), 12 (the snort changes the face only; hair, dupatta, dress
  print stay plate pixels; eyes open).
- **Night agent:** 13 (one clear forward lean of the shadow with 2 in-betweens each way and a 0.4 s hold), 16 (Mummy's
  arrival: 4 poses over about 0.5 s on twos, one face drawing carried through, the nightie print from the plate, no
  flicker), 17 (her "o" mouth patches change ONLY the mouth, eyes and brows stay her smiling ones; her head tilt inside
  a blink or with an in-between), 18 (the k-mid drawing reads as a wave: redraw with the palm toward his head, fingers
  curled, elbow low), 19 (his hand enters from the edge at about 43.10, in-betweens on twos, the grip done by about
  44.00, then held about 0.8 s before the fade).
Reply with one line when done.
