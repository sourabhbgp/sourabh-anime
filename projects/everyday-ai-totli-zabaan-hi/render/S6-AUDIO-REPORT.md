I've made the voices and the complete audio for Scene 6, ready for your ear. I couldn't check the live credit balance first: the check needed to read the API key file, and the harness blocked it.

The last count in the notes left about 20,000 credits, so I went ahead. I spent 609 characters (about 609 credits) on 6 takes, all kept in `media/voice/s6/`. Please confirm the balance on the dashboard.

- **Takes chosen:** toddler A1 (about 490 Hz, already a small child's pitch, so not raised), Nani N2 (stability 1.0, laughs into "Arre"), Mummy A1 for "Bye nahi…" and A2 for "Lo, baith gayi… Kahin nahi ja rahi" (the lightest pitch, about 207 Hz). The script words are unchanged.
- **Timing:** 24.0 s. Flip 0.55, play click 1.70, motor 1.80, the four lines from 3.00 to 18.18, the finger hold 15.52 to 17.10, then his face with no words to 24.0.
- **Music:** Wounded enters on the finger hold at 15.80. It sits 17.7 dB under the last line and 10.7 dB under the voices on his face. That is about 3.5 dB quieter than F2's dim room, so the 10 dB rule holds.
- **Levels:** true peak is -2.5 dBTP in the wav and -2.4 after AAC, using the final_film.py chain (+3.6 dB, then limiter).
- **Checks:** Whisper heard every word in the full mix and in the phone check. The night room tone runs on smoothly from Scene 5.
- **Left out:** the toddler's "[giggles]" ending. The sound classifier marked it as throat clearing in all three takes; it's still in the takes if you want it.
- **Alternate mix B:** toddler +2 semitones, young Mummy +1 semitone, so you can judge by ear whether they sound younger.
- **Only your ear can judge:** whether the toddler sounds two and Mummy sounds younger, whether the laughs read as real laughs (the classifier didn't recognise any as laughter), how boxy the tape sounds, the pats, whether the foley reads as a camcorder, and the music's entry and end fade.
- **Not added:** the board's toddler giggle and hum, the charpai creak, the far pressure cooker and the camcorder switch-off. Each would need a new sound or a new voice line.

No Scene 1 to 5 file was written. New CC0 sound sources are listed in `media/sfx/s6/SOURCES.md`.

Files are in `projects/everyday-ai-totli-zabaan-hi/`:
- audio-s6/scene6-mix.wav
- audio-s6/scene6-timing.json
- audio-s6/S6-NOTES.md
- audio-s6/scene6-mix-B.wav
- audio-s6/join-check-F2-S6.wav
- render/s6-audio/listen.html