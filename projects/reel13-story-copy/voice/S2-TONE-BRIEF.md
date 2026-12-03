# Scene 2 voice tone: director + re-record (worker brief)

You are a worker agent (voice director). Never call the advisor; if stuck, write what blocked you in your report and stop.
ElevenLabs is for VOICES ONLY. No em-dashes anywhere. Work from the worktree root `/Users/sourabh/Desktop/sourabh-anime-reel13`.

## The problem (Sourabh, 2026-12-02)
"Bully sounds like he is talking with him very politely." The two Scene 2 lines came out polite:
- BULLY (Bittu, `BULLY` in `brand/voice/cast.json`): "Aaj phir jala hua khaana laaya?" takes in
  `projects/reel13-story-copy/voice/s2/bully-1.mp3`, `bully-2.mp3` (script `voice/s2/bully.txt`, tags [teasing] [smug]).
- KID2 (Riya, `KIDTWO`): "Oye, sab dekho! Iska khaana jala hua hai!" takes `voice/s2/kid2-a.mp3`, `kid2-b.mp3`.
What he wants: **the bully is making fun of him** (a sneer, contempt, mock-pity, a scoff or snort of a laugh; he is
enjoying it). **KID2 is teasing him in front of everyone** (gleeful, loud, show-off, laughing at him, calling the class
over). Neither is polite or neutral. They are 11 to 12 year old Indian school boys: rude, casual, street Hindi.

## Read first
- The scene: `projects/reel13-story-copy/scene2.html` (frames) and `HANDOFF.md` (Scene 2 table). Scene 1's bully
  lines for continuity: `voice/s1/bully.txt` (that read was accepted: "Abey... tera khaana jala hua kyun hai?").
- Reference voices: `projects/reel13-story-copy/ref/stems/htdemucs/audio44/vocals.wav` 30.1 to 32.8 (bully: "Did your
  mom pack you burnt food again?") and 32.8 to 35.1 (kid: "Guys, look at his lunch! It's burnt!"). Measure their
  pitch contour and loudness; compare with our takes so the difference is in numbers, not guesses.
- `scripts/eleven_dialogue.py` (mood -> v3 tag table, inline tags like [laughs], [scoffs] pass through),
  `.claude/skills/reel-script/SKILL.md` (Hindi wording rules), the `cast.json` notes for BULLY and KIDTWO.

## Do
1. **Direct (write first):** `voice/s2/TONE.md`: for each line, the intent, the attitude word, where the stress
   falls, the laugh or scoff placement, pace, and the exact v3 tags. You MAY rework the wording so the line itself is
   mocking, not a question that sounds polite (keep the reference's meaning; plain spoken Hindi, romanized; short:
   the bully's shot is 2.7 s, KID2's is 2.3 s and may run ~1.5 s into the next shot). Examples of the register only:
   "Abey, aaj phir koyla le aaya?", "Teri mummy ne phir se jala diya kya?" (the bully already mocked his mummy in
   Scene 1). Give 2 wording options per line max, and say which you pick.
2. **Record:** 3 takes per line on your picked direction (different tag/punctuation tries, not the same text twice),
   plus 1 take of the second wording option. Same voices (Bittu, Riya); do not recast. Keep it under 2% of credits;
   record the balance before and after.
3. **Check:** Whisper on every take (words heard), pitch median and spread, loudness; flag any take that is still
   flat or polite by the numbers (a mocking read has a wider pitch swing and a stressed scoff/laugh). You cannot
   listen: say so; Sourabh picks by ear.
4. **Page:** rewrite `projects/reel13-story-copy/voice/s2-takes.html` (same style as now): per line, the direction in
   one sentence, then a player per take with its numbers and one plain sentence; your pick marked; the old polite
   takes moved to the bottom as "before". Takes in `voice/s2/`. Open nothing in a browser.
Then reply with one line: the page path and your picks.
