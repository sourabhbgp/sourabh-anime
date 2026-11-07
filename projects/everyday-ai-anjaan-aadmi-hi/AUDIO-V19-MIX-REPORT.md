The v19 mix is done: `out/audio-v19.wav` and `out/audio-v19.mp3`, with n6 as Papa's line 5 and e3-joined as his ending. Everything else is the approved v15 mix, and neither new file was sped up again. I can't listen, so all checks below are measurements.

- **Length:** 29.618 s (v15 was 26.77 s).
- **Loudness:** -14.0 LUFS for both the WAV and the MP3, the same as v15.
- **Peak:** true peak -2.0 dBTP (WAV) and -1.8 dBTP (MP3). There are no clipped samples.
- **Dropouts:** none. The quietest stretch before the final snap is the room tone at about -50 dBFS, the same as in v15.
- **Overlap:** no two lines overlap.
- **Before line 5:** the audio matches v15 sample for sample. The only difference is the overall loudness trim, which is 0.02 dB lower (leftover difference about 64 dB down).

**Timeline of lines (first sound to last sound, seconds)**

| line | v15 | v19 |
|---|---|---|
| Mummy "Suniye..." | 3.17 to 6.61 | same |
| Papa "Kaun hai?" | 6.87 to 7.35 | same |
| Beta "Mummy... main hoon." | 8.04 to 10.56 | same |
| Mummy "Arre! Maaf kijiyega..." | 10.98 to 15.96 | same |
| Papa line 5 (now "Aur... aapka shubh naam?") | 17.05 to 18.79 | 17.05 to 18.71 |
| Beta "Kya Papa..." | 19.21 to 20.87 | 19.13 to 20.80 |
| Papa ending (now starts "Ghar ke din bhar...") | 23.12 to 25.50 | 23.04 to 28.35 |

- **Timing:** n6 is 0.078 s shorter than the old line. So "Kya Papa..." and the paper-up, snap and lower sounds all come 0.078 s earlier.
- **Gaps:** the pause before line 5 and every gap between lines are exactly as in v15.
- **Ending:** inside the ending, "Aaye hain toh..." starts at 25.97.
- **Final snap and tail:** the final snap is at 28.968, 0.616 s after the last word. That is the same distance as in v15; the "0.68 s" in the old script comment came from a different measurement. The 0.65 s tail after the snap is also unchanged.

**Music:** both tracks play straight through in one pass, with no loop or jump.
- **What moved:** only the music level changes after line 5 moved, by the same amounts as the lines.
- **New dip (the one change to the music):** "Sneaky Adventure" goes quiet at 25.56 and comes back about 15 dB louder at 25.81. In v15 that only played after the last word, just before the snap. Now it would have landed under "Aaye hain toh... follow karke hi jaiyega", so I added a 5 dB dip during the breath before "Aaye". The music now sits about 19 dB under Papa in both halves of the ending, about the same as under the earlier lines. After the last word it comes back up for the same short build into the snap. Please check this by ear.
- **Track's own pause:** the 0.2 s where the track goes quiet now falls in the breath between Papa's two sentences. That silence is part of the track, not a cut.

**Papa's loudness:** both new lines are set to his old loudness target. The second half of the ending is the old line, unchanged and at exactly its v15 level.
- On a speech-only measure, n6 comes out 0.3 dB quieter than the old line 5, and the ending's new first sentence 0.7 dB quieter than "Aaye hain toh...".
- I left both as they are, because that is how they sounded on the page you picked from. I can raise n6 by 0.25 dB if you want it to match on that measure.

**Cost:** $0. I made no ElevenLabs calls.

**For the picture rebuild:**
- The line ids in `timing.json` are now "05-naam" and "08-share-follow", and each entry records the file path and which old line it replaces. The mouth movement for those two lines should be built from the new files.
- `CUE-SHIFT.md` has the old and new time for every line, sound and music change.

I made no picture or video changes and committed nothing. `video/build_film.py` already had a one-line change before I started; I didn't touch it.

Files are in `projects/everyday-ai-anjaan-aadmi-hi`:
- `media/mix/mix_v19.py`
- `out/audio-v19.wav`
- `out/audio-v19.mp3`
- `out/listen-v19-full.html`
- `media/voice/v19/timing.json`
- `media/voice/v19/CUE-SHIFT.md`