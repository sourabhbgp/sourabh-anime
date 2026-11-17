# Brief: Scene 4 v3, the TITLE redesign (+ two small fixes) (worker "build4v2", continue). Never call the advisor. Do not commit.

Sourabh on v2: "everything looks fine, but you are not focusing on the text". The title must be the moment:
- CENTRED in the frame (centre of the picture, not under the window), BIGGER, more AUTHORITATIVE, cinematic.
- HELD LONGER (now about 1 s fully readable: make it about 2.5 to 3 s fully readable). Extend the bloom hold for it;
  the scene may grow (say the new length; update `audio/S4/timing.json`, the mix, and the hand-off to Scene 5).
- The English line is far too small: make it a real second line (about 45 to 55% of the Hindi size, wide tracked,
  clearly readable on a phone), designed together with the Hindi.
- Be creative (research file `docs/research/timelapse-months-anime-2026-11-17.md` + film title cards): e.g. a soft dark
  vignette/scrim behind the centre so it reads on the bright bloom, a thin rule or small ornament between the lines, a
  slow scale-in (1.04 > 1.00) with the blur-in, a gentle glow, letters settling. Keep it elegant, no sticker look,
  no box. Tiro Devanagari Hindi (or another OFL Devanagari display face if better), headless Chrome render as before.
## Steps
1. Make THREE title designs as STILLS on the bloom frame (`anim/S4/work/title-A.png`, `-B.png`, `-C.png`, 1080x1920),
   each a different idea (sizes, scrim, ornament, weight). Put them side by side in `anim/S4/work/title-options.jpg`.
   Report and WAIT (the orchestrator picks one with Sourabh).
2. After the pick: render v3 with it, plus the two fixes: days slightly slower for flash-safety margin (worst second
   under 3 with margin), the dip in the music under the title kept. Outputs `S4-v3.mp4` (+30 fps),
   `S3S4-join-v3.mp4`, `REPORT-v3.md`.
