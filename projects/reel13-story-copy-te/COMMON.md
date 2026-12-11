# Telugu dub of reel 13 "Poora" (the burnt tiffin): rules for both workers

Sourabh: make the burnt roti reel in Telugu like the previous dub, "work on its details and lip sync as well". He gets ONE
finished video: Telugu voices AND mouths re-timed to the Telugu.

Worker agent. Never call the advisor. No subagents. If blocked, write why in your report and stop. `CLAUDE.md` rules (no
em-dashes). Branch `dub/telugu` (checked out). Write ONLY in `projects/reel13-story-copy-te/` (here: TE). In
`projects/reel13-story-copy/` (here: HI) nothing except files you pull from HF. Leave the other `-te` folders alone. No commit,
no post. Heavy jobs (render, encode, whisper) under the shared lock, always released:
`until mkdir /private/tmp/poora-te.lock 2>/dev/null; do sleep 10; done; <job>; rmdir /private/tmp/poora-te.lock`.

Source = the posted file HI `media/final/poora-final.mp4` (2:09.5, 3885 frames, 30 fps). Pull from HF per file, paths and
commit in HI `MEDIA.json` (see `scripts/media.py`); if a worker already pulled it, use it.
Worker AUDIO (JOB-A.md) writes `TE/audio/dub-te-v1.wav`, `TE/audio/te-voice.wav` (Telugu voice stem alone, same clock) and
`TE/audio/beats.json` (per line: id, scene, shot, speaker, roman Telugu, start, end, phrase times, on_camera), then touches
`TE/audio/READY`. Worker LIPS (JOB-B.md) prepares meanwhile, waits for READY, then re-times the mouths.
