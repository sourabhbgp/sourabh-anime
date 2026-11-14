# Brief: phone-screen shots for 16:9 (Opus, new method)

Repo root is your cwd. Branch `film/02-mummy-birthday`; do not commit. Read `copy/STAGE-NOTES.md` first, then load the
`reel-direction` and `reel-art` skills and `docs/research/composition-from-reference-reels.md`.

## Problem (Sourabh)
In the posted 9:16 reel the full-screen phone shots were fine on a small phone screen. In 16:9 on a big screen they are
"highlighted too much" and "a little off": a flat UI rectangle centred in the frame on a blurred backdrop, with crude
SVG fingers (see `copy/render/s4-wide.mp4` at 0 to 3 s, `s6-wide.mp4` shots 4 and 5). He wants every shot where she (or
he) holds a phone and something shows on its screen reworked: camera angle, staging, the scene.

## Goal
Each phone-screen shot becomes a real 16:9 film shot:
- A DRAWN close shot (image model, our style, the film 02 characters): her hand(s) holding the phone, the phone at a
  slight angle (three-quarter, tilted, not flat to camera), the screen about 45 to 60 % of the frame height, set on a
  third; her bangles/saree/nightie edge in frame; the room behind soft (depth of field). Morning hall for S4 (him soft
  at the window in the background is good storytelling), dark bedroom at night for S6, his desk at night for S7.
- The drawn screen is BLANK and flat (one plain colour, clean corners) so we composite the UI into it.
- The UI (lock screen, wish cards, the class 2 photo, the voice note card) is composited INTO the screen with a
  perspective quad (homography / CSS matrix3d) fitted to the four screen corners, fingers in front via a cut-out front
  layer. Add what makes it sit in the world: a faint glass sheen, the screen glow on her fingers/face, matched
  brightness (night screens not neon). Text must be readable at 1080p (wish text at least about 34 px tall on screen).
- Never: a flat UI rectangle centred in the frame, vector-drawn hands, the image model drawing text.

## Shots (find every one; these at least)
- S4 shot 1 (`s4.html` fs: lock screen 12:10, three wish cards sliding up), S4 shot 3 (`s4i-ots`, over her shoulder:
  keep the approved art; just make sure the warped screen reads and sits right).
- S6 shot 4 (fs: lock screen 10:45 with the class 2 photo `copy/new/w/s6-photo.png`) and shot 5 (`s6a-thumb`: her
  thumb on his cheek in the photo, `s6a-thumb-front`). Use ONE drawn plate for shots 4 and 5 if possible (same phone,
  same hand; shot 5 adds the thumb), so the cut is smooth.
- S7 (`b-s7.html`): his phone on the desk / in his hand (`s7a-phone`, the voice-note card), and any other shot in
  `hook-c`, `b-s5`, `b-s7`, `s8` where a phone or screen UI shows (check each composition).
Keep each shot's posted timing, its moves (slow push), and the moment each card or element appears.

## Process
1. Write `copy/new/PHONE-SHOTS.md`: per shot, one line on the camera (height, angle, which third the phone sits on,
   what is behind), then make the plates with `python3 scripts/codex_image.py` (at most 3 at once; refs: the film 02
   character sheets `projects/film-02-mummy-birthday/chars/`, the approved neighbouring frame from `copy/new/w/` for
   room/light continuity). Put the plate jobs in `copy/new/jobs-phone.json` (same format as jobs-w1.json, outputs in
   `copy/new/w/phone-*.png`) so they show on Sourabh's live page; the Sonnet checker (artcheck) checks them and
   Sourabh approves them there before final use.
2. Fit the four screen corners, cut the front layer (fingers over the screen), wire the composite in the scene
   (coordinate with the owners: S4/S6 = builder b3, S7/S8 = b4, hook/S5 = b2; tell them via a note in
   `copy/new/FIXES.md` under "Phone shots" which shots you took over; they leave those shots to you).
3. Render the scene with `zsh copy/tools/render.sh <sid>` (lock: one render at a time), look at every phone shot at
   full size, then reply with a 6-line summary.
Do not use the advisor tool.
