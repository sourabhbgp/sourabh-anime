# 44 S4-04, the boy close: bite, chew, the face change, "Lagta hai aaj Mummy ne kuch alag tarah se banaya hai." (15.37-21.43), Agent B
Built by `work-b/tools/s44.py build` (zones, tracks and lip chart at the top). 17 drawings, 56 entries, each with a
`"beat"`. Head locked: S4-04a's head to 17.567, S4-04b's after (the plates differ only in face and the piece).
Every drawing = the plate edited in place; outside the eye, mouth and hand zones max diff 1 (asserted).
- **Bite (hand, GIF-style in-place edits of one hand+lower-face crop of 04a):** h0 plate 15.37 (piece at the chin),
  h1 15.6 (lifting), h2 15.85 (piece touches the lips), h3 16.1 (lips open on its corner), h4 16.35 (lips close on it),
  h5 16.567 (hand coming down, piece bitten), h6 16.8 (the plate hand back in place, the SMALLER bitten piece), held to
  the cut. The bitten piece carries over onto 04b (same h6 hand pasted over 04b's hand zone).
- **Chew** (closed lips, two drawings, irregular 4/3/4/4/3/3 frames): chew1 16.567, chew2 16.70, 1 16.80, 2 16.933,
  1 17.067, 2 17.167; swallow = lips together (chew1) 17.267. The jaw line stays the plate's (zones keep 5 px off the
  face outline: no doubled chin).
- **Face change inside a blink:** 04a half 17.433, 04a closed 17.50, 04b closed 17.567, 04b half 17.633, open 17.70.
  Eyes dry; the gold eye is his right (picture left) in every drawing.
- **Lip chart, line L1** (onset = timing-s456 voice[1].start 17.74; `REL` in s44.py; re-time = change `L1`).
  Measured on voice-guide.wav (whisper word times + envelope: "Lag" 17.70-17.92, "ta hai" 18.10-18.60, "aaj"
  18.95-19.27, "Mummy ne" 19.28-19.72, "kuch" 19.75-19.95, "alag" 20.13-20.35, "tarah se" 20.45-20.79, "banaya hai"
  20.85-21.35). Shapes lead 1-2 frames; plate = the 04b closed small smile (m, b, silences).
  | rel | shape | | rel | shape | | rel | shape |
  |---|---|---|---|---|---|---|---|
  | -0.040 | slight (La) | | 1.493 | closed (M) | | 2.677 | aa (ta) |
  | 0.027 | aa | | 1.560 | aa (u) | | 2.777 | slight (r) |
  | 0.127 | slight | | 1.627 | closed (mm) | | 2.843 | aa (rah) |
  | 0.193 | closed (g stop) | | 1.693 | ee (my) | | 2.910 | ee (se) |
  | 0.327 | slight (t) | | 1.760 | slight (n) | | 3.027 | closed (b) |
  | 0.393 | aa (ta) | | 1.827 | ee (ne) | | 3.093 | aa (ba) |
  | 0.493 | slight (h) | | 1.943 | closed (k) | | 3.160 | slight (n) |
  | 0.560 | aa (hai) | | 2.010 | slight (ku) | | 3.227 | aa (na) |
  | 0.693 | ee (-i) | | 2.077 | ee (ch) | | 3.310 | slight (y) |
  | 0.827 | slight | | 2.210 | closed (pause) | | 3.377 | aa (ya) |
  | 0.893 | closed (pause) | | 2.360 | aa (a) | | 3.477 | ee (hai) |
  | 1.177 | aa (aaj) | | 2.460 | slight (l) | | 3.553 | slight |
  | 1.360 | ee (j) | | 2.527 | aa (lag) | | 3.620 | closed smile to the cut |
  | | | | 2.610 | closed (g stop) | | | |
- Mouth set (04b): slight, aa, ee (Codex face-crop edits; the pink inside darkened in code so every open mouth is dark
  inside, no tongue); closed = the plate's small smile. Checked at 300% and at 360 px wide.
- **Weak:** h0 -> h1 swaps the plate hand for the Codex hand (about 10% bigger, fingers a little different), inside the
  move. The smile does not grow at the end (smile2 was dropped when images were throttled; the line ends 21.35 so it
  would have shown for 2 frames only). The chew is subtle at phone size (closed lips only, no jaw move).
