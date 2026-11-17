# Brief: Edits test: does a short export keep the licensed songs? (worker "editstest", Opus). Never call the advisor. Do not commit.
Sourabh (01:1x): test whether Edits for Mac keeps the Instagram library songs in an EXPORTED file when the video is
under 60 s (its rule: "Videos with more than 60 seconds of licensed audio will be saved to your computer without music").
Use the Edits MCP (`metapilot-native`, Edits for Mac is open; Settings > Automation is on). Read
`projects/thoda-waqt-hi/audio/EDITS-FINAL-NOTES.md` and memory edits-optional-last-step first.
Rules: do NOT change, save over, export from, or share the project "THODA WAQT FINAL (S1-S4 music)". Never share or post
anything. Work in a NEW project.
Do:
1. New project "EXPORT TEST <60s". Import a cut of our master: Scene 1 + Scene 2 only = the first 0:00-0:58 of
   `anim/JOIN/thoda-waqt-S1-S4-30fps.mp4` (make that cut with ffmpeg into a file inside Edits' sandbox tmp, see notes;
   keep it under 60 s; same fps 30).
2. Copy the music clips from the FINAL project (Dil Ki Khamoshi pieces + Kadhal Rojave) and paste them into the test
   project at the same times (copy/paste tools), or re-add the same library songs at the same offsets. Total licensed
   audio must stay under 60 s (if the stacked crossfade copies push it over, keep only one copy per stretch).
3. `licensedMusicStatus` to confirm they are licensed and available. Export to
   `/Users/sourabh/Desktop/sourabh-anime/projects/thoda-waqt-hi/audio/edits-test/export-test.mp4` (no popup "without
   music" should appear; if it does, report it).
4. Check the exported file: does it contain the songs? Compare its audio with our own master audio for 0-58 s
   (difference signal / spectrum): music present = a clear extra layer where the songs sit (14-40 s and 44-58 s).
Report in 3 lines: did the export keep the songs (yes/no + evidence), the total licensed seconds, anything Edits showed.
