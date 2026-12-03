# v6-arm: betrayal B (his own FOREARM), 80 frames

**What:** option (a), one closer shot. The boy's head is big in the lower left (about 40% of the frame width). The
barber stands behind on the right, seen from his left side, with his LEFT forearm straight out, level and palm down
across the middle of the frame. There is mint wall above and below the whole arm, nothing near his chest or armpit.
His RIGHT hand brushes along the top of the arm from the kada to the elbow, three strokes. The cut hair clears off
the arm stroke by stroke and flies off. He looks only at his arm. The boy smiles until contact 1 (frame 26), is
stunned for frames 27 to 30, then shows big shock from 31 to the end. No cuts inside the shot; it joins A and C with
hard cuts.

**Files:**
- `keys/key-a.png`: the locked plate, a fresh Codex draw from S1-05r1, S0-barber, S0-boy-barber and S0-brush. The
  boy's face is clean.
- `draw/*-raw.png`: 9 Codex in-place edits of the key:
  - DE1: arm rising
  - DE2: brush high
  - DS1, DS2, DS3: contact at the wrist, the middle and the elbow
  - DS4: the lift
  - P-clean: the arm with no stuck hair
  - FB-stun, FB-shock: features only
- `reg.py`: registers the edits to the key. They were already aligned: scale 1.000, shift under 0.3 px.
- `build_B.py`: re-runnable. It reads `../hair.py` at run time, so a hair-map change only needs a re-run.
  Run it with `uv run --with opencv-python-headless --with numpy --with scipy --with pillow python build_B.py`, since
  no venv has cv2.
- Outputs: `frames/f0000..f0079.png`, `timing.json` (stroke_contacts 26/42/58, no cuts, per-frame arm and face
  states), `look/strip-360.jpg`, `look/joins.jpg` (A f46-47 | B f0-1 | B f78-79 | C f120-121).

**Timing:** DE1 for frames 0 to 8, DE2 for 9 to 17, the key (brush just above the wrist) for 18 to 25. Each stroke
starts on its contact frame: DS1 4 frames, DS2 3, DS3 4, DS4 3, key 2. After stroke 3: DS3 held 10 frames, then DS4
for 5.

**Checks:**
- Full size and 360 px on every drawing: the barber has 2 hands, the kada and red thread are on the LEFT
  (outstretched) wrist, there is one brush, the boy's hands are under the cape, and the brush head is always above
  y 1100.
- Fixed: the key's own bristles showed as a ghost under the brush after it moved, so they are added back to every
  matte.
- Fixed: open-mouth frames get their own skin mask, so no stuck hair sits inside the shock mouth.
- Codex blind on an 8-frame strip, first try: "The man brushes his own forearm with the white brush, sweeping off
  hair clippings. The boy looks happy and curious at first. Then he looks shocked."

**Open points:**
- The boy's face hair is `../hair.py` at its full level, landmarks amber (272,1486), brown (400,1435), mouth
  (375,1568). At 360 px it reads as dark clumps on the cheeks, more dirt than hair. That is the shared look, so the
  call is ep02-v6's; re-run after any change.
- This is a new camera angle (the side wall) between A and C (the window wall). It is a hard cut on both sides, with
  the same clothes, kada and brush.
- Codex use: 11 images, weekly limit at 26%.
