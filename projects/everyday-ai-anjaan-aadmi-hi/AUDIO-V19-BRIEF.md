# Reel nine: redo Papa's two new lines so they sound like the OLD lines (audio only)

Sourabh rejected all 12 takes in media/voice/v18: "previous sound and style was better, copy that; copy the tone and everything from the previous line". Likely cause: v18 was recorded as a lone line; the old lines were recorded inside a scene with other characters before them, in media/voice/v2/takes/tW.txt and media/voice/line7/l7-2.txt (context in media/voice/NOTES.md).

Project: /Users/sourabh/Desktop/sourabh-anime-reel09/projects/everyday-ai-anjaan-aadmi-hi. Voice tool, run from the worktree root: python3 scripts/eleven_dialogue.py <script.txt> <out.mp3> (ElevenLabs is approved for voices; budget at most 3,500 characters in total). Split and measure with scripts/split_take.py and media/voice/v2/words.py as earlier, Python ../../.venv-voice/bin/python. No commit, no picture work, do not touch the main folder.

## Line 1: new words "Aur... aapka shubh naam?"
Reference to copy: media/voice/v15/beats/05-rukenge.wav ("Aap... kitne din rukenge?", take tW: deadpan, median 131 Hz, range 7.4 st, a held pause after the first word, stress on the middle words, falling end).
Copy tW.txt exactly, same lines, moods and order, changing only Papa's line 5 to the Devanagari of "Aur... aapka shubh naam?" with mood deadpan, slow. Six whole-scene takes. Cut Papa's line out of each.

## Line 2: the ending
Second half: do NOT re-record. Use the existing approved sound "Aaye hain toh... follow karke hi jaiyega" from media/voice/v15/beats/08-follow.wav unchanged.
First half, new: "Ghar ke din bhar sone wale bhaisaab ko share kijiye." Record in a scene context the same way (a BETA line "[sighs] Kya Papa..." before it, then PAPA deadpan fast, same as l7-2 setup), six takes, cut Papa's sentence out. It must sound like the same man in the same breath as 08-follow: first measure 08-follow (pitch, pace, loudness), then pick to match it. Join with a natural short breath gap, no click, same room tone.

## Processing and choosing
All speech at film pace: 1.25x atempo like mix_v15.py for raw takes; 08-follow is already at film pace, do not speed it twice. Compare each cut to its reference on pitch, pitch range, pace, pause length. Keep only the best 3 of each line. Drop any with wrong words, cut syllables, added sounds, or a soft "bh" in "shubh" and "jaiyega" misread.

## Page
Replace nothing old. Make out/listen-v19.html, same look as out/listen-v18.html, Roman text, no em-dashes. For each line: first the OLD reference to compare, then the 3 candidates, each played in the scene (name line after the end of Mummy's line and the same pause as the mix; ending after "Kya Papa..." with the mix gap), loudness matched.

Report short: the 3 kept per line with measurements next to the reference, why others dropped, characters spent, API cost, page path.
