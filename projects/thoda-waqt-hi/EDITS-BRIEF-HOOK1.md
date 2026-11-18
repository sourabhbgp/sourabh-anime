# Brief: Edits project for the new opening "HOOK1" (worker, Opus). Never call the advisor. Do not commit. NEVER share or post.

Sourabh approved building director Option 1 (`DIRECTOR-HOOK-OPTIONS.md`): the film now starts on his plea. Our new
master is done: `anim/JOIN/thoda-waqt-HOOK1-30fps.mp4` = the final 30 fps master with its first **197 frames
(6.566667 s) cut** (2:24.1, 4323 frames). Copy for Edits: `~/Movies/edits-import/thoda-waqt-HOOK1-30fps.mp4`.

Read first: `audio/edits-final/NOTES.md` (whole file: the 10 song clips, the Edits quirks, the silent Kadhal lead clip,
export settings, the 0:38.77 fade fix), `audio/edits-s1s2/LOOP.md` (E3 section), `FINAL-BRIEF-EDITS-FULL.md` (how the
POST project was built). Edits MCP = `metapilot-native`. Imports/exports only via `~/Movies/edits-import/` (sandbox).

## Do
1. **Do NOT change "THODA WAQT POST"** (it is the record of the posted reel). Open it read-only first and read every
   element (`elements`) so you copy exact values.
2. New project **"TIME HEALS HOOK1"**: the HOOK1 master + the same 10 song clips, each with the SAME source in/out,
   volume (same float), fades and track stacking as in POST, every timeline start/end moved **197 frames earlier**
   (minus 6.566667 s; e.g. P1 14.300 > 7.7333, Repeat 38.7667 > 32.2, silent lead 48.000 > 41.4333, C1a 48.400 >
   41.8333). Build them the way POST was built (fresh from the library, shorten on the RIGHT, slip to the source
   in-point, move; no left trims). K3b ("Dil Ki Khamoshi 6") keeps fade-out **0.3**. Keep the silent Kadhal lead clip.
3. Verify by reading back every element: a table POST vs HOOK1 (start, end, src in/out, vol, fades), all differences
   exactly 6.566667 s in time and 0 elsewhere. `licensedMusicStatus` all licensed + available; licensed audio < 60 s.
4. Export settings FHD 1080x1920 + resolutionType HD + nineBySixteen, 30 fps, SDR, High. Export to
   `~/Movies/edits-import/TIME-HEALS-HOOK1-export.mp4`, then move it to `audio/edits-hook1/TIME-HEALS-HOOK1-export.mp4`.
5. Check (copy `audio/edits-final/check_post.py` to `audio/edits-hook1/check_hook1.py`, point it at the HOOK1 master
   and export and shift its time constants by -6.566667): songs in, cry dips, the 0:38.77 join (now 32.20), the S1 > S2
   cut (now 33.733), Kadhal entry (no 45 ms burst at the new 41.8), music gone before Simple Duet, null test after
   Scene 2, loudness, clicks, picture vs master. Also null-test the export's music layer against the POST export's
   music layer shifted by 6.566667 s: it should match from 7.7 s on (that proves the songs moved as a block).
6. Write `audio/edits-hook1/NOTES.md` (table, numbers, PASS/FAIL). Leave Edits on "TIME HEALS HOOK1", saved.
   Reply in 3 lines: export path, PASS or the failures, anything Sourabh must hear.
