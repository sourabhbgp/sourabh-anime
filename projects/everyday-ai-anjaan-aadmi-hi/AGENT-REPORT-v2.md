Audio v2 is mixed and ready for you to listen to. I can't hear, so every take and sound was picked by measured pitch, level and length plus Whisper; your ear has to judge whether it's funny.

- **Length:** 29.85 s, under the 30 s cap. Getting there meant cutting 0.13 s of silence from inside Mummy's long line.
- **Loudness:** -15.0 LUFS (MP3 -15.1), true peak -1.9 dBTP (MP3 -1.8).
- **ElevenLabs:** 1,280 of the 2,000 characters for v2. That's four takes of lines 1 to 6 plus three retakes of Mummy's "Arre" line.
- **Whisper:** both models hear every word, on the full mix and on a phone-speaker simulation.

**What changed**
- **Opening (0 to 3.2 s):** two knife chops in the kitchen stop as a bedroom door creaks open (from 0.4 s). Then two slow slipper steps on tile, coming closer. No music.
- **Mummy's first line:** a low, tense voiced read (182 Hz against her usual ~215). The whispered takes were too soft for a phone. One more step lands in her pause after "Suniye...".
- **"bhaisaab":** now held about 1.5 s against about 0.6 s before, and it rises in pitch instead of dropping away as an aside.
- **"din mein":** both words stretched and rising.
- **"kijiyega":** Whisper now hears all four syllables; in v1 it always heard "kijega".
- **"kitne din":** "kitne" lasts 0.9 s (v1 0.36), with a pitch peak on "din". v1 was flat.
- **"Main hoon":** a new take with a clear yawn first, and about 1.7 dB louder in the mix.
- **"Kya Papa...":** a soft sigh, then a falling "Kya Papa...", far lower and smaller than v1's "Papa!".
- **Kept from v1:** "Kaun hai?" and the last line.
- **Pauses:** 1.16 s before "kitne din" and 1.11 s before the last line, each with a newspaper move. The snap comes 0.7 s after the last word.
- **Newspaper:** a real recording now. The paper also sits much louder against the voices; in v1 it was 20 to 30 LU below the dialogue, which is probably why it sounded small.

**Credits:** all four sounds are CC0 from Freesound, so no caption credit is needed:
- door creak: Alpaca_Audio
- slipper steps: SpliceSound
- chopping: HenKonen
- newspaper: Sheyvan

The room background is synthesized, as in v1.

**Weak spots**
1. **Door creak:** the sound classifier's second guess for it was "fart". Filtering out the low end cut that from 0.51 to 0.11, with "creak" still the top label. Please check by ear that it can't be heard as a rude noise. The best alternative creak I tried was heard as a cat meowing, so I dropped it.
2. **Mummy's opening:** whether she sounds like she's playing a thriller and enjoying it can't be measured. If you'd rather have a true whisper, two whispered takes are already recorded.
3. **"Kya Papa...":** it has no shouting and a falling contour, but whether it sounds affectionate rather than whiny is for your ear. Two other reads are recorded.
4. **The last line:** it was recorded for the old "Papa!" hand-off, so the join after "Kya Papa..." may feel slightly off.
5. **Timing:** at 29.85 s there's no room to make any pause longer.
6. **Line levels:** the lines span about 2.7 LU, with "Kya Papa..." the quietest on purpose.

The v1 files are untouched for comparison. No storyboard, art or video, and nothing committed or pushed.

Files are in `projects/everyday-ai-anjaan-aadmi-hi/`:
- `out/listen-v2.html` (open this to listen; v1 is still in `out/listen.html`)
- `out/audio-v2.wav`
- `out/audio-v2.mp3`
- `script-roman.txt`
- `script-hi.txt`
- `media/voice/NOTES.md`
- `media/sfx/CREDITS.md`