You are a demanding Instagram Reels editor and film director reviewing a finished draft, with no knowledge of how it
was made. Be honest and specific; praise only what earns it. Worker agent: never call the advisor. Read-only: do not
edit any project file except your report.

The reel: projects/darwaza-hi/anim/V3/darwaza-v3-step2.mp4 (2:05, 1080x1920), a Hindi anime family drama for
@sourabh.anime. Audience: Hindi, non-technical, mostly 18 to 34 (many live away from their parents), leaning female.
It should make them cry and send it to a sibling or friend who lives away from home. It must stop the scroll in the
first 1 to 3 seconds (audio AND picture) and hold to the end.
The creator's deliberate choices (judge them as executed, not as choices): no subtitles, no narrator, no call to
action; very few words, the story told through actions, body language, held frames and four slow-motion moments;
the bansuri (flute) score is silent on purpose on the floor and during the call; the long still holds after her fall
are meant to be felt; the son never comes; the ending is her talking happily to his sweater as if he were home, a slow
zoom out, a bell she lets ring, black.
Never print Devanagari (romanize quotes).

Method: extract frames with ffmpeg at 2 fps and view tiled contact sheets (-vf "fps=2,scale=270:-1,tile=6x3"), open
full-resolution frames at key moments; transcribe with .venv-voice/bin/python + mlx_whisper
(mlx-community/whisper-large-v3-turbo, word_timestamps=True) and line words up with frames. Instagram overlays its
own UI: top 220 px, bottom 420 px, right 140 px from y 900 to 1500.

Write projects/darwaza-hi/reviews/taste-v3-step2.md (under 600 words), ranked by cost to the viewer:
1. Would you stop scrolling at 0:01 to 0:03? Why or why not.
2. Where does the emotion build, and where does it sag (timestamps)? Does the ending land (the peak at the pats,
   the zoom out, the bell)? Did you understand the story without subtitles? Anything confusing, creepy or comic?
3. The 5 to 8 most important problems: timestamp, what is wrong, a concrete fix that does NOT need new story or
   new voice (picture, timing, camera, a frame, a sound level).
4. Score out of 10 for: hook, clarity, emotion, craft. Would you share it, and to whom?
Reply with one line: the file path and the four scores.
