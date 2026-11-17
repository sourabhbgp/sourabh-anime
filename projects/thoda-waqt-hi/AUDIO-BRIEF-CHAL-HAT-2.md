# Brief: Mother's "Chal hat!" (worker "chalvoice", Opus). Never call the advisor. Do not commit.

Load `reel-sound`, `sound-mix`. Context: Scenes 6-7 audio `audio/S6-S7/` (approved v2 mix `mix_s67.py`, `timing.json`,
`SOUND.md`), takes script `audio/S6-S7/takes/s67_takes.py` (ElevenLabs API, text-to-dialogue, Mother = Kahani voice,
the NARRATOR guard line trick). The mix script already accepts a chosen take: env `CHAL='{"take":"<file in takes/>",
"segs":[[a,b],...],"gain":-1.0}'` joins the segments with no gap and places it at 11.00 (default = the soft v2 take).
A pick page exists: `audio/S6-S7/chalpick/index.html` (served at http://127.0.0.1:8772/S6-S7/chalpick/index.html).
## Sourabh's direction (read carefully)
The moment: he shows his washed palms ("Dho liye!"), sneaks a bite from the kadhai, she taps his hand with the ladle:
"Chal hat!". She is NOT angry, not stern, not scolding at all. She is FUNNY: teasing, playful, a little sarcastic and
affectionate, amused, almost laughing (a mother joking with her grown son). Quick, said as ONE phrase with NO gap or
comma between "chal" and "hat". Clearly heard (not too soft: the soft v2 was rejected), clearly "chal" (not "jal").
The orchestrator's tries ("pretending to be stern") were rejected as sounding angry: do not use stern/scold/mock-stern
words at all.
## Do
1. Generate 6 to 8 takes via the API with direction tags like: [teasing, amused, laughing] / [playfully, with a giggle] /
   [sarcastic but fond, smiling] / [laughing, joking with her son] / [amused, quick, light] / [chuckling, teasing] (your
   best wording; ElevenLabs v3/v4 tags), text "चल हट!" (and a variant "चलहट!" joined). Check each with tools (speech
   recognition reads "chal"; pitch/energy: bright and light, not harsh; no gap) and keep the best 3.
2. For each of the 3: a full mix with `CHAL=...` (segments with any inner gap removed, gain about -1 to -2 vs speech),
   copied to `audio/S6-S7/chalpick/optA..C.mp3`. REPLACE the buttons on the pick page with Option A/B/C (keep the soft
   one as 'old soft version'); delete the old opt1-3 files.
3. Leave `S6S7-FINAL-music.wav` and `timing.json` = the v2 default (run the mix once without CHAL at the end) until he
   picks. Report in 3 lines (what each option is) and wait.
