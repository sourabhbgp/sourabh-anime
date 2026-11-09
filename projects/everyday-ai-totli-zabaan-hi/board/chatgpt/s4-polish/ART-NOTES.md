# Scene 4 polish: art notes (2026-11-09)

All by `scripts/codex_image.py`. 22 Codex images (6 bases, 1 redo, 15 edits); weekly limit 94.0% before and after.
Jobs: `jobs-w1.json` (bases), `jobs-w2a.json`, `jobs-w2b.json`; log with session ids: `codex-images.jsonl`.
Contact sheet in story order: `sheet.jpg`.

Bases: image 1 = `s2-polish/K-05bF-night.png` (room, light), image 2 = old `s4-final` frame (pose and face only),
image 3 = face ref (`s1-polish/K-08a.png` or `s2-polish/K-02aL-close.png`). Edits = fresh calls with the base as the
only ref ("edit image 1 in place, change only ..."). Room drift on edits was negligible.

| # | File | From | Check (full size) |
|---|---|---|---|
| 1 | A.png | M-medium | PASS. Two arms, right curled, left hand open by button; bowl + 1 tablet, glass empty, no pill box |
| 2 | A-look-tray.png | edit A | PASS. Eyes down to tray; left hand moved to tray edge (reads as reaching toward it) |
| 3 | B-travel1.png | M-medium | PASS. High angle, face top third, bowl with tablet and EMPTY glass inside readable |
| 4 | A-hurt.png | edit A (M4-hurt) | PASS. Brows up, eyes down-away, corners down |
| 5 | A-press1.png | edit A (M5-press) | PASS. Index finger on red button, eyes on it |
| 6 | A-press2.png | edit A-press1 (M6) | PASS. Harder press, confused brows |
| 7 | C-travel2.png | I7-socket (build/up-s78) | PASS on redo. Button on blanket by left hand, cord over rail, down by wheel, plug on floor by empty socket; matches Scene 7 socket. First try had two lamps, discarded |
| 8 | A-understands.png | edit A (M8) | PASS. Wide still eyes; left hand drifted closer to button |
| 9 | D-closed.png | D-call + face of Codex edit | PASS. Lips closed. Face pasted locally (feathered ellipse, 0 px offset) onto D-call body; Codex original in raw/ |
| 10 | D-slight.png | = D-call.png | PASS. Lips parted |
| 11 | D-open.png | D-call + face of Codex edit | PASS. Open on "be". Codex raised her hand in the edit, so only the face was pasted; original in raw/ |
| 12 | A-pick.png | edit A (I12-pick) | PASS. Thumb and index pinch the tablet above the now-empty bowl |
| 13 | A-swallow.png | edit A (P-dry) | PASS. Bowl empty, eyes shut, brows pinched, hand back on blanket |
| 14 | E-peak.png | N4-PEAK-room | PASS. Same holding-back face, dry, lamp behind |
| 15 | E-break.png | edit E-peak | PASS. Chin puckered, wet shine on lower lids, no tear on cheek |
| 16 | E-cry.png | edit E-peak | PASS. One tear picture-right cheek, mouth open, corners down |
| 17 | E-strain.png | edit E-cry | PASS. Lips tight and trembling |
| 18 | E-word-be.png | edit E-cry | PASS. Small open mouth |
| 19 | E-word-ta.png | edit E-cry | PASS. Wider open mouth |
| 20 | E-stop.png | edit E-cry | PASS (watch). Mouth closed, corners level to slightly down, wet eyes, tear line; no smile at full size |
| 21 | F-end.png | edit K-05bF-night | PASS. Much dimmer, head toward door, eyes open, dried tear, EMPTY bowl added to tray |

Known gaps:
- The opening wide (K-05bF-night itself) has no steel bowl on the tray; A and B do. Either open on A or add the bowl to the wide.
- E states: her left hand shifts a little between states (head stays put). Paste the face region onto one body if it shows in the cut.
- D frames do not show the tray (as in old C-call).
- Full-size hand pass on all edits: every left hand has five fingers and one wrist; E states grip the blanket (fits the cry).
- Phone-size pass (1/8): E-stop reads still and sad, no smile; E-peak vs E-break differ mildly (chin, lids); D mouths read.
  Stroke droop is faint at phone size (as on the approved old frames). D and E faces are about 35% of frame width, under
  the 40 to 50% target; crop in on the camera move if they need to be bigger.
- C-travel2 follows the Scene 7 socket layout (socket between bed and bedside table), not the wide's furniture order.
