# Brief: Instagram Edits (Mac) music test for Thoda Waqt Scene 1

You are a worker agent. Never call the advisor; if stuck, report and stop. Do not commit.

You have the Edits app's own MCP server (`metapilot-native`, local). Background: `docs/research/instagram-edits-desktop-mcp.md`
(tools change with the screen; Edits only reads files inside its sandbox `~/Library/Containers/com.burbn.basel.mac/Data/tmp/`;
licensed songs are removed from files exported to the Mac).

## HARD LIMITS

- NEVER share, post, publish or schedule anything to Instagram or Facebook. NEVER touch account settings. No export of
  a version with a licensed song (it would be stripped anyway). Only search, build a project and play it.
- Do not delete or change any existing Edits project; make a new one named "Thoda Waqt S1 music test".
- Do not show or log the access token.

## 1. Search the music library (report first, before building)

Search both licensed and royalty-free. For each, say found or not, exact title and artist as listed, licensed or
royalty-free, length:
- "Snehithane" (the reprise by Varun Sunil: Sourabh's pick from his reference reel; also any other Snehithane version)
- "Channa Mereya", "Agar Tum Saath Ho", "Someone You Loved", "Glimpse of Us", "Rain" (Motohiro Hata)
- 3 to 5 more the library itself suggests for "sad", "heartbreak", "rain" instrumentals (any country).
Write the list to `projects/thoda-waqt-hi/audio/S1/EDITS-MUSIC.md` and tell the orchestrator in your report.

## 2. Build the test (Snehithane, if found; else the closest pick, say which)

- Copy `projects/thoda-waqt-hi/audio/S1/S1-mix.wav` (round 6 main mix: voices, rain, foley, NO music; read
  `timing.json` for the times) and the first board frame `projects/thoda-waqt-hi/board/frames/S1-01.png` (or the first
  frame in `board/konte.json`) into the Edits sandbox tmp folder. Project 9:16. The still frame as the video for the
  whole length, the mix on an audio track.
- Add the song on its own track with Sourabh's shape: starts SLOWLY right after her first line ends (about 2.4 s),
  soft and low under the rest of the dialogue (every word clear; use Edits ducking or volume keyframes), and after she
  leaves (her exit about 17 s, gone about 21 s) it opens up to full and carries through the knees and the tear to the
  end, then fades out about 3 s after the scene ends. Pick the song section whose own build lands after she leaves.
- Use Edits' loudness tool: aim the whole thing near -14 to -16 LUFS integrated, no clipping.
- Leave the project open in Edits so Sourabh can press play. Screenshot the timeline to
  `projects/thoda-waqt-hi/audio/S1/edits-test.png`.

Report in under 10 lines: what the library has (licensed or not), what you built, the song section used, and what
Sourabh should click to play it. Then stop.
