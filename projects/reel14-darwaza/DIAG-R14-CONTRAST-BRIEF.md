# Reel 14 Darwaza: why the contrast jumps between the hook, scene 2 and scene 3 (DIAGNOSE ONLY, then STOP)

Never call the advisor. Time box 45 min. Change NO file outside `reviews/r14/contrast/`; no render, no fix.

Sourabh (2026-12-08, watching `~/Desktop/darwaza-r13.mp4`): "the contrast on the hook, on scene 1 and on scene 2 is
not the same; you are changing the contrast too much." Find out what changes and why.

1. Measure every shot of `video/r13/darwaza-r13.mp4` (shot list from `video/r13/darwaza-r13-cam.json` or scene cuts):
   mean luma, luma p5/p95 spread (contrast), saturation, black and white points, colour cast. A table per shot and a
   plot over time with the scene borders marked. Flag every jump between neighbouring shots or scenes above what the
   story needs (a night or a time-jump may be darker on purpose: say which).
2. Find the CAUSE in the code and art: per-scene grades, `gain matched` region patches, vignettes, bloom/light passes,
   dissolves, plates drawn in different sessions with different contrast (Codex/ChatGPT output varies), or the
   encoding. Grep build_r8 ... build_r13, the scene builders (S2, S3, hook), and compare source plates directly
   (e.g. the hook plate vs S2 vs S3 plates outside any build).
3. Write `reviews/r14/contrast/REPORT.md`: first 5 lines = the verdict (what jumps, where, why). Then the proposed fix
   as a ONE-SHOT-AT-A-TIME plan: one reel-wide look (pick the reference scene that reads best and say why), a per-shot
   correction (levels/curve only, applied at the end of each shot's render, never repainting art), and which shots it
   touches. Also a contact sheet `reviews/r14/contrast/before.png`: one mid frame per shot in order, 200 px, labelled
   with time and shot id, and the same frames with the proposed correction as `after-proposed.png` (preview only,
   computed on the extracted frames). Reply: the 5 verdict lines and the two sheet paths. STOP.
