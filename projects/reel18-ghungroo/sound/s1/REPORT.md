# Hook, Scene 1: sound report, r1 (2026-12-27)
**Nobody has listened yet.** Everything here is measured or read back by Whisper; the choice of takes and strike needs an ear.
- **File:** `hook-r1.wav`, 10.40 s. -14.0 LUFS, true peak -1.9 dBTP (-1.5 after AAC). The five stems add up to it exactly.
- **Takes:** 3 full-scene takes, then single-line retakes. Used: revive = scene-3, friend = scene-1, "Mummy! Band karo na! Sab hans rahe hain!" = mum-1 (one breath, split), "Koi nahi" = koi-2.
- **Speed:** revive is 14 % faster, the friend 8 %, "Mummy! Band karo na!" 3 %; pitch kept. The other lines are natural speed.
- **Heard back, whole mix:** every word right. Phone version: all right except "Kaun hai", which came back as "ko aane".
- **Heard back, line alone:** the friend's line fails (Whisper wrote "10 10 gaane"; "chhan chhan" is not a word it knows). "Sab" gains a stray "aap". The rest are right.
- **Timing:** strike 1.55 (plan 1.4), his shot 1.97 to 4.30 (plan 1.9 to 3.9; the lines do not fit in 2.0 s), "Sab hans" 4.56, bells dead by 6.0, "Koi nahi" 6.80, laugh and roar 8.60, end 10.40. Use `timing.json` for the picture.
- **Cut at 4.30:** the last 0.15 s of "na!" falls on her face, through the wall.
- **Bells:** a real many-bell ghungroo anklet recording, not jingle bells. The page does not say brass or Kathak. Foot is a real bare foot on a floor; tile is not stated.
- **Strike options:** main = two real hits together, ragged and heavy. `hook-r1-strikeB.wav` = one cleaner hit, long ring. `hook-r1-strikeC.wav` = a second ghungroo recording, brighter. The sound classifier leaned "breaking glass" on B and C, so I chose the main one.
- **Clamp:** touched at 5.67, fall from full to silence in about 0.06 s (two frames at 30 fps).
- **Limiter:** works up to 4.8 dB, on the strike only.
- **Doubts:** (1) the laughs are strangers' recordings, about 2 to 3 people; check they sound 19, not like boys. (2) The game roar at 8.6 sits under the laugh, not over it. (3) Is "Koi nahi" throwaway enough? koi-1 and koi-3 are looser but less clear.
- **ElevenLabs is empty:** 11 credits of 30,189 left, resets 2026-12-28 about 17:10. No new takes before that. One planned retake (revive alone) was refused.
- **Rebuild:** `.venv-voice/bin/python tools/build_hook.py <new name>`; it refuses to overwrite. It writes `timing-<name>.json`.
