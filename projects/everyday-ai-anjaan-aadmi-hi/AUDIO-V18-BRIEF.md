# Reel nine: prepare Papa's two new lines for Sourabh's ear pick (audio only, no picture, no new ElevenLabs calls)

Work in /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Python: ../../.venv-voice/bin/python. Do not touch the main folder, do not commit, do not change the picture or video scripts.

Input, already recorded (do NOT record more; ElevenLabs is not to be called):
- media/voice/v18/name/n1..n6.mp3 = "Aapka shubh naam?" (replaces 05-rukenge "Aap... kitne din rukenge?"). .txt beside each gives the mood.
- media/voice/v18/end/e1..e6.mp3 = "Ghar ke din bhar sone wale bhaisaab ko share kijiye. Aaye hain toh... follow karke hi jaiyega." (replaces 08-follow).

Steps:
1. Each take: to wav, speed up 1.25x with atempo (film speech pace, SPEED in media/mix/mix_v15.py), trim silence at head and tail leaving about 0.03 s, never cut a word or the last syllable. Save as media/voice/v18/{name,end}/<id>-125.wav.
2. Measure each: duration, median pitch (Papa is about 139 Hz before speed; atempo keeps pitch; flag anything over about 170 Hz as off his voice), whether words are cut off or extra sounds added before the words. Transcribe nothing with paid services; flag only what you can measure.
3. Make out/listen-v18.html (see out/listen-v8.html for the look): one page, two sections, "Aapka shubh naam?" and the ending, each take with a plain audio player, id, mood, seconds. Roman text only on the page, no Devanagari, no em-dashes. Also add an in-context version per take so he hears it in the scene: name takes preceded by the end of Mummy's line (media/voice/v15/beats/04-maaf.wav) with the 1.16 s pause; end takes preceded by 06-kya-papa.wav, about 2.5 s gap. Use mp3 for the page, relative paths.
4. Do not pick for him. Do not build the mix yet.

Report: table of the 12 takes (id, mood, seconds, pitch, flags), which you would drop as technically broken and why, the page path, cost. Keep it short.
