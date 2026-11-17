# Brief: render the last two fixed scenes, then the FULL film (worker "join8", Opus). Never call the advisor. Do not commit.
The QA-fix workers finished their edits (`anim/JOIN/QAFIX-qa1.md`, `QAFIX-qa23.md`, `QAFIX-qa45.md`), but qa23's two
renders never ran (it waited on the render lock and was closed). Builders exist and are ready:
1. Render Scene 2 v14 (`anim/S2/build_slideshow_v14.py`) and Scene 3 v5e (`anim/S3/build_slideshow_v5e.py`), 24 + 30 fps,
   exactly as QAFIX-qa23.md describes (read it; it imports v13/v5d). Run its checks (null-test audio vs v13/v5d except
   the named items; length unchanged) and fill its "Checks" section.
2. When `anim/S6-S7/REPORT-v4.md` exists (builder build67b, Scenes 6+7 v4), build the FULL film with
   `anim/JOIN/join_s1_s7.py` (`ANIM-BRIEF-JOIN-S1-S7.md` step 2; read `JOINS.md`): S1 v12, S2 v14, S3 v5e, S4 v5,
   S5 v6, S6+7 v4 (each newest file; check names in each folder), 24 + 30 fps -> `anim/JOIN/thoda-waqt-FULL.mp4` +
   `-30fps` (keep the previous as *-prev). Scripted checks: format, black/freeze/flash, dropouts, A/V sync per scene,
   joins (clicks, picture steps), loudness. Update `JOINS.md`, `REPORT.md`, `watch.html`. Report in 2 lines.
RENDER LOCK: wait while `anim/RENDER.lock` exists, then create it, render, delete it. 16 GB Mac. No Modal.
