# r8 voice: new scene 4 line (Beta), then STOP

Worker agent: never call the advisor. Time box 30 min. ElevenLabs is for VOICES ONLY (Starter plan): at most 6 takes.
Sourabh's note: "daanto mat" in scene 4 repeats scene 3's "Jab tak daantogi nahi" right after it. Scene 3's line stays
(it sets up the doorbell game that scenes 7 and 10 pay off). Scene 4's line changes. APPROVED new line (romanized):

  [BETA, happy, fast] Mummy! Pahunch gaya! Aur haan, khaana bhi kha liya!

Same split as now (`voice/s4/make_s4.py`, `director/PLAN-scene4.md`): "Mummy! Pahunch gaya!" DIRECT at the airport (keep
the approved take if a new full take does not beat it: the lip flap is timed to it), "Aur haan, khaana bhi kha liya!" as
the PHONE voice in her shot (same band-limit and crunch). Beta is 25, bright, breathless, teasing her before she can ask;
same voice id and settings as his approved scene 3/4 takes (`voice/casts`, `brand/voice/cast.json`, `voice/scripts/take.py`).
No em-dashes. Never print Devanagari to the terminal (write files).
1. Make takes (romanized or Devanagari text in a file, as the earlier takes did), pick the best 2 by ear-proxies
   (Whisper says the words right, pace matches the old line's length within ~0.3 s, no clipped ends).
2. Update `make_s4.py` to a new `make_s4_r8.py` (do not overwrite the old) that writes `scene4-voice-r8.wav` and
   `s4-r8.json`; new line timing so her smile shot still lands; note the new phone-line start/end in s4-r8.json.
3. A listen page `voice/s4/listen-r8.html`: old line vs the 2 new picks, each as the phone voice in the scene 4 bed.
Reply: the page path, your pick and why, the new phone line length vs the old (s). STOP (Sourabh approves audio).
