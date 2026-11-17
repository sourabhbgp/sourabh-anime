# Brief: Scene 4 v4, the title's ENTRANCE only (worker "title4", Opus). Never call the advisor. Do not commit.

Read `anim/S4/REPORT-v3.md`, `anim/S4/REPORT-v2.md` (v2's entrance), `anim/S4/make_title_v3.py`, the v3 builder path,
`board/S4-TITLE-OPINION.md`, `docs/research/timelapse-months-anime-2026-11-17.md`. Compare `anim/S4/S4-v2.mp4` and
`S4-v3.mp4` around 4.8 to 6.0 s.
Sourabh on v3 (final otherwise): the text "appears on the screen instantly", it hurts the eye; the FIRST version's
entrance (v1/v2: soft, coming up gently from below) felt fluent and natural. Make the entrance natural and easy on the
eye. He also says: you are not limited to this font; pick what looks most natural (free/OFL; Devanagari must shape
right: headless Chrome render as before).
## Rules
- Do NOT change the scene length, the cut, the audio or anything else in the picture. The title may start a little
  earlier only if it never sits over the flashing fast days (it must arrive on the settled bloom, after the first warm
  sun at f117 = 4.875 s).
- Entrance: slow and soft, about 1.0 to 1.3 s: opacity ease-in-out, a gentle rise from below (about 20 to 35 px),
  blur 12 > 0, no snap at the end (long ease-out tail), the English line following about 0.3 to 0.4 s later the same
  way, the rule drawing out softly. Optionally the Hindi words fade up one after another (word stagger ~0.15 s). The
  shade/glow fade with it, never popping. Exit as v3 (or a touch softer).
- Keep the director's B2 look (size, position, shade, glow) unless a different free font clearly reads more natural;
  if you change the font, show a still of both side by side in `anim/S4/work/title-v4-font.jpg`.
## Output
`anim/S4/S4-v4.mp4` (+30 fps), `S3S4-join-v4.mp4`, `REPORT-v4.md` (what changed, frame-by-frame opacity/blur curve
check: no jump bigger than about 8% opacity between frames). Report in 3 lines, stop.
