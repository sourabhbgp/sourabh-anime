# Director brief: Darwaza, the Hook (0:00 to 0:05), cut sheet for Studio

You are the director. Small job: turn the approved script's Hook into a frame-by-frame cut sheet, and lock the fixed
set for the whole reel. Do NOT re-direct the story: the script is approved by Sourabh.

## Read first
- `projects/darwaza-hi/script-roman.txt` (APPROVED v2.1; you plan section H only, but read all of it: the hall is the
  set of every scene, and the floor frame returns in S3, the bell box in S3 and S5).
- `projects/darwaza-hi/DIRECTOR-PLAN.md` sections 7 and 8 (fixed set, the hook shots).
- Load these skills first: `reel-direction`, `continuity-check`, `reel-expression` (face recipe per face panel: write
  it into each panel note), then `studio/CONTRACT.md` (konte.json and "Characters and places"),
  the konte.json format at the top of `.claude/skills/rough-board/scripts/ekonte.py`.
- Model of a finished job: `projects/thoda-waqt-hi/board/konte.json`, `DETAILS.md`, `DIRECTOR-BRIEF-S1.md`.
- Style refs (the look of the last reel, Sourabh approved): character `projects/thoda-waqt-hi/board/frames/S0-mother.png`
  (Mummy's face and drawing style), place `projects/thoda-waqt-hi/board/frames/S0-entrance.png` and `S0-kitchen.png`
  (painted interior, warm light).

## Decisions already made (do not change)
- 9:16 vertical. Characters flat anime cel (clean ink, one shadow tone) like S0-mother; backgrounds painted like
  S0-entrance, same style family. Bengaluru middle-class home, comfortable, no poverty props.
- Old Mummy (about 60) = the same woman as S0-mother, 12 years older: grey through her hair in a low bun, thin gold
  reading glasses (one lens cracks in S4), faded cotton saree, winter shawl, a little thinner.
- The fixed set: ONE hall (living-dining with the front door), one floor plan for every scene. Camera on the inner
  side looking toward the front door. Near left: his chair, back to camera, the mustard hand-knit sweater on it. Middle:
  small dining table, her chair facing us. Far upper right: front door, bell box above it, a shelf beside it with the
  stack of unopened parcels (tall in the present), a window to the lane. Back wall: a small framed photo of Papa, never
  pointed at. Sides never flip. Present evening light: cool dusk outside, one warm lamp.
- Hook staging (Sourabh saw and accepted this in plain words): H-01 medium of her at the table, two plates laid, face
  toward us, then the bell: her head turns to the door, face lit ("Sourabh? Aayi beta, aayi!"), 2 drawings. H-02 low
  insert, her feet running away from camera, saree hem catches the chair leg. H-03 floor level: her glasses land and
  skid toward camera, her body drops out of focus behind, thud (head hit never shown, no blood). H-04 the floor frame,
  held: her cheek near and out of focus, the door far and small, two feet in shadow under the door, muffled second
  ring. Frame 0 is her face (the bell box is first SHOWN at bell 3). Total about 5 s.
- Character at most about half the frame in wides; faces in the upper third; nothing important in the bottom 20%.

## What to write (all in `projects/darwaza-hi/board/`)
1. `konte.json`: title "Darwaza", fps 30. First cut `S0-REF` (secs 0, refs true) with these panels:
   `S0-mummy-old` (character sheet, 16:9: front, side, seated at a table, face close-up; scenes H, S3, S4, S5),
   `S0-hall-evening` (place: character-free master wide of the hall, present, evening, the floor plan of the reel;
   wide enough that later frames are crops or edits of it; scenes H, S3, S4, S5),
   `S0-hall-floor` (place: the same hall from a camera on the floor tiles looking at the front door, evening, empty;
   scenes H, S3). Then the Hook cuts `H-01`, `H-02`... with secs (sum about 5), action, camera (size, angle, height,
   start and end framing), dialogue (romanized), sound. Panels: a new drawing only where the pose or face really
   changes (H-01a, H-01b ...).
2. `DETAILS.md`: the floor plan in words (positions, which way each thing faces, which way she runs), real-life details
   (what she wears at home on a winter evening, the two plates, the glasses), and the exact composition of the floor
   frame (door position and size in % of frame, cheek position): S3 reuses it unchanged.
3. `H-PLAN.md`: the shot list in plain short lines, one per cut (what we see, camera, how long). Sourabh reads it.

Never use em-dashes. No Devanagari. Do not draw any image. You are a worker agent: never call the advisor. When done,
reply with one line: number of cuts and panels, and anything you had to change and why.
