# Art brief: Scene 4 re-staged FRONT-ON to the window (worker "s4front", Opus). Never call the advisor. Do not commit.

Load `reel-art`, `continuity-check`, `studio`; follow `studio/CONTRACT.md` (board `projects/thoda-waqt-hi/board`).
Sourabh (2026-11-17): the time passes THROUGH the window, so the window must face the camera: "camera in the middle,
just opposite the window", not from the corner. Read `board/S4-PLAN.md`, the Scene 4 section of `board/DETAILS.md`,
`board/S2-CAMERAS.md` + `board/S3-CAMERAS.md` (the bedroom map: which wall the window is on, what stands near it).
Refs: `board/frames/S0-bedroom.png`, `S0-bedroom-view.png`, `S0-bedroom-afternoon.png`, `S0-bedroom-night.png`,
`S3-01.png`, `S3-01b.png` (the grille close), and the relights already made `S0-window-night.png`, `S0-window-bloom.png`,
`anim/S4/work/day.png`, `dusk.png` (for the light of each state and the bloom tree; NOT for the camera).

## The master (DAY, the room empty)
- Camera standing in the middle of his room, about chest height, facing the window wall STRAIGHT ON (one-point
  perspective, horizon at the window's middle). The window centred, about 55 to 60% of the frame width, in the upper
  middle: the SAME window (dark wood frame, the same grille pattern, the same curtain with the blue leaf print tied
  back on its side, the sill), the tree right outside with real sky showing in the upper panes.
- Below/around it only what the map says is on that wall (the desk under or beside it, the plant, the wall print,
  the bookshelf), seen from the front; the bed edge only if the map puts it in view. Natural, lived-in, nothing new.
- Vertical 9:16, the room's established style and colours. No people.
- Check at full size against the refs: same grille, curtain, frame colour, sill objects; straight verticals.
## States (each ONE relight of the master; never a relight of a relight; landmarks within 2 px)
NIGHT (moon/streetlight, room dark), DUSK, MORNING with the tree in PINK BLOOM (warm first sun). Plus a window-glass
mask (panes only; grille and curtain excluded) at `anim/S4/front/glass-mask.png`.
## Studio
Replace the S4 refs in `board/konte.json` S0-REF: new slots `S0-window-front` (the DAY master) and
`S0-window-front-bloom` (MORNING); remove the old `S0-window-night` and `S0-window-bloom` panels from konte (the files
stay in git history). NIGHT and DUSK go to `anim/S4/front/` (night.png, dusk.png), the day/bloom copies there too.
Draw the master first and check it; one retry max per image; a second fail: report and stop.
Update `board/S4-PLAN.md` / DETAILS.md Scene 4 for the new camera (no S3-09 echo now; the room is still empty).
Report in 4 lines, stop.
