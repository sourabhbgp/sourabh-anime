You are the sound agent for reel eight, a Hindi emotional family story (bedridden mother, careless son). Project: projects/everyday-ai-totli-zabaan-hi.

The owner's note on draft E5: the picture is final, only the music changes. In Scenes 4 and 5 he can hardly hear the music and it adds no feeling. He wants other music tried, clearly audible, so that it carries the emotion.

Task: make THREE music versions, F1, F2, F3, of the film from 49.90 s to its end (film length 112.90 s), each built on a different track choice.

Read first, only what you need: .claude/skills/sound-mix/SKILL.md, the music parts of projects/everyday-ai-totli-zabaan-hi/board/SOUND-S4-S5.md (section E5 at the end, and the timeline), audio-s4-s5/build_cues_s4s5_e5.py, how mix_s4s5.py uses c["score"], audio-s4-s5/final_film.py, music/MUSIC-OPTIONS.md. Run mixes with .venv-voice/bin/python from the repo root, in the order the files say. Copy cue files to new versions (S4S5v8, v9, v10; outputs mix-film-F1-final.wav and so on). Do not break v6 or v7.

Story beats, film time: Scene 4 night 49.90 to 99.00: she finds the glass empty, presses the dead call button (about 60 to 63), sees the plug out (about 64 to 66), calls "Be.. be.." to the door, nobody comes (73.6 to 75.5), swallows the tablet dry (about 79 to 81), then her only cry (82 to 87), fights for the word "Be...ta." (87.7 to 92.1), stops (92 to 94), a tiny smile nobody saw (94 to 95.7), dim room, awake (96 to 99). Scene 5 from 99.00: the son comes home dressed up at 2 AM, walks past her door, trips and falls, finds a camcorder in the bag (about 99 to 112.9), no smile, his own door.

Music rules:
- Track choice: emotion first. Slow, sad, melodic, a real line the ear can follow (piano, strings, cello, bansuri or sarangi if the track is good). Only CC BY or CC0 instrumental. Look in music/v2/candidates, music/v3, music/tracks, music/lyria first. You may download from scottbuckley.com.au or incompetech.com into music/v4/tracks, small MP3s only, with licence and credit noted. Do not use any track in music/previous except in-this-moment, and do not use rejected ones listed in MUSIC-OPTIONS.md or the handoff (M1 to M7, Lyria L1, L3).
- Level: he must hear it on a phone. In gaps without speech the music should sit clearly forward, around 6 to 10 dB under where speech peaks, not 25 to 30 dB down. Under speech duck only enough that every word stays clear (voice about 8 to 12 dB over music). Rise in the gaps. Her cry and her word stay on top, but music stays present under them, it does not drop out. The strongest music moment is the smile and the dim room after it (94 to 99). Slow 3 s crossfades, no hard jumps, no audible looped section, no pumping.
- Scene 5: he also said music is needed here. Keep the fall's impact and the party sound working, let music carry guilt-free emptiness toward the end.
- Scenes 1 and 2 (before 49.90) stay bit exact, and the join to In This Moment at 49.90 stays smooth: crossfade out of it after that.
- No SFX or voice changes. No ElevenLabs. No looped hum.

Deliver in projects/everyday-ai-totli-zabaan-hi/render/music-F/:
- F1.mp4, F2.mp4, F3.mp4: render/s1-s5-E5.mp4 video copied (-c:v copy) with each mix (aac 256k).
- listen.html: a plain page with the three videos, track names, one line each on the feeling.
- NOTES.md: for each version, track, file positions, level table, measured loudness (whole, Scene 4, Scene 5, true peak under -1), voice over music in dB at the cry and the word, credit line for the caption.
You cannot hear, so measure each mix (ebur128, per-window RMS of music against voice stems). Do not hunt for perfection: three solid versions, then stop. Your final reply is under 15 lines.
