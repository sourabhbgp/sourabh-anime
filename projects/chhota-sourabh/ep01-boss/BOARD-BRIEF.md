# Storyboard brief: ep 01 "Ghar Ka Naya Boss", 19 frames (2026-11-27)

Do not call the advisor. You are the art agent. Draw the episode's storyboard as FINAL-COLOUR 9:16 frames, one per
shot, into a Studio board, for Sourabh to approve. Everything below is approved by him; follow it exactly.

## Read first
- `projects/chhota-sourabh/ep01-boss/SCRIPT-SOURABH.md`: HIS shot table (19 shots: camera, composition, action) and
  his visual direction. Draw his shots, do not restage them.
- `projects/chhota-sourabh/ep01-boss/audio/timing-A.json` `shots` (final timing) and `script-roman.txt` (lines).
- Skills (load): `studio` and `studio/CONTRACT.md`, `reel-art`, `reel-expression`, `continuity-check`, `hand-action`
  (for shot 19 and shot 01). Memory rules that matter: close-ups are the same set seen closer; hands checked at full
  size; faces match the line's emotion; no text in frames.

## Approved references (attach the right ones to every job)
- Boy: `brand/characters/chhota-sourabh/master.png`, `turnaround.png`, `expressions.png` (his 8 episode poses).
  His RIGHT eye GOLD = on the LEFT of the picture when he faces us; a profile facing right shows his BROWN eye.
- Mummy: `brand/characters/chhota-sourabh/mummy.png` (about 30, blue flowered cotton nightie, cream stole, clutcher bun,
  mangalsutra, bindi). Same outfit day and night.
- Papa: `brand/characters/chhota-sourabh/papa.png` (hand, sleeve, watch on LEFT wrist; face never shown).
- Places (`projects/chhota-sourabh/character/frames/`): `PL-door.png` (shot 01), `PL-living.png` (toward the sofa),
  `PL-chair.png` (reverse: Papa's big carved chair), `PL-corridor.png` (night, from the bedroom doorway),
  `PL-bedroom.png` (night, the doorway from the corridor). Camera at the boy's eye height unless the shot says otherwise.
- Shot 01 is DONE and approved: copy `projects/chhota-sourabh/character/frames/PAPA-shot01.png` to the board as S1-01.

## Board
- Board = `projects/chhota-sourabh/ep01-boss/board`. Write its `konte.json`: a refs cut `S0-REF` (copy the approved
  refs into `board/frames/S0-*.png`: boy, Mummy, Papa, the five places) and one cut per shot, ids `S1-01` to `S1-19`,
  each with `secs` from timing-A.json, the line (romanized) and his action as the cut text, `"img": "frames/S1-NN.png"`.
- Draw with `scripts/codex_image.py --board ... --force` (`--force` is on Sourabh's word: he approved every ref in chat;
  Studio failed to record those clicks). Parallel up to 6. Then `node studio/cli.mjs open projects/chhota-sourabh/ep01-boss/board`.
- Continuity you decide and write down once: the sunglasses (on from shot 03 through the day scene, or pushed up on his
  head after he slides off the chair: pick one and keep it), the biscuit plate and phone positions, which side of the
  sofa Mummy sits on, day light vs night light.
- Shot 19: hands only, his tiny hand curling around TWO of Mummy's fingers, natural contact, five fingers each, no
  extra fingers, warm lamp light; frame only hands. Use the hand-action skill's method.
- Inserts (feet, finger, phone, biscuit): draw them as close views of the same set and light, not new rooms.

## Check before you report
Every frame at full size: the gold eye side, five fingers, the outfits, the right place and light, no text. Fix what
fails (up to 2 tries per frame), then stop and list honestly what is still weak.

## Output
The board with 19 frames + refs, and `projects/chhota-sourabh/ep01-boss/board/BOARD-NOTES.md` (each shot: what it shows,
continuity calls, known weak points). Time box about 90 minutes. Reply with one line when done.
