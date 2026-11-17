# Brief: Scene 5 last 2-3 s: ALL THREE laugh (worker "s5laugh3", Opus). Never call the advisor. Do not commit.
Sourabh (22:0x) on `anim/S5/S5-v4.mp4`: "In the last 2-3 seconds only the rightmost friend (B) is laughing; the middle
friend (A) and the lead just have their mouths open, they are not laughing." v4 gave A and the lead a held open smile
with no voice in the second burst (11.21-12.67): that reads as a frozen open mouth.
Fix = they really laugh, in sound and picture:
1. AUDIO: give the lead and A a real laugh in the second burst, from takes ALREADY recorded (no new ElevenLabs credits):
   `audio/S5/takes/hislaugh2-2.mp3` (lead), `alaugh2-1.mp3` (A), or other parts of their own laugh takes (e.g. a second
   phrase of the take used earlier, or Scene 6+7 `audio/S6-S7/takes/hislaugh*` for the lead: same voice/cast; check
   `brand/voice/cast.json`). Place them so the three laugh together over ~11.2-12.4 (B loudest, the other two a little
   under, staggered by 0.1-0.25 s so it is a group laugh, not a copy), panned to their faces like v4, same outdoor
   room. Mix `audio/S5/mix_s5.py` (v4 settings), music/room/SFX bit-identical; loudness like v4. Listening page
   `audio/S5/listen-v5.html` (:8772), one box.
2. PICTURE: the lead's and A's mouths follow their own new laugh envelopes with the laugh mouth states (open eyes from
   faces3), closing where their laugh dips; B as v4. Heads locked, eyes open.
3. Check frame by frame (mouth strip per character over 10.5-12.67 + the audio envelope under it) that each mouth
   moves with its own voice. Render `anim/S5/S5-v5.mp4` + `-30fps` + `S4S5-join-v5.mp4`. Report in 2 lines.
Time box 25 min.
