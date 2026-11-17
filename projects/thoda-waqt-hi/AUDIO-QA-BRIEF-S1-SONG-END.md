# Brief: audio QA of the Edits Scenes 1+2 export + the Scene 1 song ending (worker "aqa12", Opus). Never call the
# advisor. REPORT ONLY (no Edits changes, no renders). Do not commit.
Files: `audio/edits-s1s2/S1S2-edits-export.mp4` (the Edits export with the songs), `S1S2-master-cut-30fps.mp4` (ours,
no songs), `music-only.mp3`, `CHECK.md` (what was built, measured), `check.json`, `envelope.json`; song placement
`audio/EDITS-SONG-MAP.md`, `audio/EDITS-FINAL-NOTES.md`; the approved reference mix `audio/S1/FINAL.md`.
Load the `sound-mix` skill (and reel-qa audio parts). Do a full AUDIO QA of the export: voices on top, the cry vs the
song (CHECK.md flags 1-3.5 dB more song over his cry 0:30-0:34 than approved), entries, fades, clicks, the S1 > S2
handoff, Scene 2's song, loudness, phone/mono.
Sourabh (01:31) thinks out loud: "maybe the Scene 1 song needs 0.5-0.75 s more to END properly", and that we could add
that time ON the shot before the match cut (his frame: the crying close-up, wet hair over the eyes, tear, ~0:35),
maybe with a little slow zoom. Answer honestly, with the song itself as evidence: map Dil Ki Khamoshi's phrase/bar
structure around source 145-150 s (onsets, chord, where the phrase really resolves) against our timeline (match cut
36.43); does the song currently get cut before its phrase ends? How much time would let it end on its own
resolution (0.5? 0.75? a bar?), and would holding the crying close-up that much longer (with a slow push-in) help or
hurt the scene (memories emotion-held-frames, emotional-scene-pace-face, story-over-length, smooth-music)? Note the
knock-on: a longer Scene 1 shifts Scene 2 and every later time (our master would need S1 re-rendered with the hold,
the S1 audio bed extended, the join rebuilt, and Edits' Scene 2 song offsets shifted).
Deliver `audio/edits-s1s2/AUDIO-QA.md`: PASS/FAIL table, issues with times and exact fixes, and a clear verdict on his
idea (yes/no, exact extra seconds, where the music would then resolve). Report in 3 lines.
