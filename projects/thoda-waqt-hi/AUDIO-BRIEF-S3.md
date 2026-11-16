# Brief: Scene 3 complete audio (passing days, about 40 s)

Worker. Never call the advisor; if stuck, report and stop. Do not commit. Load `reel` (section 4 Voice), `reel-sound`,
`sound-ambience`, `sound-mix`. Same pipeline and gates as Scene 1 and 2 (`audio/S1/FINAL.md`, `audio/S2/`,
`audio/S2/mix_s2_norain.py` is the newest mix script). He approves COMPLETE audio only; the picture follows the audio.

## Read first
`script.md` Scene 3, `board/konte-S3-full.json` (each cut's `dialogue` and `sound`, the shot times), `board/S3-PLAN.md`,
`board/S3-PICKS.md`, `board/DETAILS.md` Scene 3. Memories that apply: voice-direction (each line placed where the speaker
is on screen: pan + distance; Mom is OFF screen at the door side), emotion-in-script (valid v3 mood tag + pace per line),
no-whisper-for-emotion, no-hum-beds, no-footsteps for him, elevenlabs-voice-only, he is strong (quiet, flat, never weak).

## Lines (ElevenLabs, voices only)
- MOTHER (cast MUMMY, Kahani, as Scene 2): "Thoda kha le beta." soft, caring, off screen from the door side.
- HIM (cast BETA, Chinku, as Scene 1): "Haan maa, rakh do." quiet, flat, without turning; near.
- GIRL (cast GIRL, Srishti J, as Scene 1): the OLD voice message: warm, happy (a short laugh and half a word, cut mid-word
  as the picture stops it), through a phone speaker (band-limited, small). Write a natural fragment (e.g. "...hehe, sun
  na, main") and keep it under a second of words.
- FRIEND A: "Tu aaya kar, baat karne ka mann nahi hai toh mat kar." easy, warm, not pushing. NEW cast key FRIEND_A
  (about 19 to 20, Bengaluru Hindi/Hinglish speaker, warm medium voice, clearly different from Chinku): pick from the
  ElevenLabs library by measure (pitch, age), add to `brand/voice/cast.json` with a `why`, list the candidates tried.
- FRIEND B (new cast FRIEND_B, lighter, lively): background story murmur and laughs only (3D), a few words, not clear.
- 3E memory: the GIRL's Scene 1 line "Ab mann badal gaya" from `audio/S1/voice/` (reuse the take), very low, far, with a
  long tail, under the rain starting.

## Sound
Afternoon room (birds, a far cooker; NO rain: rain stopped), night room (a far dog, near silence, the phone's small
speaker), the tea stall street (a scooter passing, kettle hiss, crows, glasses, far traffic; Bengaluru residential cross
road), morning at the stall (birds, kettle), 3E rain starting on the window and growing, the blanket cloth, one catch of
breath, the dusk stall (wet tyres, kettle; the 3E rain stops under the dissolve). Foley from the cut notes (plate clink,
bangles, her bare steps away, the phone onto the tiles, the glass sliding on wood). Free sources only, CREDITS.md. No
music (music goes on last in Edits; keep a no-music master).

## Output
`audio/S3/`: takes, layers, CREDITS.md, mix script, `timing.json` (line starts/ends + every beat + the shot times you
used), `S3-FINAL.wav/.mp3`, a listening page `audio/S3/listen.html` served with `scripts/serve_listen.py` on port 8775
(give the URL). Gates as before. Report in 5 lines, stop.
