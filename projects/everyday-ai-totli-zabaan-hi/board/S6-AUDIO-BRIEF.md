You are the sound agent for reel eight, a Hindi emotional family story. Project: projects/everyday-ai-totli-zabaan-hi. The owner approves complete audio before any video is made. Task: voices and the complete audio of Scene 6, ready for his ear.

Scene 6 follows Scene 5, which ends at film 112.90 fading out. It is 2 AM in his room. He opens an old camcorder and plays a tape: his mother, young and happy, and himself at 2 years old. Grandmother (Nani, alive in the tape, holding the camera) laughs. The reveal: his baby word "bai" was "baitho" (sit), the same word his paralysed mother failed to say to him that afternoon. Script, locked, do not change a word:
TODDLER (tape): baby sounds only (ba.. bai.. bai), no real word
NANI (tape, behind the camera): Arre, bye bye? Kahan chale?
YOUNG MUMMY (tape): Bye nahi, Amma. Baitho bol raha hai.
(she sits beside him; his little fist holds her finger)
YOUNG MUMMY (tape): Lo, baith gayi. Kahin nahi ja rahi.
(his eyes fill, silence)

Board D timing, about 24 s total: flip open and play click, tape comes up (about 3 s); the four lines with natural family pauses (about 13 s); fist on finger gets a quiet held moment after "baith gayi" line's start as it fits; end on his face with no words (about 5 s).

Read only what you need: brand/voice/README.md, brand/voice/cast.json, scripts/eleven_dialogue.py, scripts/revoice_line.py, how the voice section of .claude/skills/reel/SKILL.md runs takes, .claude/skills/sound-mix/SKILL.md, render/music-F/NOTES.md in the project.

Voices:
- ElevenLabs only for voices, never SFX. Hard limit 6000 credits in all; check remaining credits first and stop if under that. Scripts read their own key; never open .env.
- NANI key = NANI. YOUNG MUMMY = MUMMY's fixed voice, delivered light, laughing, warm and about 15 years younger: no sadness at all. TODDLER: a real 2 year old feel, key BOY, raised in pitch if it still sounds older; broken, joyful, pats and calls.
- Emotion in each line through valid v3 mood and inline tags like [laughs], only where needed. Natural spoken Hindi; numbers none. 3 takes per line at most. Save in media/voice/s6/. Keep all takes.

Sound:
- Tape voices come from a small camcorder speaker in his quiet room: band limited, a little boxy, soft tape hiss and slight wow, but every word must stay clear on a phone. Do not over process.
- Foley from existing project SFX or CC0 only: camcorder flip, play click, tape motor. Night room tone from the Scene 5 stems, varied, no looped hum. Daytime tape ambience very soft inside the tape (birds or courtyard) if a CC0 source is at hand.
- Music: Wounded, music/v4/tracks/km-wounded.mp3, picks up softly near the end of the tape and carries his silent face, rising a little after the last line; none under the first lines. Level as in F2's dim room, under the voice by at least 10 dB. Smooth, no hard stops.
- Keep -2.4 dBTP peak or below and the same final chain idea as final_film.py (+3.6 dB then limit) so levels match F2.

Deliver in projects/everyday-ai-totli-zabaan-hi/audio-s6/: scene6-mix.wav (standalone, about 24 s), scene6-timing.json (each line's start and end, foley hits, total), and render/s6-audio/listen.html with the full scene, the alternate takes per line, plus S6-NOTES.md (takes chosen, credits spent, measures). Do not touch Scenes 1 to 5 files. You cannot hear: use pitch, duration and transcription checks where tools exist, and pick by them; say plainly what only an ear can judge. Then stop. Final reply under 12 lines.
