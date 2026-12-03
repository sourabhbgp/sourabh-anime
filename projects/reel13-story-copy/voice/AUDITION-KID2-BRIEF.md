# Voice audition: reel 13 Scene 2, KID2 (worker brief)

You are a worker agent. Never call the advisor; if stuck, write what blocked you in your report and stop.
ElevenLabs is for VOICES ONLY (never sound effects or music). No em-dashes anywhere.

## Read first
- `projects/reel13-story-copy/voice/AUDITION-BRIEF.md` and `AUDITION-REPORT.md` (the Scene 1 audition: same method,
  same measuring, same page style as `voice/audition.html`). Reuse its library search notes; candidates already
  rendered there (Bhola, Chintu, Gappu ka Bhai, Riya and others) may be re-rendered on KID2's line.
- `brand/voice/cast.json`: LEADKID (Adik M) and BULLY (Bittu) are taken; KID2 must sound clearly different from both
  and from MUMMY, BETA, BOY, CHHOTA.
- Reference feeling: `projects/reel13-story-copy/ref/stems/htdemucs/audio44/vocals.wav` 0:32.8 to 0:35.1 (the kid
  who stands up and shouts "Guys, look at his lunch! It's burnt!").

## Role
**KID2**: a classmate of about 11, loud, show-off, mean-gleeful; he stands up, points and announces to the whole
class while laughing. Voice clearly 10 to 12 (not 7, not a breaking teen). Line (romanized Hindi, a proposal until
Sourabh approves it): "Oye, sab dekho! Iska khaana jala hua hai!" Render each candidate in two moods: a loud gleeful
announce, and a slightly laughing-through-it version.

## Do
1. Record the ElevenLabs credit balance first; keep the audition under 3% of what remains. Report credits used.
2. Shortlist 3 to 4 candidates; render the line per mood (Eleven v4 via `scripts/eleven_dialogue.py`, settings as
   cast.json). Measure median pitch and formants like the Scene 1 report; run Whisper to confirm the words.
3. Write `projects/reel13-story-copy/voice/audition-kid2.html` (one row per candidate, a player per take, the
   numbers, one plain sentence on how it sounds; Adik and Bittu's Scene 1 takes as reference rows so he can compare;
   your pick marked). Takes in `voice/audition/kid2/`. Open nothing in a browser.
4. Short report `projects/reel13-story-copy/voice/AUDITION-KID2-REPORT.md`: credits before/after, shortlist, pick and
   why. Do NOT write to cast.json: Sourabh picks by ear.
Then reply with one line: the page path and your pick.
