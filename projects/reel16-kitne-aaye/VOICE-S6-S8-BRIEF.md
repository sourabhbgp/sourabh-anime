# Brief: voices of the ending, and one option line for scene 4. 2026-12-21
Worker agent: never call the advisor, start no agents. Commit nothing. Load `reel-sound`; read `brand/voice/README.md` (repo root), `sound/s3/REPORT.md`, `DECISIONS-S3-S5.md`, `script/script-v12.txt` (scenes 6 to 8).
ElevenLabs, voices ONLY, cast.json voices, same method and settings as `sound/s3` and `sound/s5`. Words exactly as written. 3 takes a line, full voice, never a whisper, no mood shout; one middle tone per character. Check the credit balance first; say what you used; if it cannot pay, stop.
PAPA: "Yeh kisne utaara?" (amused, low, a child sleeps beside him) / "Khud?" (one word; the smile is leaving; quiet surprise, not alarm) / "Main baat karta hoon. Exam hi toh hai." (warm, sure, a father going to his son; not a lesson) / "So gaya. Subah." (tender, content) / "Beta... subah ho gayi." (happy, bright, no worry at all)
MUMMY: "Usne khud de diya." (plain, a small fond surprise)
CHHOTI (sister): "Papa... thoda sa kha lo." (small, careful, slow; not crying). "Papa... bhaiya ka result aa gaya." is the hook's approved take: find it and reuse it.
PAPA breaking (scene 8): no words, no sobbing cry: 3 takes of a held breath that catches and shakes, about 4 s. If ElevenLabs cannot do it honestly, say so.
BETA: one turn over in bed, asleep: a quiet sleeping breath only.
OPTION for scene 4: MUMMY "Paper ka result aaya, beta?", 3 takes, same tone and distance as the locked "Result aaya, beta?" (`sound/s4/`). It must fit between scene 4 seconds 7.40 and 9.40 of `sound/s4/s4-r4.wav`. Put the best one into a COPY of the scene 4 mix: `sound/s4/s4-r5-option.wav`; never touch the locked files.
Read every take back with speech to text; measure pitch, speed and loudness against his approved takes.
Work in `sound/s6/`. Do not mix the scenes yet. Make `sound/s6/listen.html` in the style of `sound/s3/listen.html`: the option for scene 4 on top (old against new, in the mix, about 8 s each), then every line with its three takes, your pick marked, the words and a plain English meaning. Romanized Hindi, no em-dashes. Port 8770 may serve it already: `python3 scripts/serve_listen.py <folder> <port>` from the repo root; use 8771 for this folder.
Write `sound/s6/REPORT.md` LAST (max 20 lines: picks and why, credits, what is weak, nobody has heard it by ear).
