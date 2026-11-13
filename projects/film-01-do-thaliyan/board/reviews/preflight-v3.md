# Pre-flight v3: Scene 1 board (text check, no images made)

Checker pass, 2026-11-12. Read: `STAGE-SHEET.md`, `LEDGER-S1.md`, all 39 prompts (`jobs-v3-wave1.json` 20 grids,
`jobs-v3-wave2.json` 19 grids). Opened: all 8 set masters in `board/set/` and `amma-face-master.png`.
Questions are the six in `CONTINUITY-PROCESS.md` section 3. Any FAIL blocks that grid.

**Result: 28 PASS, 11 FAIL on their own lines, plus one global fail (G1) that touches 17 grids.**
All fails are question 3 or 5 (attachments and one camera rule). No prompt fails questions 1, 2, 4 or 6:
every plate, lota, steam and door state matches its ledger row, positions are named, counts and end states are fixed.

## Global findings (fix once in `build_prompts.py` or the file)

- **G1, FAIL Q5, 17 grids (every grid that attaches `amma-face-master.png`).** The face sheet is not "face, hair and
  saree only" as its ref note says. All four panels show a background: a second house close by with a LIT lamp, a
  tiled-looking roof and steps, and a door post beside her. The stage sheet forbids a house beside hers, any other lit
  window at night, and tiles. Highest risk in the six close face grids, where the background is otherwise empty.
  Fix (one of): (a) crop the sheet to the four heads and shoulders on plain grey and attach that; or (b) add to the
  AMMA block: "From the face sheet take ONLY her face, hair and saree. Its background (the lit house, the lamp, the
  roof, the post) is not this place: draw none of it." Then correct the ref note.
- **G2, FAIL Q5, 8 grids: the fixed last sentence contradicts the prompt.** Every prompt with a set picture ends "The
  set master shows this place EMPTY: use it for the house, the floor, the mats, the post and the land". In these grids
  the prompt also says there is no house, mat or door in the picture, or that the picture is a style sample only, and
  the attached lane master shows her verandah corner, the post, a mat corner and the padlocked house. Grids: FACE-Na,
  LATCH, DOG, ROOSTER, PUMP, V-FACE, ARRIVE, BULB. Fix per grid below; in the builder, print that last sentence only
  when the grid's camera shows the verandah.
- **Wave 2 attachments not checkable yet.** 18 wave 2 refs are wave 1 panels in `board/frames-ek/`, which is empty
  today. Q5 for those files is judged from the ref notes only and must be looked at again after the wave 1 post-check.
- Set masters: all 8 are empty of people, plates and lota, door open, no moon at night, tin roof, no neighbour house
  beside hers. They match the stage sheet order (door right, her mat, his mat, post left). No fail.

## Wave 1

| Grid | Cuts | Result |
|---|---|---|
| v3-DOOR-N | S1-01 | PASS (G1 applies) |
| v3-LOW-N | S1-02 | PASS (G1 applies) |
| v3-TOP-N1a | S1-03 | PASS |
| v3-P2-N1 | S1-04, S1-07 | PASS. Note W1 |
| v3-SIDE-N1 | S1-06 | PASS (G1 applies) |
| v3-BULB | S1-08 | FAIL Q5 (G2). Prompt says "No door, mat, plate or person in the picture", last sentence says use the master for the floor and mats. Fix: replace the last sentence with "Use the attached picture only for the wall, the bulb and the roof edge." |
| v3-LAP | S1-09 | FAIL Q5. The grid has no face ("No face in the picture") but attaches the face sheet, and the prompt never says what to take from it. Fix: remove `amma-face-master.png` from refs and from the ATTACHED line (the HER HANDS block already describes hands, bangles and saree). |
| v3-FACE-Na | S1-10 | FAIL Q5 (G2, G1). `night-lane.png` is attached as "only a sample of the drawing style: copy none of its content", then the last sentence says use it for the house, floor and mats. A picture the prompt asks the model to ignore must not be attached. Fix: remove `night-lane.png` and both sentences about it; attach the face sheet only, as v3-FACE-Nb does. |
| v3-POV-N | S1-11 | PASS |
| v3-DOG | S1-12 | FAIL Q5 (G2). Camera says "No house in the picture"; the attached lane master shows her verandah, the post, a mat corner and the padlocked house, and the last sentence says use it for the house and mats. Fix: replace the last sentence with "The attached picture is for the land and the night only (lane, straw stack, bamboo): do not draw the verandah, the post, the mat or any house." |
| v3-WIDE-N3a | S1-17 | PASS (G1 applies) |
| v3-LATCH | S1-20 | FAIL Q5 (G2). Same as FACE-Na: `night-lane.png` attached as style only, "copy none of its content", then told to use it for the house. It has no door in it. Fix: remove `night-lane.png` and both sentences about it (no attachment), or keep it and delete the last sentence. Do not swap in `night-wide.png`: its door is open and this grid is "never open". |
| v3-HIGH | S1-21 | PASS |
| v3-HAND-N4a | S1-23 | PASS. Note W1 |
| v3-ROOSTER | S1-27 | FAIL Q5 (G2). "No house, door, mat, plate or person in the picture" against the last sentence and the verandah corner, mat and padlocked house in `morning-lane.png`. Fix: same replacement sentence as v3-DOG, with "morning" for "night". |
| v3-PUMP | S1-28 | FAIL Q5 (G2). "Amma, her house, door, mats and plates are not in the picture" against the last sentence. Fix: replace it with "The attached picture is for the morning light, the mist and the gap only: do not draw her verandah, the post or the mat." |
| v3-FACE-LOWa | S1-30, S1-33 P1 | PASS (G1 applies) |
| v3-V-FACE | S1-37 | FAIL Q5 (G2). "Amma, her house, door, mats and plates are not in the picture" against the last sentence. Fix: replace it with "Use the attached picture only for the misty lane, the bamboo and the padlocked house behind him: do not draw her verandah, the post or the mat." |
| v3-FACE-FRONTa | S1-38 | PASS (G1 applies) |
| v3-WHEEL | S1-35 | PASS |

## Wave 2

| Grid | Cuts | Result |
|---|---|---|
| v3-TOP-N1b | S1-05 | PASS. Note W2 |
| v3-FACE-Nb | S1-13 | PASS (G1 applies) |
| v3-SIDE-N2 | S1-14 | PASS (G1 applies) |
| v3-P2-N2 | S1-15 | PASS. Note W1 |
| v3-TOP-N3 | S1-16 | PASS |
| v3-LOW-N3 | S1-18 | PASS (G1 applies) |
| v3-WIDE-N3b | S1-19 | FAIL Q5 (G1 applies). The attached panel S1-17-P4 shows Amma OUTSIDE on the threshold, back to us, with HER PLATE in her hand. This grid must not draw her plate (ledger: indoors) and starts with her inside, facing out. The ref note "same state as this grid starts from" is wrong. Fix: keep the panel for framing but add to the action and to panel 1: "In the attached panel she is still outside holding her plate. Here she is already inside and has put the plate down in the room: no plate in her hands or anywhere in the picture, in any panel." Or drop S1-17-P4 (the set master already fixes this camera). Correct the ref note. |
| v3-P2-N4 | S1-22 | PASS. Note W1 |
| v3-HAND-N4b | S1-24 | PASS. Note W1 |
| v3-P2-M | S1-26 | PASS. Note W1 |
| v3-DOOR-M | S1-29 | PASS (G1 applies) |
| v3-TOP-M | S1-31 | PASS. Note W3 |
| v3-HAND-M | S1-32 | PASS. Note W1 |
| v3-FACE-LOWb | S1-33 P2, P3 | PASS (G1 applies) |
| v3-ARRIVE | S1-34 | FAIL Q5 (G2). `morning-lane.png` is her view toward the GAP (neem, straw stack, padlocked house, post, mat corner). This camera looks the other way, up the lane toward the FIELDS, and must show "no mat and no plate". The last sentence tells the model to use that picture for the house, mats and land, which puts the gap in the fields. Fix: remove `morning-lane.png` and the last sentence; keep S1-37-P1 (his look, the morning and the style). |
| v3-OTS | S1-36 | PASS (G1 applies) |
| v3-POV-M | S1-39 | PASS. Note W3 |
| v3-FACE-FRONTb | S1-40 P2 to P4 | PASS (G1 applies) |
| v3-SIDE-M | S1-42 | FAIL Q3 (G1 applies). Not one camera: four framings of a pull back, while the layout text says "ONE fixed camera ... the background is drawn the same in every panel" and the action says "the camera position and direction never change" and also "each panel is the same view from further back". These contradict. Fix: for this grid replace the fixed-camera layout sentence with "One camera direction, moving straight back: each panel is the same scene from further away. Nothing in the scene moves except the bird in panel 4." and delete "the camera position and direction never change". If it still drifts, split into two grids (panels 1 and 2, panels 3 and 4). |

## Notes (not fails, no action required to generate)

- **W1, P2 and HAND grids with the side master** (P2-N1, P2-N2, P2-N4, P2-M, HAND-N4a, HAND-N4b, HAND-M).
  `night-side.png` and `morning-side.png` are the SIDE camera: they show BOTH mats and the OPEN doorway. P2 and HAND
  frame his mat only, and at night 4 and in the morning the door is shut or closed. The prompts do place her mat and
  the door outside the picture, so this passes, but the likely error is two mats drawn with the plate on the near
  (her) mat. One added sentence would close it: "The attached picture shows both mats and the doorway; this camera is
  closer and shows only the FAR mat (his), the post and the gap."
- **W2, v3-TOP-N1b.** The attached S1-03-P4 is called "the instant before", but S1-04 sits between: there the plate
  is turned a quarter and the last touch is one fingertip on the lota. Ledger states agree, so no fail; the plate may
  come back un-turned.
- **W3, night wording in morning grids.** v3-TOP-M prints the TOP camera's "warm oval of light lies over her mat";
  v3-POV-M prints "swallowed by the shadow ... the cold street light". The LIGHT block says morning.
- **S1-40-P1** is not in any job (v3-FACE-FRONTb draws P2 to P4). If it is a reuse of S1-38-P3, fine; if not, it is
  missing. S1-25 (black) and S1-41 (reuse of S1-26 P1) are rightly not drawn.
- v3-P2-N1 holds two cuts (S1-04 P1 to P3, S1-07 P1). Same camera, same night, same plate state, one unbroken
  action in frame: passes Q3.

## Count

- Grids read: 39. PASS on their own line: 28. FAIL: 11 (BULB, LAP, FACE-Na, DOG, LATCH, ROOSTER, PUMP, V-FACE,
  WIDE-N3b, ARRIVE, SIDE-M). Global: G1 blocks 17 grids until the face sheet is fixed (13 of them otherwise PASS);
  G2 is the cause of 8 of the 11.
- Clean to generate today with no change: 15 grids (the PASS lines without "G1 applies").
- By question: Q5 = 10 grids + G1. Q3 = 1 grid (SIDE-M). Q1, Q2, Q4, Q6 = 0.

## Re-check (2026-11-12, after the drawer's fixes)

Scope: the 11 failed grids and the 17 grids that attached the face sheet (24 grids in all; four are in both lists). Opened
`amma-face-clean.png`: four heads, hair and saree on plain grey, no house, lamp, roof or post. **G1 cleared.** The
contradicting last sentence is gone from every prompt; each attachment now carries its own use line. **G2 cleared.**
State text, panel counts and end states are unchanged from the first pass.

| Grid | Was | Now |
|---|---|---|
| v3-BULB | FAIL Q5 | PASS: master limited to wall, bulb and roof edge |
| v3-LAP | FAIL Q5 | PASS: face sheet removed; side master limited to floor, her (near) mat and light |
| v3-FACE-Na | FAIL Q5 | PASS: clean face sheet only, lane picture removed |
| v3-DOG | FAIL Q5 | PASS: master for land and night only, "do not draw the verandah, the post, the mat or any house" |
| v3-LATCH | FAIL Q5 | PASS: no attachment |
| v3-ROOSTER | FAIL Q5 | PASS: master for land and morning only, no verandah, post, mat or house |
| v3-PUMP | FAIL Q5 | PASS: master for light, mist and gap only |
| v3-V-FACE | FAIL Q5 | PASS: master for misty lane, bamboo and padlocked house only |
| v3-WIDE-N3b | FAIL Q5 | PASS: S1-17-P4 replaced by the style sample; action now says her plate is put down inside, no plate in any panel |
| v3-ARRIVE | FAIL Q5 | PASS: lane master removed; only S1-37-P1 (his look, morning, style) |
| v3-SIDE-M | FAIL Q3 | PASS: fixed-camera sentence replaced by "one camera direction, moving straight back"; the contradicting line is gone |
| v3-DOOR-N | G1 | PASS |
| v3-LOW-N | G1 | PASS |
| v3-SIDE-N1 | G1 | PASS |
| v3-WIDE-N3a | G1 | PASS |
| v3-FACE-LOWa | G1 | PASS |
| v3-FACE-FRONTa | G1 | PASS |
| v3-FACE-Nb | G1 | PASS |
| v3-SIDE-N2 | G1 | PASS |
| v3-LOW-N3 | G1 | PASS |
| v3-DOOR-M | G1 | PASS |
| v3-FACE-LOWb | G1 | PASS |
| v3-OTS | G1 | PASS |
| v3-FACE-FRONTb | G1 | PASS |

Count: 24 lines re-checked (11 fails + 13 G1-only), 24 PASS, 0 FAIL. With the 15 untouched passes: **39 of 39 PASS.**

Still open, not blocking: the 18 wave 2 attachments that are wave 1 panels do not exist yet (`frames-ek/` is empty),
so their Q5 is judged from the ref notes and needs a look after the wave 1 post-check. Notes W1 (P2 and HAND grids
on the side master), W2, W3 and the S1-40-P1 question stand as written.
