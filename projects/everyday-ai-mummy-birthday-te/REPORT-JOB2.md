# Report, job 2: Telugu voices and the complete dub audio

**Result:** `audio/dub-te-v1.wav` (and `.mp3`): the whole reel, 140.765 s (same as posted), -14.4 LUFS, -1.5 dBTP
(posted -14.1 LUFS, -1.5 dBTP). Listen: http://127.0.0.1:8770/review.html (full dub player at the top, then one dry
player per line with Hindi roman / Telugu roman / English, the bed player lower down). Nothing committed, no video work.

## Credits (ElevenLabs API counter)
- Before: 4,278 used of 30,189 (25,911 left). After: 5,098 used (25,091 left). **This job: 820.**
- I sent about 2,060 characters in all (8 test lines, 9 scene takes). The counter charged 820, so v4 Telugu seems to cost
  less than 1 credit a character, or the counter lags. I stopped recording at about 2,060 characters anyway.

## Model and voices
- **Model: eleven_v4, not v3.** Both accept `language_code: te`. I tested one Telugu line per voice on each. v4 is the
  model the Hindi reel used (`cast.json`), and Whisper heard it better (Beta's line: v4 clear, v3 garbled).
  `voice/tts.py` is a copy of `eleven_dialogue.py` with language, model and stability as settings (the repo script is
  fixed to `hi`).
- Voices are the same as the Hindi reel. Narrator: Yatin. Mummy: Kahani. Beta: Chinku. Ask Maps: Riya Rao (English).
  **Neha: Tara**, her voice in the Hindi reel. Every voice spoke Telugu that Whisper could follow, so no voice was replaced.
- Whisper: `mlx-community/whisper-large-v3-turbo-q4` (464 MB) downloaded to the Hugging Face cache, because no Whisper
  model was on the Mac.

## Takes used
- One Text to Dialogue request per scene, at stability 0.0. The narrator (01, 14, 15) and S2 (in English) were recorded
  at 0.5.
- S5 was recorded twice and **take B** is used: all three lines fit their slots, while take A's line 10 ran 0.30 s over.
- S1 was recorded twice. **03 comes from take B**, where Whisper heard "haa haa"; take A slurred it. 02 and 04 come
  from take A.
- The narrator was recorded twice and take A is used. Take B was no clearer.
- S2, S3 and S7 were recorded once.
- **No line needed a retake for length, and no line was reworded.** Normal and slow lines got the Hindi pace slow-down
  (atempo 0.95, the 5 % cap) wherever it still fit.

## Placement decisions
- Each line starts where its Hindi line starts. The one exception is **09**: it ends where the Hindi line ended, so his
  shout still cuts her "Ivvala..." off (0.05 s gap). Because of that, her voice starts 1.13 s after the Hindi did.
- **Hook H2 is the whole "Payasama, carrot halwana?".** The Telugu read has no break after "carrot", so a cut there
  would split a word. It ends 0.06 s before his shout.
- **Hook clock:** the Hindi `audio.py` graph plays everything 0.15 s before its `timeline.json` times. In `hook.wav`
  the clang is at 8.40 s, not 8.56. The Telugu hook copies this, so it sits on the same frames as the picture.
- The echo e2 ("nee kaju katli...") is cut before "kuda". The first cut caught its "k".

## Still tight
- 03 is 1.80 s in a 1.76 s slot. It runs 0.04 s into 2.6 s of free room.
- H3 (the shout) is 2.79 s, where the Hindi was 2.50 s. It ends at 5.30 s, 1 s before the fall, while the camera is
  on her.
- e3 is 1.81 s in a 1.82 s slot.
- Some lines are much shorter than their Hindi slot, which leaves silence where the Hindi mouth moved:
  07 (-1.76 s), 14 (-1.53), 09 (-1.13, at its start), 06 (-0.97), 05 (-0.75), 15 (-0.73).
  This matters only for lip flap: job 1 risk 3, the decision to re-run `lipflap.py` on the Telugu beats.

## Self-check (`check_dub.py`, `audio/check-v1.json`, `voice/heard.txt`)
- **No Hindi anywhere:** outside the Telugu line windows, the dub minus the voice-free bed is -240 dB (identical).
- **Audible:** each line's voice over the bed is within 1 dB of the Hindi line's. The echoes are 1.5 to 3 dB lower
  over the bed (e1 10.8 against 13.8). They match the Hindi echoes in LUFS but are shorter. Lift them by ear if they
  sound faint.
- **Edges:** no beat starts or ends louder than the Hindi beats do, so no word is cut.
- **Cuts:** every beat starts and ends inside its scene. "Amma, tarvata!" ends at 53.84, before the 54.01 cut;
  "Pettey" falls on the box insert. 09 is cut off by his shout, as designed.
- **Music ducking:** the posted `music-full.wav` is used unchanged. It ducks for the Hindi line windows, and every Telugu
  line sits inside one of them (03 runs 0.04 s past its window). I did not rebuild the ducking: the music sources are on
  HF, not on the Mac, and `music.sh` writes into the Hindi project.

## What sounds off in the transcripts (check by ear)
- **"Sourabh"** (01, 15) came out as "Saavarab" in both narrator takes. It may be how Whisper spells it, or the voice may
  really say it that way. Check the name.
- **04 "teesuke..."** was heard as "kitee iski".
- **15 "part two"** was heard as "paat cho".
- 06 "Lakdikapul" was heard as "Lakti Ka Pul" (close enough).
- e1 ("ela unnanu?") is too short for Whisper to transcribe. Its cut points come from the S1 take's word times.
- A Telugu speaker should still listen once (job 1 risk 5).

## Files
- `voice/tts.py`: records a take.
- `voice/look_take.py`: shows a take's pauses and words.
- `voice/asr.py`: transcribes files.
- `voice/*.txt`: one script per scene.
- `voice/takes/`: the raw takes, including the unused alternates s1-a/b, s5-a and n-b.
- `voice/test/`: the v3 and v4 Telugu test lines.
- `voice/beats/`: the final per-line beats, levelled. `voice/mp3/` has copies for the page.
- `voice/voice-full-te.wav`: the Telugu voice track on version B's timeline.
- `build_dub.py`: the whole build (cut, level, place, hook, mix, join). `check_dub.py`: step 6.
- `audio/hook-te.wav`, `audio/b-te.wav`: the hook and version B parts of the dub.
- `audio/dub-te-v1.json`: every beat's take, cut, tempo, gain and time.
