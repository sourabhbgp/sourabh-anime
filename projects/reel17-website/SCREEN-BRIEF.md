# Brief: everything that plays on his monitor (reel 17)

You are a worker agent. Work alone: start no other agents, never call an advisor; if stuck, report and stop.
Read `PLAN.md`, `DIRECTOR-R2.md`, `ART-REFS-REPORT.md` (screen size and position), `audio/timing-r2.json`, `audio/REPORT-R2.md`. Work in `screen/`.
Make the monitor's picture as code (HTML or canvas, rendered to frames), matching the audio frame for frame: 684 frames, 30 fps, full length, rendered
at 1920 px wide or more in the screen's own shape, plus the full screen 1080 x 1920 film for 0.00 to 1.50 s. Deliver `screen/screen.mp4` (near lossless) and stills.
1. **Darwaza film** r14p, from `lab`-style single file fetch as in `audio/fetch.py` (never pull the project; it may already be in `audio/src/`).
   Exact film times are in the audio report. Film upright in the middle of our OWN simple video editor: player, timeline with clips, waveforms and
   small thumbnails from Darwaza only. Never copy a real editor's look, no logos. Playhead moves; at 3.40 s it freezes dead.
2. **Website** from 10.62 s (key tap): a short, plain change to a browser window with OUR site. Our own simple browser frame, oversized address bar reading
   `sourabhanime.com` so it can be read on a phone when the whole screen is about 480 px wide. The page is the real one: take pictures of the live
   https://sourabhanime.com and its How it's made page with headless Chrome (follow the `ui-testing` skill, nothing on his screen), Hinglish if
   it reads better. During "Kahani, awaaz, tasveerein, sab step by step" the page moves gently down the real steps in time with the words. Do not
   invent anything the site does not show. Nothing from "Kitne aaye?" may appear anywhere: check every picture on the pages used.
3. **End:** back to the editor, Darwaza paused on film frame 17; the space bar at 22.47 s. The last move ends exactly on the film, filling 1080 x 1920, so
   give the film's rectangle inside the screen in numbers for every phase.
4. `screen/address.html` and a transparent PNG: the large line `sourabhanime.com` for the picture itself, white, bold, Baloo 2, readable on the dark wall
   and window, x 78 to 921, y 236 to 303 or a better place inside the safe zone. No "www", no other words.
Test: the screen scaled to 480 px on a dark room at phone size: address readable, page recognisable. Keep renders and checks quick; run
independent parts at the same time. `SCREEN-REPORT.md`: first 4 lines verdict, files, worst weakness, `SCREEN done`. Commit nothing. No em-dashes.
