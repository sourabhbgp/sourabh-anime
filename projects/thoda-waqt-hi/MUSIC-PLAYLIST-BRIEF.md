# Brief: a PLAYABLE, analysed music list for Thoda Waqt (audio agent)

Worker (audio). Never call the advisor. Do not commit. Load `reel-sound`, `sound-mix`. Base: the research
`docs/research/thoda-waqt-music-candidates-2026-11-17.md` (also at http://127.0.0.1:8771/music-list.html).

## Sourabh wants
"A proper playable list, at the note, with recommendation": a page where he presses play on each candidate and it starts
at the best passage for that part of the film, with your analysis and a recommendation.

## Do
1. Free / CC tracks (group B: CC0, CC BY, Pixabay, Free Music Archive, Kevin MacLeod, Wikimedia Commons, etc.): download
   them (legal; generic User-Agent, no personal email) into `audio/music-cands-film/` with a `CREDITS.md` (title, artist,
   licence, source link, attribution line). YouTube Audio Library needs his login: skip and list.
2. Instagram/Edits tracks (group A) cannot be downloaded: for each, find the official 30 s PREVIEW through the public iTunes
   Search API (`https://itunes.apple.com/search?term=...&entity=song&country=in`): embed its `previewUrl` in the page
   as an <audio> player (streamed, not downloaded), title/artist as found, and note "use in Edits". If no preview, say so.
3. Analyse every playable track (files: by measurement: length, tempo, key if clear, loudness curve, where the quiet
   and full sections are, instruments by ear-proxy: spectrum/onsets; previews: what the 30 s shows). Pick the BEST
   PASSAGE per track for its part (late night / healing / homecoming / kitchen ending) and give its start time.
4. Build `anim/music/index.html` (served at http://127.0.0.1:8771/music/): one section per film part; per track: a player
   that seeks to the best passage when you press its button ("play from 1:12"), title, artist, licence (Instagram only /
   free for both), length, mood, what you found, fit score 1 to 5, and a clear RECOMMENDED tag on your top pick per part.
   At the top: a 6-line summary (the recommended set for the whole film, keeping one musical family: the violin as lead).
   Use `scripts/serve_listen.py` patterns only if needed (the page is served by the existing 8771 server; seeking needs
   HTTP Range, which it has).
5. Self-check like an audio QA before reporting: every player plays, every seek lands on the stated time, no broken
   preview links, credits complete. Link the page from `anim/index.html`. Report in 4 lines, stop.
