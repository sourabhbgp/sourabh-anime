# Reel 14 Darwaza r13: sound perspective pass + new voice takes, then STOP (no picture work)

Never call the advisor. Time box 2 h. Load `sound-mix`, `sound-ambience`, `reel-sound`. Work on `sound/r13/` (new names;
never overwrite r12). Sourabh (2026-12-08): "in many places, when he is going away from the car, his sound should come
from far, and all these things"; "wherever you need ElevenLabs, use it, no issue"; the goal is every QA at 7.5 or more.
Read: `video/r12/CHECK.md`, `sound/r12/mix_r12.py`, `sound/r12/reel-r12.json` (every line on the clock), the audio QA
`reviews/r11/qa-audio.md` (rows not done in r12), `script-roman.txt`, `brand/voice/README.md` + `voice/casts`.
Watch `video/r12/darwaza-r12.mp4` (frames at the line times) to see where each speaker IS.

## 1. Perspective, line by line
For every line write `sound/r13/PERSPECTIVE.md`: time, line, who, where the speaker is relative to the camera/listener
(close, across the room, off screen, outside, behind a door, in a car, walking away, phone), and the treatment: level,
low-pass/EQ, room reverb (small room, porch, lane, office, car interior), distance (pre-delay, early reflections),
pan if it helps, and moves over the line (e.g. his voice fading as he walks to the cab, her voice from inside the
hall heard on the porch, the boys shouting in the lane, "aa rahi hoon!" from inside). Then implement it as a voice
stem processor `sound/r13/voices_r13.py` that writes the processed voice stems on the r12 clock (one stem per scene)
plus `sound/r13/mix_r13.py` (from mix_r12) that uses them. Phone voices stay band-limited.
## 2. New ElevenLabs takes (allowed; voices only, never SFX/music)
- Mummy: one woman across ages: the audio QA's pitch note (r11 qa-audio row 10). Re-voice the lines that stick out
  (her age chain or new takes with the cast's settings), so 30/48/55/68 sound like one person aging.
- Beta 45 "Mummy, two minute hain bas" (row 11): sounds his age (lower, a little weary), casual and fast.
- Diction (row 13): "Mera Beta nahi dikha?" and "Haan haan, tum kaam karo..." must read clearly (Whisper).
Keep each new take's length within 10 % of the old so the picture clock holds; if one cannot, write the new length in
`sound/r13/NEW-TAKES.md` for the builder. Pick the best take of 2-3 yourself (his permission), Whisper each.
## 3. Mix and check
Full mix on the r12 clock: -14 LUFS, -1 dBTP, Whisper every line, phone/mono check. Write `sound/r13/CHECK.md` (what
changed per line, the new takes, the files). The r13 builder will also restore the scene 4 flight/airport shot (about
4 to 6 s, his "Mummy! Pahunch gaya!" there direct, airport sound): prepare its sound bed and his direct line treatment
too (the r10 version is in `sound/r10/`). Reply: paths + one line per section. STOP.
