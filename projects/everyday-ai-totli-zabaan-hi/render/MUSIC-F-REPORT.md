I've made three music versions, F1, F2 and F3, in `render/music-F/`, along with `listen.html` and `NOTES.md`. I can't hear, so every number below is a measurement and nobody has listened to them yet. The E5 picture is copied unchanged and only the music after 49.90 changed.

- **F1, "Echoes" (Scott Buckley, solo cello and strings):** an aching cello line through the night that opens up on the smile. In Scene 5 it dies away into the track's own ending.
- **F2, "Wounded" (Kevin MacLeod, piano with soft strings):** plain sad piano, close to In This Moment, also closing on the track's own ending.
- **F3, "The Death of Aase" (Grieg, string orchestra, CC0):** one unbroken piece with no second crossfade, swelling on the smile and falling to its last chords at his door.

**Level:** E5 had the music 25 to 37 dB under the speech level. Now it sits 10 to 13 dB under in the gaps, 6 to 10 dB under on the smile and dim room (the loudest stretch), and about 15 dB under while her word plays. At the cry and the word her voice is about 8 to 12 dB over the music, in both loudness and the speech band.

**Loudness on the MP4s:** about -17.7 LUFS for the whole film, -19.4 for Scene 4, and -22.4 to -23.6 for Scene 5 (E5 was -27.5). True peak is -2.3 to -2.4 dBTP. Scenes 1 and 2 are bit exact, and the join at 49.90 is smooth. v7 re-run through the changed mix script gives an identical mix.

**Things to check by ear:**
- **Party sound:** his phone's club track now stands only 3.6 to 5.7 dB over everything else on the phone, against 10.6 in E5. I held the music down under it, but the club leads less than before.
- **Fall:** it still stands well above the button clicks.
- **F3's pauses:** the Grieg has its own short pauses between phrases at about 59, 70 and 92 s.
- **Crossfade at 51 to 54:** this is where In This Moment hands over to the new track, and the key changes across it.
- **Audio quality:** F1 and F2 use 112 kbps copies. If one is picked, get the full MP3 from the composer's site.

**Scripts:** the new cue script is `build_cues_s4s5_f.py` (cues v8 to v10), and I added a new music section to `mix_s4s5.py`.

**Leftover files:** my v7 check left `*S4S5v7chk*` files and `stems-S4S5v7chk/` (157 MB) in `audio-s4-s5/`. The harness blocked deleting them, and they are safe to remove.

Caption credits for each version are in `NOTES.md`.