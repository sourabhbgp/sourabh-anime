# Brief: Scene 5 laugh shot, the SECOND laugh: all three laugh (worker "s5laugh", Opus). Never call the advisor. Do not commit.
Sourabh (21:3x) on `anim/S5/S5-v3.mp4` (S5-04, ~9.8 s to the end): "In the second laugh only one friend is laughing;
the lead and the middle one are not laughing." Builder `anim/S5/build_s5_v2.py` (v3 run: see `anim/S5/EYES-READY.md`,
`timing-s5-v3.json`, faces in `anim/S5/faces3/` with open eyes + rebuilt mouth states), audio
`audio/S5/S5-FINAL-music.wav` + `audio/S5/timing.json` (the laugh takes per character), QA note S21 in
`anim/JOIN/QA-S1-S5.md` (his mouth was held closed from 127.75 film time: that may be what killed his second laugh).
1. Find out from the AUDIO which voices laugh in the second laugh burst (per character, times). Chart it.
2. Every character whose voice laughs must laugh on screen on that burst: mouth open in time with his/her own laugh
   envelope (use the open-eye laugh mouth states in faces3), closed or a smile where his/her voice is silent. If the
   audio has only one voice in the second burst, still give the lead and the middle friend a visible laughing reaction
   (open smile, shoulders) so the three-shot reads as all three laughing, without a laugh mouth flapping on silence.
3. Eyes stay open (the approved faces3 eyes); heads locked; nothing else changes (null-test audio and earlier shots).
Render `S5-v4.mp4` + `-30fps` + `S4S5-join-v4.mp4`, a mouth strip per character over 9.8-12.67 s, and report in 2 lines.
