# Audio fix: make the song entry, edits and ending graceful (preview v2)

Sourabh on `final/out/preview-sarjo-v3.mp4`: "The audio started good, but then randomly, instantly. Handle the audio
very gracefully: which part of the song to choose, how to start, how to end, so it feels natural and smooth. Now it
feels very off."
Load `sound-mix` and follow it. Rules for this re-edit:
- Treat the song as music, not as clips: find its tempo and bar lines (onset/beat analysis on `music/preview/sarjo.wav`,
  e.g. librosa or aubio in a venv; write the BPM and bar times down). Every edit point sits ON a bar line or a phrase
  boundary, never mid-word, never mid-note.
- Start: begin on a natural musical start (the first downbeat of the intro or of a phrase), with a short fade-in
  (0.3 to 0.8 s) that feels like the music was already there; no hard pop-in.
- The jump from the first verse to "are beta sun" must be a musical edit: same beat position on both sides, a
  crossfade of one beat or so, matched levels and tone, so the ear hears one continuous song. If no clean join exists,
  choose a different, contiguous stretch of the song that still lands the key words (or drop the second clip).
- Lines still land where they matter if possible ("aaja pyaare paas hamaare" around the pickup and first stroke,
  "kaahe ghabraaye" on the strokes); if a perfect musical edit and a perfect word landing conflict, choose the
  smoother music and move the line by up to a beat.
- End: on a phrase end with the natural decay of the last note (or a 1 to 1.5 s fade on a held note), landing just
  before the loop; no cut-off mid-sound.
- Ducking under the strokes and snips: smooth (attack/release 80 to 150 ms), never a pumping dip.
- Make `final/out/preview-sarjo-v3b.mp4`, and `preview-sarjo-v4.mp4` on `final/out/final-v4-nomusic.mp4` when that file
  exists (wait for it if needed). Update `final/MUSIC-PREVIEW.md` with the new edit points (song words + bar numbers,
  for Edits). Reply with one line.
