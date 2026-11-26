# Audio fix brief (2026-11-27): trim the silence after the boss line, re-measure word times

Do not call the advisor. Audio A (`audio/A-bholu.wav`, built by `audio/tools/build.py A`) is approved by Sourabh. He
approved ONE change after QA (`reviews/qa-tech-step1-v1.md`, `reviews/qa-visual-step1-v1.md`):

1. **Trim about 1.5 s of the no-voice stretch between the boss line (ends ~5.80 s) and the phone line (starts ~11.76 s).**
   Do it in the timeline (move every event after the trim point earlier), NOT by cutting the mixed file: the music
   (Hand Trolley) must stay continuous with no jump (re-place or re-edit it at a musical point if needed), the beds
   must not click, the chair-slide SFX stays inside the stretch. Nothing else changes: same takes, same levels.
2. **Re-measure every word's start and end** against the dry voice stem (forced alignment or onset detection; QA found
   word times off by up to 0.5 s, e.g. "Pehle" 19.08 json vs 19.42 measured). Beats and words must match the audio.
3. Shot times: shift every shot after the trim by the same amount; also apply these approved picture edits to the
   `shots` list: shot 02 = 0.60 s (cut 01 to 02 at Papa's line end, 03 starts on the same frame as now); shot 07 deleted
   (its time goes to 06); shots 09 and 10 merged into one shot "09" (phone down, then reach for the biscuits; the plate
   SFX becomes a soft fingertip tick on the steel rim at the reach, or is deleted); shot 16 split into 16 (wide, her
   line) and 16b (closer on him, his line, cut at about the end of her line); fade at the end 1.2 s.
4. Rebuild as `audio/A2-bholu.wav` (+ .mp3), `audio/timing-A2.json`, run `tools/qa.py`, update `audio/NOTES.md` and the
   listening page (A2 next to A). -14 LUFS, true peak under -1 dB.
Reply one line when done: the new total length and the trim point.
