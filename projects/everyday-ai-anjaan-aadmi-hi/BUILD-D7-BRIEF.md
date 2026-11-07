# Reel nine: draft 7, picture rebuilt on the approved audio v19

Project: /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Build script video/build_v3.py (run from the project folder: ../../.venv-parler/bin/python video/build_v3.py; about 3 min; --still <t>, --frames a:b). Read HANDOFF.md "Decisions already made" first. No commit, no ElevenLabs, no new images, do not touch the main folder. Audio is approved: do not change out/audio-v19.wav.

Do:
1. Copy video/build_v3.py to video/build_v7.py and work there. Output out/draft-7.mp4 with audio out/audio-v19.wav, length 29.618 s. Do not overwrite draft-6.
2. Retime every shot and sound-linked move from media/voice/v19/CUE-SHIFT.md and media/voice/v19/timing.json (0.078 s shift after line 5; ending now 23.04 to 28.35, final snap 28.968).
3. Papa lip flap for the two new lines must follow the new files: line id 05-naam ("Aur... aapka shubh naam?": mouth closed during the pause after "Aur") and 08-share-follow (both sentences, closed in the 0.42 s breath and the pause after "toh"). Use real word and pause times from the audio (local Whisper or energy), not the old line's times. Papa's mouth set is in media/art/v3/mouths/.
4. Ending now holds about 5.3 s on Papa to the viewer. Keep the existing shots 15 to 17; extend holds; hard cuts, locked camera, no overlays. Do not add a new camera move. If a hold needs a blink, reuse the existing method.
5. Reaction shot: make the plate one named constant at the top (REACTION_PLATE) with a comment; leave it on the current R-v1.png for now. The silent shot's start and length stay tied to the audio. A new plate plus closed-eye and parted-lip frames will be dropped in later, so add simple support for a timed frame list (plate A, blink B 0.1 s, lip C) that falls back to one plate when B and C are absent.
6. Check: exact length, A/V in sync (say-see on every Papa word in the new lines), 0 black or flash frames, mouths closed in pauses. Look at stills of the new lines.

Report short: what changed, say-see check results, any shot that looks wrong, cost.
